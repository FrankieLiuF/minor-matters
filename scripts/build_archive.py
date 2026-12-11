"""Build the homepage and a static, date-addressable journal archive."""
import argparse
from datetime import date
from html import escape
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = 'archive/minor-matters/'
START = '<!-- latest-issue:start -->'
END = '<!-- latest-issue:end -->'


class Headline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.field = None
        self.names = {'strong': [], 'em': []}
        self.in_summary = False
        self.issue_found = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'details' and 'issue' in attrs.get('class', '').split():
            self.issue_found = True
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
    return day.isoformat(), escape(zh), escape(en), html


def build(data, out):
    issues = [read_issue(p) for p in sorted(data.glob('*.html'), reverse=True)]
    if not issues:
        raise ValueError(f'No dated issues in {data}')
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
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
    footer = '</main>' + after.split('</main>', 1)[1]
    today, _, _, latest = issues[0]
    def stamp(day):
        return f'<p class="issue-date"><time datetime="{day}">{day}</time></p>'
    (out / 'index.html').write_text(before + START + '\n' + stamp(today) + latest + '\n' + END + after)
    def page(path, title, body):
        dest = out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        depth = len(Path(path).parts) - 1
        meta = head.replace('<title>小题大作 · Minor Matters</title>', f'<base href="{"../" * depth}">\n<title>{title} · 小题大作</title>')
        dest.write_text(meta + '<body><main>' + masthead + body + footer)
    home_link = '<a href="index.html">首页</a>'
    hub = '<a href="archive/index.html">档案</a>'
    archive_link = f'<a href="{ARCHIVE}index.html">小题大作往期</a>'
    def crumb(items):
        return '<nav class="breadcrumb" aria-label="当前位置">' + ' / '.join(items) + '</nav>'
    page('archive/index.html', '档案', crumb([home_link, '档案']) +
         '<h2 class="archive-heading">档案 / Archive</h2><section class="archive-section"><h3>' +
         archive_link + '</h3><span class="archive-count">中英双语小刊 · ' + str(len(issues)) + ' 期</span></section>')
    body = [crumb([home_link, hub, '小题大作往期']), '<h2 class="archive-heading">小题大作往期</h2>',
            stamp(today), latest, f'<nav class="issue-links"><a href="{ARCHIVE}{today}.html">本期独立链接</a></nav>']
    for month, group in groupby(issues, key=lambda item: item[0][:7]):
        body.append(f'<section class="month"><h3>{month[:4]} 年 {int(month[5:])} 月</h3><ul>')
        for day, zh, en, _ in group:
            body.append(f'<li><time datetime="{day}">{day}</time><a href="{ARCHIVE}{day}.html">{zh}<small lang="en">{en}</small></a></li>')
        body.append('</ul></section>')
    page(ARCHIVE + 'index.html', '小题大作往期', ''.join(body))
    for i, (day, zh, _, article) in enumerate(issues):
        links = [archive_link]
        if i + 1 < len(issues):
            links.append(f'<a href="{ARCHIVE}{issues[i+1][0]}.html">上一期</a>')
        if i:
            links.append(f'<a href="{ARCHIVE}{issues[i-1][0]}.html">下一期</a>')
        page(ARCHIVE + day + '.html', zh, crumb([home_link, hub, archive_link]) +
             stamp(day) + article + '<nav class="issue-links">' + ''.join(links) + '</nav>')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.resolve() == ROOT or list(args.output.glob('*')):
        parser.error('Use a new or empty build directory')
    args.output.mkdir(parents=True, exist_ok=True)
    build(args.data, args.output)
