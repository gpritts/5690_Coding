'use strict';
document.body.classList.add('js');
const menu = document.querySelector('.menu');
menu.addEventListener('click', () => {
  const open = document.body.classList.toggle('nav-open');
  menu.setAttribute('aria-expanded', String(open));
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') {
    document.body.classList.remove('nav-open');
    menu.setAttribute('aria-expanded', 'false');
  }
});
document.querySelectorAll('pre').forEach(pre => {
  const button = document.createElement('button');
  button.type = 'button'; button.className = 'copy'; button.textContent = 'Copy';
  button.setAttribute('aria-label', 'Copy code example');
  button.addEventListener('click', async () => {
    const text = pre.querySelector('code').textContent;
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(text);
      else {
        const area = document.createElement('textarea');
        area.value = text; area.style.position = 'fixed'; area.style.opacity = '0';
        document.body.append(area); area.select();
        const copied = document.execCommand('copy'); area.remove(); button.focus();
        if (!copied) throw new Error('Clipboard unavailable');
      }
      button.textContent = 'Copied';
    } catch (_) { button.textContent = 'Select & copy'; }
    setTimeout(() => { button.textContent = 'Copy'; }, 2200);
  });
  pre.append(button);
});
const search = document.getElementById('search');
const results = document.getElementById('results');
search.addEventListener('input', () => {
  const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  results.replaceChildren();
  if (!terms.length) return;
  const matches = (window.GUIDE_SEARCH || []).filter(page =>
    terms.every(term => (page.title + ' ' + page.text).toLowerCase().includes(term)));
  const label = document.createElement('p'); label.className = 'search-count';
  label.textContent = matches.length ? matches.length + ' matching pages' : 'No matching pages. Try “motor”, “timeout” or “pneumatic”.';
  results.append(label);
  matches.forEach(page => {
    const link = document.createElement('a'); link.href = page.url; link.textContent = page.title;
    results.append(link);
  });
});
