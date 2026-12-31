/* Progressive enhancements only: lessons and navigation are static HTML. */
'use strict';
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-button');
const navigation = document.querySelector('#navigation');
menu.addEventListener('click', () => {
  const open = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(open));
  navigation.classList.toggle('is-open', open);
});
const logo = document.querySelector('.team-logo');
function logoFallback() {
  logo.hidden = true;
  document.querySelector('.logo-fallback').hidden = false;
}
logo.addEventListener('error', logoFallback);
if (logo.complete && !logo.naturalWidth) logoFallback();

// Use text nodes for highlighting so source examples are never interpreted as HTML.
function highlight(code) {
  const source = code.textContent;
  const tokens = /\/\/[^\n]*|"(?:\\.|[^"\\])*"|\b(?:void|const|constexpr|extern|if|else|true|false|return|while|int|double|bool)\b|\b\d+(?:\.\d+)?\b/g;
  const fragment = document.createDocumentFragment();
  let position = 0;
  for (const match of source.matchAll(tokens)) {
    fragment.append(document.createTextNode(source.slice(position, match.index)));
    const span = document.createElement('span');
    span.className = match[0].startsWith('//') ? 'tok-comment' : match[0].startsWith('"') ? 'tok-string' : /^\d/.test(match[0]) ? 'tok-number' : 'tok-keyword';
    span.textContent = match[0]; fragment.append(span);
    position = match.index + match[0].length;
  }
  fragment.append(document.createTextNode(source.slice(position)));
  code.replaceChildren(fragment);
}
document.querySelectorAll('.code-block').forEach((block, index) => {
  const code = block.querySelector('code');
  const pre = block.querySelector('pre');
  pre.tabIndex = 0;
  pre.setAttribute('aria-label', block.dataset.file || 'Code example');
  const button = document.createElement('button');
  button.type = 'button'; button.className = 'copy-button'; button.textContent = 'Copy';
  button.setAttribute('aria-label', 'Copy example ' + (index + 1));
  block.querySelector('.code-header').append(button);
  button.addEventListener('click', async () => {
    try {
      if (!navigator.clipboard) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = 'Copied!';
      document.querySelector('#copy-status').textContent = 'Example copied.';
    } catch (_) {
      const range = document.createRange(); range.selectNodeContents(code);
      const selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range);
      button.textContent = 'Selected';
      document.querySelector('#copy-status').textContent = 'Code selected. Press Control+C or Command+C to copy.';
    }
    setTimeout(() => { button.textContent = 'Copy'; }, 2200);
  });
  if (code.classList.contains('language-cpp')) highlight(code);
});

const input = document.querySelector('#search-input');
const results = document.querySelector('#search-results');
const status = document.querySelector('#search-status');
const normalize = text => text.toLocaleLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const index = (window.GUIDE_SEARCH || []).map(item => ({...item, normalized:normalize(item.title + ' ' + item.text)}));
input.addEventListener('input', () => {
  results.replaceChildren();
  const terms = normalize(input.value).split(' ').filter(Boolean);
  if (!terms.length) { results.hidden = true; status.textContent = ''; return; }
  const matches = index.filter(item => terms.every(term => item.normalized.includes(term))).map(item => ({...item, score:terms.reduce((n, term) => n + (normalize(item.title).includes(term) ? 5 : 0),0) + (item.url.includes('#') ? 1 : 0)})).sort((a,b) => b.score-a.score).slice(0,8);
  results.hidden = false;
  if (!matches.length) {
    const li = document.createElement('li'); li.textContent = 'No match. Try “turn”, “motor”, or “timeout”.'; results.append(li);
  }
  matches.forEach(item => {
    const li = document.createElement('li'); const link = document.createElement('a');
    link.href = item.url; link.textContent = item.title;
    const excerpt = document.createElement('small');
    const position = Math.max(0, item.text.toLowerCase().indexOf(terms[0]) - 30);
    excerpt.textContent = (position ? '…' : '') + item.text.slice(position, position+105) + '…';
    link.append(excerpt); li.append(link); results.append(li);
  });
  status.textContent = matches.length ? matches.length + ' results. Tab to open a result.' : 'No matching topics.';
});
input.addEventListener('keydown', event => {
  if (event.key === 'Escape') { input.value = ''; input.dispatchEvent(new Event('input')); }
  if (event.key === 'ArrowDown') { const first = results.querySelector('a'); if (first) { event.preventDefault(); first.focus(); } }
});
document.addEventListener('keydown', event => {
  if (event.key === '/' && !event.ctrlKey && !event.metaKey && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName) && !document.activeElement.isContentEditable) {
    event.preventDefault(); navigation.classList.add('is-open'); menu.setAttribute('aria-expanded','true'); input.focus();
  }
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    navigation.classList.remove('is-open'); menu.setAttribute('aria-expanded','false'); menu.focus();
  }
});
function revealAnchor() {
  let id; try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
  const target = document.getElementById(id);
  if (!target) return;
  let parent = target.parentElement;
  while (parent) { if (parent.tagName === 'DETAILS') parent.open = true; parent = parent.parentElement; }
}
window.addEventListener('hashchange', revealAnchor); revealAnchor();
let printClosed = [];
window.addEventListener('beforeprint', () => { printClosed = [...document.querySelectorAll('details:not([open])')]; printClosed.forEach(item => { item.open = true; }); });
window.addEventListener('afterprint', () => { printClosed.forEach(item => { item.open = false; }); printClosed = []; });
document.querySelector('.print-button').addEventListener('click', () => window.print());
