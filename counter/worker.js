function pageId(key) {
  if (key === 'timeline') return 1;
  if (key === 'thoughts') return 2;
  if (key === 'archive') return 3;
  if (!/^20\d\d-\d\d-\d\d$/.test(key) || key < '2026-12-01') return null;
  const date = Date.parse(key + 'T00:00:00Z');
  if (!Number.isFinite(date) || date > Date.now() + 86400000 ||
      new Date(date).toISOString().slice(0,10) !== key) return null;
  return Number(key.replaceAll('-', ''));
}

const increment = `INSERT INTO page_views(page_id, views) VALUES (?, 1)
  ON CONFLICT(page_id) DO UPDATE SET views = views + 1 RETURNING views`;

// Bootstrap even on a fresh automatic D1 binding. Retry initialization on error.
let ready = false;
async function ensureTable(db) {
  if (ready) return;
  await db.prepare(`CREATE TABLE IF NOT EXISTS page_views (
    page_id INTEGER PRIMARY KEY,
    views INTEGER NOT NULL CHECK (views >= 0)
  )`).run();
  ready = true;
}

export default {
  async fetch(request, env) {
    const headers = { 'Cache-Control': 'no-store', 'Vary': 'Origin' };
    const fail = status => new Response(null, { status, headers });
    if (request.headers.get('Origin') !== env.SITE_ORIGIN) return fail(403);
    headers['Access-Control-Allow-Origin'] = env.SITE_ORIGIN;
    const url = new URL(request.url);
    if (url.pathname !== '/view') return fail(404);
    if (request.method !== 'POST') return fail(405);
    const id = pageId(url.searchParams.get('page') || '');
    if (!id) return fail(400);
    try {
      // Cloudflare's edge limiter only. Addresses never go into D1.
      const key = request.headers.get('CF-Connecting-IP') || 'local';
      if (!(await env.LIMIT.limit({ key })).success) return fail(429);
      await ensureTable(env.DB);
      const statement = env.DB.prepare(increment);
      const [page, total] = await env.DB.batch([statement.bind(id), statement.bind(0)]);
      return Response.json({
        views: page.results[0].views, total: total.results[0].views
      }, { headers });
    } catch {
      return fail(503);
    }
  }
};
