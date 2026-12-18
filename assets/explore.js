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
    for (const [title,id] of questions) {
      const a = document.createElement('a');
      a.textContent = title;
      a.href = 'https://github.com/FrankieLiuF/minor-matters/issues/' + id;
      pool.append(a);
    }
    status.textContent = questions.size ? questions.size + ' 个候选 / Shortlisted' : '还没有入选的问题。 / No shortlisted questions yet.';
    pick.hidden = !questions.size;
    pick.onclick = () => {
      const a = pool.children[Math.floor(Math.random()*questions.size)];
      for (const node of pool.children) node.classList.toggle('drawn',node === a);
      status.textContent = '本次抽到 / Drawn · ' + a.textContent;
    };
  }
  status.textContent = '载入中 / Loading…';
  load().catch(() => status.textContent = '暂时无法载入，请查看全部公开投稿。 / Unable to load. See all submissions above.');
})();
