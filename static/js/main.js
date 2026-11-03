const toggle = document.querySelector('.mobile-toggle');
const header = document.querySelector('.site-header');
if (toggle && header) {
  toggle.addEventListener('click', () => {
    const expanded = header.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', String(expanded));
  });
}
