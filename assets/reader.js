// One article per page. The homepage and the archive share the same date key.
(() => {
  const article = document.querySelector('details.issue');
  const day = document.querySelector('.issue-date time')?.dateTime;
  if (!article || !/^\d{4}-\d{2}-\d{2}$/.test(day)) return;
  const url = new URL('archive/minor-matters/' + day + '.html', document.baseURI).href;
  const title = article.querySelector('summary strong').textContent.trim();
  const id = 'minor-matters:like:' + day;
  const responses = document.createElement('section');
  responses.className = 'responses';
  responses.setAttribute('aria-label', '读者互动 / Reader actions');
  responses.innerHTML = `
    <div class="response-bar">
      <button type="button" aria-pressed="false" data-like>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21 3.4 12.2C-2 6.5 6.2-1 12 5.8 17.8-1 26 6.5 20.6 12.2Z"/></svg>
        <span>点赞 <span lang="en">Like</span></span>
      </button>
      <button type="button" data-share>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V2m-5 5 5-5 5 5M5 11H3v10h18V11h-2"/></svg>
        <span>转发 <span lang="en">Share</span></span>
      </button>
      <button type="button" data-comments aria-expanded="false" aria-controls="letters">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3h18v14H10l-6 5v-5H3Z"/></svg>
        <span>评论 <span lang="en">Comment</span></span>
      </button>
    </div>
    <div role="status"></div>
    <input hidden readonly aria-label="本期链接 / Permalink">
    <div id="letters" hidden>
      <p>评论在 GitHub 公开显示，登录 GitHub 后即可发言。<br>
      <span lang="en">Comments are public on GitHub. Sign in there to post.</span></p>
      <a data-read target="_blank" rel="noopener noreferrer">查看评论 / Read comments ↗</a>
      <a data-write target="_blank" rel="noopener noreferrer">写评论 / Write a comment ↗</a>
    </div>`;
  article.append(responses);
  const find = selector => responses.querySelector(selector);
  const like = find('[data-like]');
  const status = find('[role=status]');
  const field = find('input');
  const reset = () => { field.hidden = true; status.textContent = ''; };
  const setLike = on => {
    like.setAttribute('aria-pressed', String(on));
    like.querySelector('span').innerHTML = on ? '已赞 <span lang="en">Liked</span>' : '点赞 <span lang="en">Like</span>';
  };
  try { setLike(localStorage.getItem(id) === '1'); } catch { /* private browsing */ }
  window.addEventListener('storage', e => {
    if (e.key === id || e.key === null) setLike(e.newValue === '1');
  });
  like.addEventListener('click', () => {
    reset();
    const on = like.getAttribute('aria-pressed') !== 'true';
    setLike(on);
    try {
      if (on) localStorage.setItem(id, '1');
      else localStorage.removeItem(id);
      status.textContent = on ? '已在此浏览器点赞 / Liked in this browser' : '已取消点赞 / Like removed';
    } catch {
      status.textContent = '仅在本页有效 / This page only';
    }
  });
  find('[data-share]').addEventListener('click', async () => {
    reset();
    if (navigator.share) {
      try { await navigator.share({ title, url }); return; }
      catch (err) { if (err.name === 'AbortError') return; }
    }
    try {
      await navigator.clipboard.writeText(url);
      status.textContent = '已复制本期链接 / Link copied';
    } catch {
      status.textContent = '请复制本期链接 / Copy this link';
      field.value = url;
      field.hidden = false;
      field.focus();
      field.select();
    }
  });
  const issues = 'https://github.com/FrankieLiuF/minor-matters/issues';
  const tag = 'MM-' + day;
  find('[data-read]').href = issues + '?q=' + encodeURIComponent('is:issue in:title "' + tag + '"');
  find('[data-write]').href = issues + '/new?' + new URLSearchParams({
    title: '[' + tag + '] ' + title, body: url + '\n\n'
  });
  const comments = find('[data-comments]');
  comments.addEventListener('click', () => {
    reset();
    const panel = find('#letters');
    panel.hidden = !panel.hidden;
    comments.setAttribute('aria-expanded', String(!panel.hidden));
  });
})();
