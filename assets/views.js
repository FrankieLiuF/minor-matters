// Set this to the deployed Worker origin. An empty value disables tracking.
(() => {
  const origin = '';
  const page = document.currentScript.dataset.page;
  if (!origin || !page || location.protocol === 'file:') return;

  function display(parent, title, value) {
    if (!parent || !Number.isSafeInteger(value) || value < 1) return;
    const badge = document.createElement('span');
    badge.className = 'view-count';
    badge.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12Q12 -2 22 12Q12 26 2 12Z"/><circle cx="12" cy="12" r="3"/></svg>';
    const number = document.createElement('b');
    number.textContent = value.toLocaleString('en-GB');
    badge.append(title, number);
    parent.append(badge);
  }

  async function record() {
    if (document.visibilityState !== 'visible') return;
    document.removeEventListener('visibilitychange', record);
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 4500);
    try {
      const endpoint = new URL('/view', origin);
      endpoint.searchParams.set('page', page);
      const response = await fetch(endpoint, {
        method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer',
        signal: controller.signal, redirect: 'error'
      });
      if (!response.ok) return;
      const { views, total } = await response.json();
      const heading = document.querySelector('.issue-date time, .atlasbar h2, .archive-heading, .desk h2');
      display(heading?.matches('time') ? heading.parentElement : heading, '浏览 / Views', views);
      display(document.querySelector('footer'), '全站浏览 / Total views', total);
    } catch {
      // Keep pages usable during outages. Never retry an ambiguous write.
    } finally {
      clearTimeout(timer);
    }
  }
  document.addEventListener('visibilitychange', record);
  record();
})();
