"""Build the homepage and a static, date-addressable journal archive."""
import argparse
from dataclasses import dataclass
from datetime import date
from html import escape
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
import re
import shutil
import explore
import reading

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = 'archive/minor-matters/'
START = '<!-- latest-issue:start -->'
END = '<!-- latest-issue:end -->'


@dataclass
class Issue:
    day: str
    zh: str
    en: str
    html: str
    cover: str

    @property
    def url(self):
        return f'{ARCHIVE}{self.day}.html'


class Headline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.field = None
        self.names = {'strong': [], 'em': []}
        self.in_summary = False
        self.issue_found = False
        self.cover = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'details' and 'issue' in attrs.get('class', '').split():
            self.issue_found = True
        if tag == 'img' and not self.cover:
            self.cover = attrs.get('src', '')
        if tag == 'summary':
            self.in_summary = not any(self.names.values())
        elif self.in_summary and tag in self.names:
            self.field = tag

    def handle_endtag(self, tag):
        if tag == 'summary':
            self.in_summary = False
        if tag == self.field:
            self.field = None

    def handle_data(self, data):
        if self.field:
            self.names[self.field].append(data)


def read_issue(path):
    day = date.fromisoformat(path.stem)
    if day.isoformat() != path.stem:
        raise ValueError(f'Expected YYYY-MM-DD in {path.name}')
    html = path.read_text(encoding='utf-8').strip()
    title = Headline()
    title.feed(html)
    zh, en = (''.join(title.names[k]).strip() for k in ('strong', 'em'))
    if not (title.issue_found and zh and en):
        raise ValueError(f'Missing issue or bilingual headline in {path}')
    # The newest issue and individual permalink always start expanded.
    html = re.sub(r'<details\b([^>]*)>', lambda m: m[0] if re.search(r'\sopen(?:\s|=|$)', m[1])
                  else '<details open' + m[1] + '>', html, count=1)
    return Issue(day.isoformat(), escape(zh), escape(en), html, escape(title.cover))


def listing(issues, searchable=False):
    rows = []
    for issue in issues:
        thumbnail = ''
        if issue.cover:
            thumbnail = f'<img loading="lazy" alt="" src="{issue.cover}" referrerpolicy="no-referrer">'
        attributes = ''
        if searchable:
            body = reading.plain(issue.html.split('<section class="sources"')[0])
            attributes = f' data-topic="{escape(reading.category(issue))}" data-search="{escape(body)}"'
        rows.append(
            f'<li{attributes}><a href="{issue.url}">'
            f'<time datetime="{issue.day}">{issue.day}</time>'
            f'<span>{issue.zh}<small lang="en">{issue.en}</small></span>'
            f'{thumbnail}</a></li>'
        )
    return '<ul class="issue-list">' + ''.join(rows) + '</ul>'


def archive_index(issues):
    sections = []
    for month, group in groupby(issues, key=lambda issue: issue.day[:7]):
        year, number = month.split('-')
        sections.append(
            f'<section class="month"><h3>{year} 年 {int(number)} 月</h3>'
            f'{listing(group, searchable=True)}</section>'
        )
    return ''.join(sections)


def dateline(issue, previous=None):
    content = f'<time datetime="{issue.day}">{issue.day}</time>'
    if previous:
        content += f'<a href="{previous.url}">← 上一期　{previous.zh}</a>'
    return f'<div class="issue-date">{content}</div>'


def navigation(links):
    return '<nav class="issue-links" aria-label="期刊导航">' + ''.join(links) + '</nav>'



def view_script(key):
    return f'<script defer src="assets/views.js" data-page="{escape(key)}"></script>'


