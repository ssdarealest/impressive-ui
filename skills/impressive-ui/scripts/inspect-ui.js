// Read-only browser expression. Paste into DevTools or evaluate with Playwright.
// Only structural positions and counts leave the page. Confirm candidates manually.
(() => {
  const root = document.documentElement;
  const width = root.clientWidth;
  const overflowPx = Math.max(0, (document.scrollingElement || root).scrollWidth - width);
  const counts = {outsideViewport: 0, nameToCheck: 0, missingAlt: 0, clippedLabel: 0};
  const examples = [];
  const control = 'button,a[href],input:not([type=hidden]),select,textarea,[role=button],[role=link]';
  const clipped = new Set(['hidden', 'clip']);
  const style = el => getComputedStyle(el);
  function path(el) {
    const parts = [];
    while (el && el !== root) {
      let index = 1;
      for (let prev = el.previousElementSibling; prev; prev = prev.previousElementSibling) index++;
      parts.unshift(el.localName + ':nth-child(' + index + ')');
      el = el.parentElement;
    }
    return 'html > ' + parts.join(' > ');
  }
  function record(kind, el) {
    counts[kind]++;
    if (counts[kind] <= 8) examples.push({kind, selector: path(el)});
  }
  function hasNameHint(el) {
    const text = attr => (el.getAttribute(attr) || '').trim();
    if (text('aria-label') || text('title') || text('alt')) return true;
    if (text('aria-labelledby').split(/\s+/).some(id => id && document.getElementById(id)?.textContent.trim())) return true;
    if (Array.from(el.labels || []).some(label => label.textContent.trim())) return true;
    if (el.matches('input[type=submit],input[type=reset]')) return true;
    if (el.matches('input[type=button]') && text('value')) return true;
    if (el.matches('input,select,textarea')) return false;
    return el.textContent.trim() || el.querySelector('img[alt]:not([alt=""]),[aria-label]');
  }
  function locallyContained(el) {
    for (let parent = el.parentElement; parent && parent !== document.body && parent !== root;
         parent = parent.parentElement) {
      if (style(parent).overflowX !== 'visible') return true;
    }
    return false;
  }
  for (const el of document.querySelectorAll(overflowPx ? 'body *' : control + ',img')) {
    const rect = el.getBoundingClientRect();
    if (!rect.width || !rect.height || style(el).visibility !== 'visible') continue;
    if (overflowPx && (rect.left < -1 || rect.right > width + 1) && !locallyContained(el)) {
      record('outsideViewport', el);
    }
    if (el.matches('img:not([alt])')) record('missingAlt', el);
    if (!el.matches(control)) continue;
    if (!hasNameHint(el)) record('nameToCheck', el);
    if (el.matches('button,a[href],[role=button],[role=link]') && el.clientWidth &&
        ((clipped.has(style(el).overflowX) && el.scrollWidth > el.clientWidth + 1) ||
         (clipped.has(style(el).overflowY) && el.scrollHeight > el.clientHeight + 1))) {
      record('clippedLabel', el);
    }
  }
  return {viewport: {width, height: root.clientHeight}, overflowPx, counts, examples};
})()
