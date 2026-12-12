#!/usr/bin/env bash
#
# Asentaa Feedback-sovelluksen Azure-virtuaalikoneelle (Ubuntu 24.04 LTS).
#
# Käyttö koneella (backend/ ja deploy/ -kansiot siirretty koneelle ensin):
#   sudo bash deploy/setup-azure-vm.sh [julkinen-nimi]
#
#   julkinen-nimi = Azure-VM:n DNS-nimi tai oma verkkotunnus, esim.
#   feedback-app.swedencentral.cloudapp.azure.com
#
# Skripti on idempotentti: sen voi ajaa uudelleen päivityksen jälkeen.
# Se ei ylikirjoita tiedostoa /etc/feedback-system.env eikä tietokantaa.
set -euo pipefail

APP_USER="feedback"
APP_DIR="/opt/feedback-system"
DATA_DIR="/var/lib/feedback-system"
ENV_FILE="/etc/feedback-system.env"
NGINX_SITE="/etc/nginx/sites-available/feedback"
MANAGE_WRAPPER="/usr/local/bin/feedback-manage"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PUBLIC_NAME="${1:-}"

if [[ $EUID -ne 0 ]]; then
    echo "Aja skripti sudo-oikeuksin: sudo bash deploy/setup-azure-vm.sh" >&2
    exit 1
fi

if [[ ! -d "$SRC_DIR/backend" ]]; then
    echo "backend-kansiota ei löytynyt hakemistosta $SRC_DIR." >&2
    exit 1
fi

if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)'; then
    echo "Django 6.1 vaatii Pythonin 3.12 tai uudemman. Käytä Ubuntu 24.04 LTS -kuvaa." >&2
    exit 1
fi

echo "==> Asennetaan järjestelmäpaketit"
export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y python3 python3-venv python3-pip nginx rsync

echo "==> Luodaan käyttäjä $APP_USER ja hakemistot"
if ! id -u "$APP_USER" >/dev/null 2>&1; then
    useradd --system --user-group --create-home --home-dir "/home/$APP_USER" --shell /usr/sbin/nologin "$APP_USER"
fi
install -d -o "$APP_USER" -g "$APP_USER" "$APP_DIR" "$DATA_DIR"

echo "==> Kopioidaan sovellus hakemistoon $APP_DIR"
rsync -a --delete \
    --exclude '.venv/' \
    --exclude 'venv/' \
    --exclude '__pycache__/' \
    --exclude 'db.sqlite3' \
    --exclude 'staticfiles/' \
    "$SRC_DIR/backend" "$SRC_DIR/deploy" "$APP_DIR/"
chown -R "$APP_USER:$APP_USER" "$APP_DIR"

echo "==> Luodaan virtuaaliympäristö ja asennetaan riippuvuudet"
if [[ ! -x "$APP_DIR/.venv/bin/python" ]]; then
    python3 -m venv "$APP_DIR/.venv"
fi
"$APP_DIR/.venv/bin/pip" install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/backend/requirements-deploy.txt"

echo "==> Kirjoitetaan ympäristömuuttujat tiedostoon $ENV_FILE"
# Azure palauttaa koneen julkisen IP-osoitteen instance metadata -palvelusta.
PUBLIC_IP="$(curl -fsS --max-time 3 -H Metadata:true \
    'http://169.254.169.254/metadata/instance/network/interface/0/ipv4/ipAddress/0/publicIpAddress?api-version=2021-02-01&format=text' \
    2>/dev/null || true)"

if [[ ! -f "$ENV_FILE" ]]; then
    SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')"
    ALLOWED_HOSTS="$PUBLIC_NAME"
    if [[ -n "$PUBLIC_IP" ]]; then
        ALLOWED_HOSTS="${ALLOWED_HOSTS:+$ALLOWED_HOSTS,}$PUBLIC_IP"
    fi
    ALLOWED_HOSTS="${ALLOWED_HOSTS:+$ALLOWED_HOSTS,}localhost,127.0.0.1"
    cat > "$ENV_FILE" <<EOF
