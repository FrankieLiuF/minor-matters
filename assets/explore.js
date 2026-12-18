(() => {
  const eras = document.querySelector('#eras');
  if (eras) {
    eras.hidden = false;
    eras.addEventListener('click', e => {
      const active = e.target.closest('button');
      if (!active) return;
      for (const b of eras.children) b.setAttribute('aria-pressed', b === active);
      const era = active.dataset.era;
      document.querySelectorAll('[data-period]').forEach(row => {
        row.hidden = era !== '-1' && row.dataset.period !== era;
      });
    });
  }
  const modes = document.querySelector('#modes');
  if (modes) {
    const set = m => {
      document.body.dataset.view = m;
      for (const b of modes.children) b.setAttribute('aria-pressed', b.dataset.mode === m);
    };
    modes.hidden = false;
    set('both');
    try { set(localStorage.getItem('mm-mode') || 'both'); } catch {}
    modes.onclick = e => {
      if (!e.target.dataset.mode) return;
      set(e.target.dataset.mode);
      try { localStorage.setItem('mm-mode', e.target.dataset.mode); } catch {}
    };
  }
  const form = document.querySelector('#question');
  if (!form) return;
  const input = form.querySelector('input');
  const prefix = '[Thought Bubble] ';
  form.querySelector('button').hidden = false;
  document.querySelector('#manual').hidden = true;
  input.oninput = () => input.setCustomValidity('');
  form.onsubmit = e => {
    e.preventDefault();
    if (!input.value.trim()) {
      input.setCustomValidity('请输入问题 / Enter a question');
      input.reportValidity();
      return;
    }
    const url = new URL(form.action);
    url.searchParams.set('title',prefix + input.value.trim());
    window.open(url.href, '_blank', 'noopener,noreferrer');
  };
  const pool = document.querySelector('#pool');
  const status = document.querySelector('#poolStatus');
  const pick = document.querySelector('#pick');
  const pause = document.querySelector('#pause');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  pause.hidden = still;
  pause.onclick = () => {
    const stopped = pool.classList.toggle('still');
    pause.textContent = stopped ? '继续漂浮 / Resume' : '暂停漂浮 / Pause';
  };
  function bubble(title, id) {
    const a = document.createElement(id ? 'a' : 'button');
    if (id) a.href = 'https://github.com/FrankieLiuF/minor-matters/issues/' + id;
    else a.type = 'button';
    const tag = document.createElement('small');
    tag.textContent = id ? '#' + id : '示例 · Example';
    const q = document.createElement('span');
    q.textContent = title;
    a.append(tag,q);
    a.title = title;
    a.style.setProperty('--offset',(-pool.children.length*2.71)+'s');
    a.onclick = e => {
      e.preventDefault();
      status.textContent = title + ' ';
      if (id) {
        const link = document.createElement('a');
        link.href = a.href;
        link.textContent = '查看投稿 / Read ↗';
        status.append(link);
      }
      for (const node of pool.children) node.classList.toggle('drawn',node === a);
    };
    pool.append(a);
  }
  function examples() {
    ['乐谱为什么用五条线？','Why are ship windows round?','古人怎么给冰块过夏？','Why do books have margins?','为什么信封里会有花纹？'].forEach(q=>bubble(q));
  }
  async function load() {
    const questions = new Map();
    for (let page = 1; ; page++) {
      const res = await fetch('https://api.github.com/repos/FrankieLiuF/minor-matters/issues?state=open&labels=bubble-approved&per_page=100&page=' + page,
        {credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(10000)});
      if (!res.ok) throw Error('Unavailable');
      const data = await res.json();
      for (const item of data) {
        if (item.pull_request || !item.title.startsWith(prefix) || !Number.isInteger(item.number)) continue;
        const title = item.title.slice(prefix.length).trim();
        if (title) questions.set(title,item.number);
      }
      if (data.length < 100) break;
    }
    for (const [title,id] of questions) bubble(title,id);
    if (!questions.size) examples();
    status.textContent = questions.size ? questions.size + ' 个候选 · 点气泡读完整问题 / Tap a bubble' : '暂无入选投稿，以下为示例。 / Examples only';
    pick.hidden = !questions.size;
    pick.onclick = () => {
      pool.children[Math.floor(Math.random()*questions.size)].click();
      status.prepend('本次抽到 / Drawn · ');
    };
  }
  status.textContent = '载入中 / Loading…';
  load().catch(() => { examples(); status.textContent = '投稿暂时无法载入，以下为示例。 / Offline · Examples only'; });
})();
