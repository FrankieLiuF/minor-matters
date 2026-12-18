"""Static companion pages and discovery metadata for Minor Matters."""
from html import escape, unescape
from urllib.parse import urljoin
from reading import summary

SITE = 'https://frankieliuf.github.io/minor-matters/'
REPO = 'https://github.com/FrankieLiuF/minor-matters'
NAV = '''<a href="thoughts.html">提问 / Thought Bubble</a>
<a href="timeline.html">同一时代 / Timeline</a>'''
HEAD = '''<link rel="stylesheet" href="assets/reading.css">
<script defer src="assets/reading.js"></script>
<link rel="stylesheet" href="assets/explore.css">
<link rel="alternate" type="application/rss+xml" title="Minor Matters" href="feed.xml">
<link rel="stylesheet" href="assets/atlas.css">
<script defer src="assets/atlas.js"></script>
<script defer src="assets/explore.js?v=1d26314"></script>'''

# Dates are editorial snapshots, not boundaries of the periods shown.
ROWS = [
(-3000,'约前 3000 · c. 3000 BCE','两河流域已有泥板文字 / Writing on clay in Mesopotamia','长江下游 · 良渚文化 / Liangzhu','巨石阵最早的环形土工遗迹 / First Stonehenge earthwork','https://www.britishmuseum.org/sites/default/files/2019-09/Visit_Mesopotamia_KS2b.pdf#page=5'),
(-2500,'约前 2500 · c. 2500 BCE','古埃及第四王朝的吉萨金字塔群已现规模 / Giza’s great pyramids take shape','良渚文化晚期 / Late Liangzhu','巨石阵竖起巨石 / Stones raised at Stonehenge','https://www.metmuseum.org/es/essays/egypt-in-the-old-kingdom-ca-2649-2150-b-c'),
(-1750,'约前 1750 · c. 1750 BCE','巴比伦的汉谟拉比石碑刻上判例 / Judgements carved on Hammurabi’s stele','中原早期青铜时代 / Early Bronze Age, Central Plains','青铜时代 / Bronze Age','https://www.louvre.fr/en/the-code-of-hammurabi'),
(-753,'传说前 753 · 753 BCE (legend)','罗马传统建城纪年 / Traditional founding date of Rome','东周 · 春秋 / Eastern Zhou','铁器时代早期 / Early Iron Age','https://whc.unesco.org/en/list/91/'),
(-196,'前 196 · 196 BCE','埃及颁布罗塞塔石碑所载法令 / Decree on the Rosetta Stone','西汉 / Western Han','铁器时代 / Iron Age','https://www.britishmuseum.org/sites/default/files/2022-10/Hieroglyphs_unlocking_ancient_Egypt_large_print_guide_The_British_Museum.pdf#page=22'),
(-27,'前 27 · 27 BCE','屋大维获奥古斯都称号 / Octavian becomes Augustus','西汉 / Western Han','铁器时代 / Iron Age','https://www.metmuseum.org/essays/augustan-rule-27-b-c-14-a-d'),
(200,'约 200 · c. 200 CE','墨西哥中部的特奥蒂瓦坎正在发展 / Teotihuacan grows in central Mexico','东汉末年 / Late Eastern Han','罗马不列颠 / Roman Britain','https://whc.unesco.org/en/list/414'),
(900,'约 900 · c. 900','高棉都城在吴哥地区兴起 / Khmer capitals emerge around Angkor','晚唐 / Late Tang','英格兰 · 盎格鲁-撒克逊时期 / Anglo-Saxon England','https://whc.unesco.org/en/list/668'),
(1200,'约 1200 · c. 1200','吴哥是高棉帝国的中心 / Angkor at the heart of the Khmer Empire','南宋与金并立 / Southern Song and Jin','中世纪英格兰 / Medieval England','https://whc.unesco.org/en/list/668'),
(1455,'约 1455 · c. 1455','美因茨印出古腾堡《圣经》 / Gutenberg Bible printed in Mainz','明 / Ming','中世纪英格兰 / Medieval England','https://loc.gov/exhibits/bibles/the-gutenberg-bible.html'),
(1550,'约 1550 · c. 1550','西非廷巴克图处于文化与贸易繁盛期 / Timbuktu flourishes in West Africa','明 / Ming','英格兰 · 都铎王朝 / Tudor England','https://whc.unesco.org/en/list/119'),
(1805,'1805','特拉法尔加海战 / Battle of Trafalgar','清 · 嘉庆 / Qing · Jiaqing','乔治三世在位 / George III','https://www.rmg.co.uk/collections/objects/rmgc-object-12040'),
(1851,'1851','伦敦万国工业博览会 / Great Exhibition in London','清 · 咸丰 / Qing · Xianfeng','维多利亚时期 / Victorian era','https://www.vam.ac.uk/articles/the-great-exhibition-of-1851'),
(1869,'1869','苏伊士运河通航 / Suez Canal opens','清 · 同治 / Qing · Tongzhi','维多利亚时期 / Victorian era','https://www.suezcanal.gov.eg/English/Pages/FAQ.aspx'),
(1876,'1876','贝尔取得美国电话专利 / Bell patents the telephone in the US','清 · 光绪 / Qing · Guangxu','维多利亚时期 / Victorian era','https://guides.loc.gov/chronicling-america-telephone-invention'),
(1889,'1889','巴黎埃菲尔铁塔落成 / Eiffel Tower inaugurated','清 · 光绪 / Qing · Guangxu','维多利亚时期 / Victorian era','https://www.toureiffel.paris/en/news/events/eiffel-tower-celebrates-its-125th-anniversary-online'),
(1903,'1903','莱特兄弟实现动力飞行 / Wright brothers fly at Kill Devil Hills','清 · 光绪 / Qing · Guangxu','爱德华七世在位 / Edward VII','https://www.loc.gov/exhibits/dreamofflight/dream-overview.html'),
(1945,'1945','联合国成立 / United Nations founded','中华民国时期 / Republic of China','第二次世界大战结束 / End of WWII','https://www.un.org/en/about-us/un-charter'),
(1969,'1969','阿波罗 11 号登月 / Apollo 11 lands on the Moon','中华人民共和国 / People’s Republic of China','伊丽莎白二世在位 / Elizabeth II','https://www.nasa.gov/mission/apollo-11/'),
(1989,'1989','欧洲核子研究中心诞生万维网构想 / Web proposed at CERN','中华人民共和国 / People’s Republic of China','伊丽莎白二世在位 / Elizabeth II','https://home.cern/science/computing/the-birth-of-the-web'),
(2026,'2026','联合国国际草原和牧民年 / International Year of Rangelands and Pastoralists','中华人民共和国 / People’s Republic of China','查尔斯三世在位 / Charles III','https://digitallibrary.un.org/record/3965711/files/A_RES_76_253-EN.pdf')
]