# Feedback-sovelluksen tuotantoasetukset. systemd lukee tämän tiedoston ja
# välittää muuttujat gunicornille. Muutosten jälkeen: systemctl restart feedback
DJANGO_DEBUG=false
DJANGO_SECRET_KEY=$SECRET_KEY
DJANGO_ALLOWED_HOSTS=$ALLOWED_HOSTS
# HTTP-demo: pidetään false, jotta kirjautuminen toimii ilman HTTPS:ää.
# Kun HTTPS on käytössä (README kohta 5), vaihda arvoksi true.
DJANGO_SECURE_COOKIES=false
FEEDBACK_DB_PATH=$DATA_DIR/db.sqlite3
EOF
    chown root:"$APP_USER" "$ENV_FILE"
    chmod 640 "$ENV_FILE"
else
    echo "    $ENV_FILE on jo olemassa, joten sitä ei ylikirjoiteta."
fi

echo "==> Ajetaan migraatiot ja kerätään staattiset tiedostot"
set -a
# shellcheck disable=SC1090
. "$ENV_FILE"
set +a

run_manage() {
    HOME="/home/$APP_USER" runuser -u "$APP_USER" -- \
        "$APP_DIR/.venv/bin/python" "$APP_DIR/backend/manage.py" "$@"
}

run_manage migrate --noinput
run_manage collectstatic --noinput
run_manage seed_restaurants

echo "==> Luodaan apuri $MANAGE_WRAPPER"
cat > "$MANAGE_WRAPPER" <<EOF
#!/usr/bin/env bash
# Djangon hallintakomennot palvelun ympäristömuuttujilla, esim.
#   sudo feedback-manage createsuperuser
set -euo pipefail
set -a
. "$ENV_FILE"
set +a
exec runuser -u "$APP_USER" -- "$APP_DIR/.venv/bin/python" "$APP_DIR/backend/manage.py" "\$@"
EOF
chmod 755 "$MANAGE_WRAPPER"

echo "==> Otetaan käyttöön systemd-palvelu"
install -o root -g root -m 644 "$SCRIPT_DIR/feedback.service" /etc/systemd/system/feedback.service
systemctl daemon-reload
systemctl enable feedback
systemctl restart feedback

echo "==> Otetaan käyttöön nginx-sivusto"
SERVER_NAME="$PUBLIC_NAME"
if [[ -z "$SERVER_NAME" ]]; then
    SERVER_NAME="_"
fi
# Certbot muokkaa samaa tiedostoa lisäämällä HTTPS-asetukset. Jos ne ovat jo
# paikallaan, asetusta ei ylikirjoiteta, jotta varmenteet pysyvät käytössä.
if [[ -f "$NGINX_SITE" ]] && grep -q 'ssl_certificate' "$NGINX_SITE"; then
    echo "    $NGINX_SITE sisältää jo HTTPS-asetukset, joten sitä ei korvata."
else
    sed "s/__SERVER_NAME__/$SERVER_NAME/" "$SCRIPT_DIR/nginx-feedback.conf" > "$NGINX_SITE"
fi
ln -sfn "$NGINX_SITE" /etc/nginx/sites-enabled/feedback
rm -f /etc/nginx/sites-enabled/default
nginx -t
systemctl enable nginx
systemctl restart nginx

echo
echo "Valmis. Sovellus vastaa osoitteissa:"
if [[ -n "$PUBLIC_NAME" ]]; then
    echo "  http://$PUBLIC_NAME/"
fi
if [[ -n "$PUBLIC_IP" ]]; then
    echo "  http://$PUBLIC_IP/"
fi
echo
echo "Ylläpitäjätunnus:  sudo feedback-manage createsuperuser"
echo "Palvelun lokit:    journalctl -u feedback -f"
echo "Nginxin lokit:     sudo tail -f /var/log/nginx/error.log"

