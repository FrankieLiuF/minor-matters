(() => {
  const day = document.querySelector('.issue-date time')?.dateTime;
  const key = date => 'minor-matters:opened:' + date;
  if (day) {
    const article = document.querySelector('details.issue');
    const remember = () => {
      if (!article?.open || document.visibilityState !== 'visible') return;
      try { localStorage.setItem(key(day), '1'); } catch {}
    };
    remember();
    document.addEventListener('visibilitychange', remember);
    article?.addEventListener('toggle', remember);
  }
  const panel = document.querySelector('.finder');
  if (!panel) return;
  const input = panel.querySelector('input');
  const [topic, state] = panel.querySelectorAll('select');
  const draw = panel.querySelector('#surprise');
  const status = panel.querySelector('[role=status]');
  const normalize = text => text.normalize('NFKC').toLowerCase().trim();
  const rows = [...document.querySelectorAll('.month li')].map(li => {
    const time = li.querySelector('time');
    const badge = document.createElement('span');
    badge.className = 'record';
    time.append(badge);
    return {li, badge, date:time.dateTime, link:li.querySelector('a'),
      text:normalize(time.dateTime + ' ' + li.dataset.search)};
  });
  const read = k => {
    try { return localStorage.getItem(k) === '1'; } catch { return false; }
  };
  let choices = [];
  function filter() {
    const words = normalize(input.value).split(/\s+/);
    let matches = [];
    for (const row of rows) {
      const seen = read(key(row.date));
      const liked = read('minor-matters:like:' + row.date);
      row.badge.textContent = [liked ? '♥ 已赞 / Liked' : '', seen ? '打开过 / Opened' : ''].filter(Boolean).join(' · ');
      row.seen = seen;
      row.li.hidden = !words.every(word => row.text.includes(word))
        || (topic.value !== '' && row.li.dataset.topic !== topic.value)
        || (state.value === 'liked' && !liked)
        || (state.value === 'seen' && !seen)
        || (state.value === 'fresh' && seen);
      if (!row.li.hidden) matches.push(row);
    }
    document.querySelectorAll('.month').forEach(m => m.hidden = !m.querySelector('li:not([hidden])'));
    const fresh = matches.filter(row => !row.seen);
    choices = fresh.length ? fresh : matches;
    draw.disabled = !choices.length;
    status.textContent = matches.length ? matches.length + ' / ' + rows.length + ' 期 · Issues'
      : '没有匹配的文章，换个词或重置筛选。 / No matches. Try resetting.';
  }
  input.oninput = topic.onchange = state.onchange = filter;
  panel.querySelector('#clear-search').onclick = () => {
    input.value = topic.value = state.value = '';
    filter();
    input.focus();
  };
  draw.onclick = () => {
    filter();
    if (choices.length) location.assign(choices[Math.floor(Math.random()*choices.length)].link.href);
  };
  window.addEventListener('pageshow', filter);
  window.addEventListener('storage', filter);
  filter();
  panel.hidden = false;
})();