ATLAS = '''<section class="atlas" hidden aria-label="历史地图 / Historical map">
<div class="atlasbar"><h2>同一时代 <i>Across time</i></h2>
<div><button id="prev" aria-label="上个时间点 / Previous">←</button>
<select id="when" aria-label="选择年份 / Year"></select>
<button id="next" aria-label="下个时间点 / Next">→</button></div></div>
<div class="ocean"><div class="earth"><img src="assets/atlas.svg" width="1440" height="720" alt="世界海陆轮廓 / World coastlines">
<button class="pin"></button><button class="pin"></button><button class="pin"></button>
<span id="place"></span></div></div>
<div class="scrub"><input id="time" type="range" min="0" value="0" step="1" aria-label="拖动切换年代 / Explore dates">
<div id="ticks"></div></div>
<div id="places" aria-live="polite"></div>
<div class="key"><a id="evidence" target="_blank" rel="noopener noreferrer">事件出处 / Source ↗</a>
<span>地点示意 · 现代海岸线 · 年份间距不等比例 / Selected locations, modern coasts, uneven intervals</span>
<a href="https://www.naturalearthdata.com/about/terms-of-use/">Natural Earth</a></div>
</section>'''

def timeline():
    related = {1805:'2026-12-18', 1903:'2026-12-17'}
    lines = []
    for year, label, event, cn, uk, url in ROWS:
        period = sum(year >= boundary for boundary in [1, 1500, 1900])
        read = (f'<a class="more" href="archive/minor-matters/{related[year]}.html">读本刊 / Read →</a>'
                if year in related else '')
        lines.append(f'''<li data-year="{year}" data-period="{period}"><b>{label}</b>
        <div><small>世界 / World</small><a href="{url}" target="_blank" rel="noopener noreferrer">{event} ↗</a>{read}</div>
        <div><small>中国 / China</small>{cn}</div><div><small>不列颠 / Britain</small>{uk}</div></li>''')
    return ATLAS + '''<section class="desk"><small>3000 BCE — 2026 CE</small>
    <h2>年代对照 <i>Chronology</i></h2>
    <p>巨石阵刚挖出第一圈壕沟时，长江下游已有良渚文化。沿着年份往下读，横向比较各地。<br>
    <span lang="en">Follow five millennia down the page. Read across to compare places.</span></p>
    <p class="note">选取历史切片，行距不代表时长。早期地名指今天的地域，分期可能重叠。点世界事件查看出处。<br>Selected snapshots, not to scale. Early labels refer to regions. Follow event links for sources.</p>
    <div class="tools" id="eras" hidden>''' + ''.join(
        f'<button type="button" data-era="{i}" aria-pressed="{str(i==-1).lower()}">{s}</button>'
        for i,s in enumerate(['全部 / All','公元前 / BCE','1–1499','1500–1899','1900–2026'],-1)) + '''
    </div><ol class="epochs">''' + ''.join(lines) + '''</ol>
    <p class="note">分期与遗址 / Periods &amp; sites ·
    <a href="https://whc.unesco.org/en/list/1592/">良渚 / Liangzhu</a> ·
    <a href="https://www.english-heritage.org.uk/visit/places/stonehenge/history-and-stories/building-stonehenge">Stonehenge</a> ·
    <a href="https://afe.easia.columbia.edu/timelines/china_timeline.htm">Columbia University</a> ·
    <a href="https://www.metmuseum.org/it/toah/hd/chem/hd_chem.htm">The Met</a> ·
    <a href="https://www.english-heritage.org.uk/learn/story-of-england">English Heritage</a> ·
    <a href="https://www.royal.uk/queen-victoria">Victoria</a> · <a href="https://www.royal.uk/edward-vii">Edward VII</a> · <a href="https://www.royal.uk/queen-elizabeth-iis-accession-and-coronation">Elizabeth II</a> · <a href="https://www.britishmuseum.org/sites/default/files/2019-09/visit-resource_prehistoric-britain-KS2.pdf">Prehistoric Britain</a> · <a href="https://www.metmuseum.org/de/toah/ht/03/eac.html">Early China</a></p></section>'''

