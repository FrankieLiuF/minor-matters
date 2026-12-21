# 小题大作 · 浏览量

本功能独立于历史地图扩充补丁。站点构建后，每个可见页面加载发送一次 POST。首页按最新一期的日期统计，与该期永久链接共享浏览量。两个档案入口共享一个计数，提问墙与时间轴各有独立计数。页脚显示以上页面的累计浏览量。未经过 build_archive.py 的其他页面不在统计范围。

刷新或重新打开计一次。同一页内切换年份、切换语言、浏览器从往返缓存恢复及点击点赞都不会增加浏览量。未运行 JavaScript、拦截请求、限流或接口故障会漏计。计数从接入开始，无法补回过去的访问。一次浏览在 D1 同一事务内更新本页和全站两行。日写入预算按每次两行估算，其他服务及异常请求也可能占用额度。

## 部署

1. 使用 Cloudflare Workers 免费套餐。在 Workers & Pages 导入 GitHub 仓库，根目录设为 counter，Worker 名称为 minor-matters-views，部署命令为 npx wrangler@4 deploy。也可在 counter 目录运行 npx wrangler@4 login 和 npx wrangler@4 deploy。
2. Wrangler 4.45 以上支持自动创建 D1 绑定。首次部署后确认 DB 指向 minor-matters-views，后续部署沿用同一数据库。若自动创建不可用，可在控制台创建同名 D1，并将 database_id 补到 wrangler.jsonc 的 DB 配置中。首次有效访问自动建表，不需要导入数据。确认 SITE_ORIGIN 为网站的源，不含项目路径。若后来换域名，要同步修改该值并重新部署。
3. 把 Worker 的 HTTPS 根地址填入 assets/views.js 顶部的 origin，例如 https://minor-matters-views.YOUR-SUBDOMAIN.workers.dev 。不要把 API 密钥写入网页。按项目原流程构建并发布 GitHub Pages。检查首页日期栏、文章页、地图标题与页脚。要暂停统计，清空 origin 后重新构建。计数保留在 D1。
4. 接口请求仅携带页面代号，不设置 Cookie。D1 只保存页面编号和次数。Worker 使用来访 IP 在边缘限流，每分钟每个 IP 每个边缘位置最多约 30 次，不把 IP 写入 D1。公开接口的来源检查与限流不能完全防刷，合法日期也可能被伪造。上线时在站点隐私说明中披露服务商、计数用途和保存期限。累计数默认持续保留。

## 本地验收

在 counter 下运行以下命令，不会部署。

```sh
npx wrangler@4 d1 execute minor-matters-views --local --file=schema.sql
npx wrangler@4 dev --local --ip 127.0.0.1 --port 8793 --var SITE_ORIGIN:http://127.0.0.1:8092
```

在项目根目录把网站构建到新目录，临时将输出目录 assets/views.js 的 origin 设为 http://127.0.0.1:8793 ，再用 python3 -m http.server 8092 --bind 127.0.0.1 --directory 输出目录。打开 http://127.0.0.1:8092/ 并依次进入本期链接、历史地图。前两次应共享同一篇的计数，地图有自己的计数。停止 Worker 后刷新时页面不显示计数，其他内容应正常。

[Workers 定价](https://developers.cloudflare.com/workers/platform/pricing/) · [D1 定价](https://developers.cloudflare.com/d1/platform/pricing/) · [D1 入门](https://developers.cloudflare.com/d1/get-started/)
