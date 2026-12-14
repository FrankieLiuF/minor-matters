# 小题大作 · Minor Matters

Frankie 的中英双语小刊，每期从一个日常小问题说起。创刊号《明信片背面为什么有一条竖线？》里，一张 1905 年的明信片上，左边是 Helen 写给 Ted 的密码留言，右边是收件地址和邮票。

点击首页的文章标题，可以展开或收起中英文对照的短文。创刊号还附有可展开的明信片分栏示意图。每篇文末的「参考来源 / Sources」都可以点开阅读。

[阅读《小题大作》](https://frankieliuf.github.io/minor-matters/)

<!-- latest:start -->
最新一期　[2026-12-13 · 老枞水仙的“水仙”是花吗？武夷肉桂的“肉桂”是香料吗？](https://frankieliuf.github.io/minor-matters/archive/minor-matters/2026-12-13.html)　[稿件版本](https://github.com/FrankieLiuF/minor-matters/commit/5cbf49979e5989745df5e77d06c79a3c1c327b36)
<!-- latest:end -->

## 阅读往期

首页展开最新一期，日期旁可以直达上一期，文末列出最近五篇往期文章。点击「档案」即可按月份浏览全部标题，每一期都有固定链接。文章页和档案条目会从各自的首张配图提取渐变色，无图时使用默认配色。

## 首次启用定时发布

把本项目的内容合入 main，包括 .github/workflows/archive.yml。仓库 Settings → Pages → Build and deployment → Source 选择 GitHub Actions。然后在 Actions → Publish journal archive → Run workflow 选择 main 并运行一次。首次运行需要有创建 data 分支的内容写权限。首次运行创建 data 分支并存入创刊号，已有 data 分支时直接读取其中的 daily/。

## 新稿和勘误

在 data 分支的 daily/ 下新增 YYYY-MM-DD.html。沿用 entry-template.txt 的结构，填写双语标题、正文和来源。日期采用该期的实际发布日期，同一天的勘误更新同一个文件。稿件是受信任编辑编写的 HTML，可使用绝对图片 URL 或 main 分支 assets/ 下的媒体。模板中资源路径从站点根目录填写（如 assets/postcard.jpg）。

每日写稿任务在英国时间中午启动。稿件提交并回读核实后，在 main 分支本文件的 latest 标记之间更新最新一期的日期、标题、永久链接及稿件提交链接。这次提交立即触发 Publish journal archive 工作流，读取 data 分支生成首页、月度索引及每期的永久页面。核对构建日志中的稿件版本、日期页面和部署结果。勘误同样更新稿件版本链接。

每天英国时间 12:30 和 UTC 06:17 仍有定时构建作为补发。没有新稿时继续展示上一期。也可在 main 上手动运行同一工作流。创刊号日期依据首次发布提交（2026-12-10）。

## 本地构建

在项目目录运行 `python3 scripts/build_archive.py daily /tmp/minor-matters-preview`，输出目录需为空。双击输出目录内的 index.html。预览其他版本时，将 daily 参数换成 data 分支中 daily 文件夹的路径。公开资源放在 assets/。首页中的两个 latest-issue 注释标记每日内容的边界，构建时会保留该区域前后的首页内容。