def build(data, out):
    issues = [read_issue(p) for p in sorted(data.glob('*.html'), reverse=True)]
    if not issues:
        raise ValueError(f'No dated issues in {data}')
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    home = home.replace('</head>', explore.HEAD + '</head>').replace('</nav>', explore.NAV + '</nav>', 1)
    before, rest = home.split(START)
    _, after = rest.split(END)
    shutil.copytree(ROOT / 'assets', out / 'assets')
    # Preserve other archive sections authored alongside the journal.
    if (ROOT / 'archive').exists():
        for section in (ROOT / 'archive').iterdir():
            if section.name in {'index.html', 'minor-matters'}:
                continue
            dest = out / 'archive' / section.name
            dest.parent.mkdir(exist_ok=True)
            if section.is_dir():
                shutil.copytree(section, dest)
            else:
                shutil.copy2(section, dest)
    head, tail = before.split('<body><main>')
    masthead = tail.strip()
    after = after.replace('<footer>', '<footer><a href="feed.xml">订阅 / RSS</a>', 1)
    footer = '</main>' + after.split('</main>', 1)[1]
    latest = issues[0]
    previous = issues[1] if len(issues) > 1 else None
    all_link = f'<a href="{ARCHIVE}index.html">全部 {len(issues)} 期 / All issues →</a>'
    permalink = f'<a href="{latest.url}">本期链接 / Permalink</a>'
    modes = ('<div id="modes" class="tools" hidden role="group" aria-label="正文语言 / Reading mode">'
             '<button data-mode="both">对照 / Both</button><button data-mode="zh">中文</button>'
             '<button data-mode="en">English</button></div>')
    feature = dateline(latest, previous) + modes + latest.html + navigation([permalink, all_link])
    if previous:
        feature += (
            '<section class="recent"><h2>近期文章 / Recent issues</h2>'
            + listing(issues[1:6]) + '</section>'
        )
    home_head = before.replace('</head>', explore.metadata('', latest.zh, latest) + view_script(latest.day) + '</head>')
    (out / 'index.html').write_text(home_head + START + '\n' + feature + '\n' + END + after, encoding='utf-8')

    def page(path, title, body, issue=None):
        dest = out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        base = '../' * (len(Path(path).parts) - 1)
        meta = head.replace('<title>小题大作 · Minor Matters</title>',
                            f'<base href="{base}">\n<title>{title} · 小题大作</title>')
        schema = reading.schema(issue, explore.SITE) if issue else ''
        key = issue.day if issue else {
            'timeline.html': 'timeline', 'thoughts.html': 'thoughts',
            'archive/index.html': 'archive', ARCHIVE + 'index.html': 'archive',
        }[path]
        meta = meta.replace('</head>', explore.metadata(path, title, issue) + schema
                            + view_script(key) + '</head>')
        dest.write_text(meta + '<body><main>' + masthead + body + footer, encoding='utf-8')

    explore.export(out, issues)
    page('timeline.html', '同一时代 · Across time', explore.timeline())
    page('thoughts.html', '提问墙 · Thought Bubble', explore.THOUGHTS)
    index = reading.archive_tools(issues) + archive_index(issues)
    count = f'<span class="archive-count">共 {len(issues)} 期</span>'
    page('archive/index.html', '档案',
         '<h2 class="archive-heading">档案 / Archive</h2>'
         f'<div class="series"><a href="{ARCHIVE}index.html">小题大作 · Minor Matters</a>{count}</div>'
         + index)
    page(ARCHIVE + 'index.html', '小题大作往期',
         f'<h2 class="archive-heading">小题大作往期 {count}</h2>' + index)
    for i, issue in enumerate(issues):
        links = []
        if i + 1 < len(issues):
            older = issues[i + 1]
            links.append(f'<a href="{older.url}">← 上一期　{older.zh}</a>')
        links.append(all_link)
        if i:
            newer = issues[i - 1]
            links.append(f'<a href="{newer.url}">下一期　{newer.zh} →</a>')
        page(issue.url, issue.zh, dateline(issue) + modes + issue.html + navigation(links) + reading.suggestions(issue, issues), issue)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.resolve() == ROOT or list(args.output.glob('*')):
        parser.error('Use a new or empty build directory')
    args.output.mkdir(parents=True, exist_ok=True)
    build(args.data, args.output)