THOUGHTS = f'''<section class="desk"><small>READERS’ QUESTIONS　 /　读者来信</small>
<h2>提问墙 <i>Thought Bubble</i></h2>
<p>最近，有什么小事让你好奇？<br><span lang="en">What little thing have you been wondering about?</span></p>
<div id="floatbar"><button type="button" hidden id="pause">暂停漂浮 / Pause</button>
<button hidden id="pick">抽一个问题 / Draw one</button>
<a href="thoughts.html#idea">＋ 我要提问 / Ask</a></div>
<p id="poolStatus" role="status">候选问题 / Shortlist</p>
<div id="pool"></div>
<form id="question" action="{REPO}/issues/new" method="get" target="_blank" rel="noopener">
<label for="idea">写下你的问题 / Your question</label>
<input id="idea" required maxlength="120" placeholder="写下一个你想弄明白的问题…" autocomplete="off">
<p class="note">下一步登录 GitHub，在标题中保留 [Thought Bubble]，确认后公开发布。请勿填写个人信息。<br>
Sign in to GitHub and keep the prefix. Questions and usernames are public once submitted. Leave out private details.</p>
<button type="submit" hidden>去 GitHub 确认 / Review on GitHub ↗</button>
<a href="{REPO}/issues/new?title=%5BThought%20Bubble%5D%20" id="manual">公开提问 / Submit ↗</a></form>
<h3>候选问题 / Shortlist</h3>
<p class="note">编辑审核后上墙。抽取只作参考，不会改变排期。<br>Reviewed suggestions only. Drawing a question does not schedule it.</p>
<div class="tools">
<a href="{REPO}/issues?q=is%3Aissue%20in%3Atitle%20%22Thought%20Bubble%22">全部公开投稿 / All submissions ↗</a></div>
</section>'''

def metadata(path, title, issue=None):
    url = SITE + path
    desc = (escape(summary(issue)) if issue else
            title + ' · 每天，弄明白一件小事。One small question, every day.')
    kind = 'article' if issue else 'website'
    image = ''
    if issue and issue.cover:
        cover = escape(urljoin(SITE, unescape(issue.cover)))
        image = f'<meta property="og:image" content="{cover}">'
    return f'''<link rel="canonical" href="{url}">
<meta name="description" content="{desc}">
<meta property="og:site_name" content="小题大作 · Minor Matters">
<meta property="og:title" content="{title}">
<meta property="og:type" content="{kind}">
<meta property="og:url" content="{url}">
<meta property="og:description" content="{desc}">
<meta name="twitter:card" content="summary_large_image">{image}'''

def export(out, issues):
    paths = ['','archive/minor-matters/index.html','timeline.html','thoughts.html']
    items = []
    for issue in issues:
        paths.append(issue.url)
        url = SITE + issue.url
        items.append(f'<item><title>{issue.zh} · {issue.en}</title><link>{url}</link>'
                     f'<guid>{url}</guid><description>{issue.day} · {escape(summary(issue))}</description></item>')
    urls = ''.join(f'<url><loc>{SITE}{path}</loc></url>' for path in paths)
    (out/'sitemap.xml').write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>',encoding='utf-8')
    (out/'feed.xml').write_text(f'<rss version="2.0"><channel><title>小题大作 · Minor Matters</title>'
        f'<link>{SITE}</link><description>One small question, every day.</description>'
        + ''.join(items[:30]) + '</channel></rss>',encoding='utf-8')
