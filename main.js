// Theme toggle. The first theme is chosen in the head of index.html, before the first paint.
const root = document.documentElement;
const toggle = document.querySelector('.theme-toggle');

function showTheme(theme) {
  root.dataset.theme = theme;
  toggle.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
}

showTheme(root.dataset.theme);

toggle.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  showTheme(next);
  try { localStorage.setItem('theme', next); } catch (e) { /* private mode: the choice lasts until reload */ }
});

// Follow the system setting until the visitor picks a theme on the site.
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (event) => {
  let saved = null;
  try { saved = localStorage.getItem('theme'); } catch (e) { /* no storage */ }
  if (!saved) showTheme(event.matches ? 'dark' : 'light');
});

// Filters on the list. One filter at a time, and a second click clears it.
const buttons = [...document.querySelectorAll('.filters button')];
const items = [...document.querySelectorAll('.item')];
const empty = document.querySelector('.empty');

function applyFilter(filter) {
  buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filter === filter)));
  let shown = 0;
  items.forEach((item) => {
    const match = !filter || item.dataset.tags.split(' ').includes(filter);
    item.hidden = !match;
    if (match) shown += 1;
  });
  empty.hidden = shown > 0;
}

buttons.forEach((button) => {
  button.addEventListener('click', () => {
    const on = button.getAttribute('aria-pressed') !== 'true';
    applyFilter(on ? button.dataset.filter : null);
  });
});

// The menu links jump to the list with the matching filter on.
document.querySelectorAll('[data-jump]').forEach((link) => {
  link.addEventListener('click', () => applyFilter(link.dataset.jump));
});

console.log(
  '❤️ This website was developed with love and dedication by Jady Pamella\n🌐 Portfolio: https://jadypamella.com'
);
