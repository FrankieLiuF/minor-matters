# 小题大作 · Minor Matters

Frankie 的中英双语小刊，每期从一个日常小问题说起。创刊号《明信片背面为什么有一条竖线？》里，一张 1905 年的明信片上，左边是 Helen 写给 Ted 的密码留言，右边是收件地址和邮票。

点击首页的文章标题，可以展开或收起中英文对照的短文。创刊号还附有可展开的明信片分栏示意图。每篇文末的「参考来源 / Sources」都可以点开阅读。

[阅读《小题大作》](https://frankieliuf.github.io/minor-matters/)

## 阅读往期

从首页进入「档案 → 小题大作往期」，也可以直接点本期下方的「查看往期」。按月份找文章，每期标题都链接到固定日期的页面。解压完整项目后，双击根目录的 index.html 即可离线阅读创刊号及档案页。

## 首次启用定时发布

把本项目的内容合入 main，包括 .github/workflows/archive.yml。仓库 Settings → Pages → Build and deployment → Source 选择 GitHub Actions。然后在 Actions → Publish journal archive → Run workflow 选择 main 并运行一次。首次运行需要有创建 data 分支的内容写权限。首次运行创建 data 分支并存入创刊号，已有 data 分支时直接读取其中的 daily/。

## 新稿和勘误

在 data 分支的 daily/ 下新增 YYYY-MM-DD.html。沿用 entry-template.txt 的结构，填写双语标题、正文和来源。日期采用该期的实际发布日期，同一天的勘误更新同一个文件。稿件是受信任编辑编写的 HTML，可使用绝对图片 URL 或 main 分支 assets/ 下的媒体。模板中资源路径从站点根目录填写（如 assets/postcard.jpg）。

这套流程发布已经交付的稿件。日常供稿程序应将成稿提交到 data 分支的对应路径。每天 06:17 UTC 的任务重新读取该分支，静态生成首页、月度索引及每期的永久页面。没有新稿时继续展示上一期。要立即发布新稿或勘误，在 main 上手动运行同一个工作流即可。创刊号日期依据首次发布提交（2026-12-10）。

## 本地构建

在项目目录运行 `python3 scripts/build_archive.py daily /tmp/minor-matters-preview`，输出目录需为空。双击输出目录内的 index.html。预览其他版本时，将 daily 参数换成 data 分支中 daily 文件夹的路径。公开资源放在 assets/。首页中的两个 latest-issue 注释标记每日内容的边界，构建时会保留该区域前后的首页内容。
