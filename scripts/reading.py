"""Editorial notes and static archive controls. Dates refer to permanent issues."""
from html import escape, unescape
from html.parser import HTMLParser
import json
import re

NOTES = {
    '2026-12-10': ('一张写满密码的明信片，藏着英国邮政把背面一分为二的缘由。', 'A coded postcard holds a clue to the divided back.', '16 18'),
    '2026-12-11': ('围城中的巴黎，一张圣诞菜单怎样凑齐了大象汤和冰镇香槟？', 'A Christmas menu from besieged Paris pairs elephant soup with chilled champagne.', '13 18'),
    '2026-12-12': ('老照片里，上午十一点二十分，格林尼治门口的钟却指着二十三点二十分。', 'Why did the Greenwich gate clock once show 23:20 before lunch?', '14 17'),
    '2026-12-13': ('从茶单上的两个名字追到闽北的茶树，再闻一闻桂皮和桂花的区别。', 'Two names on a tea menu lead back to the tea gardens of northern Fujian.', '11 16'),
    '2026-12-14': ('沿着几道流星的轨迹往回找，先找到一片星空，再找到一颗小行星。', 'Trace the Geminids back across the sky to a puzzle involving an asteroid.', '12 17'),
    '2026-12-15': ('把车站排在一条线上，换乘少了，去朋友家吃晚饭会更快吗？', 'A dinner invitation puts the promise of a city on a single line to the test.', '12 10'),
    '2026-12-16': ('翻开两本初版小说，看看简·奥斯汀的读者怎样认出同一位匿名作者。', 'Two first editions show how readers could recognise Jane Austen without seeing her name.', '10 17'),
    '2026-12-17': ('相机先对准一片空地，镜头里却留下了飞机刚离地的一瞬间。', 'A camera aimed at empty sand caught the Wright Flyer just as it lifted off.', '16 14'),
    '2026-12-18': ('特拉法尔加海战前，信号官建议改掉一个词，省下了七次升旗。', 'One small edit saved Nelson’s signal crew seven hoists before Trafalgar.', '10 11'),
}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, text):
        self.parts.append(text)


def plain(markup):
    reader = Text()
    reader.feed(markup)
    return ' '.join(''.join(reader.parts).split())


def summary(issue):
    if issue.day in NOTES:
        return ' '.join(NOTES[issue.day][:2])
    match = re.search(r'<p\b[^>]*>(.*?)</p>', issue.html, re.S)
    intro = plain(match[1]) if match else unescape(issue.zh)
    return (intro[:90] + '…' if len(intro) > 90 else intro) + ' ' + unescape(issue.en)


def category(issue):
    match = re.search(r'class="issue-no">([^<]+)', issue.html)
    return ' '.join(unescape(match[1]).split('/', 1)[-1].split()) if match else '其他 Other'


def archive_tools(issues):
    options = ''.join(f'<option>{escape(c)}</option>' for c in sorted(set(map(category, issues))))
    return f'''<section class="finder" hidden aria-label="查找往期 / Find an issue">
    <div class="queries">
      <input type="search" aria-label="搜索 / Search" placeholder="搜标题、正文或日期 / Search both languages">
      <select aria-label="栏目 / Topic"><option value="">全部栏目 / Topics</option>{options}</select>
      <select aria-label="阅读记录 / History">
        <option value="">全部 / All</option><option value="liked">已赞 / Liked</option>
        <option value="fresh">未打开 / Unopened</option><option value="seen">打开过 / Opened</option>
      </select>
    </div>
    <div class="tools"><button id="surprise">随机读一篇 / Surprise me</button>
    <button id="clear-search">重置 / Reset</button><span role="status"></span></div>
    <small>优先抽取筛选结果中未打开的文章。打开和点赞记录仅存在本浏览器。<br>
    Unopened matches come first in the draw. History and likes stay in this browser.</small></section>'''


def suggestions(issue, issues):
    picks = [issue.day[:8] + d if len(d) == 2 else d for d in NOTES.get(issue.day, ('', '', ''))[2].split()]
    by_day = {other.day: other for other in issues}
    related = [by_day[d] for d in picks if d in by_day]
    if not related:
        related = [x for x in issues if x != issue and category(x) == category(issue)][:2]
    if not related:
        return ''
    links = ''.join(f'<a href="{x.url}"><small>{escape(category(x))}</small>'
                    f'{x.zh}<i lang="en">{x.en}</i></a>' for x in related)
    return f'<aside class="continue"><h2>再看一个问题 / Keep reading</h2><div>{links}</div></aside>'


def schema(issue, site):
    data = dict(headline=unescape(issue.zh), alternativeHeadline=unescape(issue.en),
                datePublished=issue.day, description=summary(issue), inLanguage=['zh-CN','en'],
                url=site + issue.url, articleSection=category(issue))
    data.update({'@context':'https://schema.org','@type':'Article',
                 'editor': {'@type':'Person','name':'Frankie'}})
    if issue.cover:
        from urllib.parse import urljoin
        data['image'] = urljoin(site, unescape(issue.cover))
    return '<script type="application/ld+json">' + json.dumps(data).replace('<',r'\u003c') + '</script>'
