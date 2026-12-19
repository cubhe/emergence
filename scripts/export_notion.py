#!/usr/bin/env python3
"""Export a Notion page tree to Markdown via the REST API.

Usage: export_notion.py <root_page_id> <out_dir>
Crawls child pages recursively, caches raw blocks to <out_dir>/../.notion_cache.json,
writes one .md per page (page with sub-pages -> folder/README.md).
Binary files (pdf/image/file) are NOT downloaded; they are listed as placeholders.
"""
import json, os, re, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

KEY = [l.split('=', 1)[1].strip().strip('"\'') for l in
       open(os.path.expanduser('~/.claude/skills/notion-write/.env')) if l.startswith('NOTION_API_KEY')][0]
API = 'https://api.notion.com/v1'


def get(url):
    for attempt in range(8):
        req = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + KEY,
                                                   'Notion-Version': '2022-06-28'})
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(float(e.headers.get('Retry-After') or 2 * (attempt + 1)))
                continue
            print('HTTP', e.code, url, e.read()[:200], file=sys.stderr)
            return None
        except Exception as e:  # network hiccup
            time.sleep(2 * (attempt + 1))
    return None


def children(bid):
    out, cur = [], None
    while True:
        u = f'{API}/blocks/{bid}/children?page_size=100' + (f'&start_cursor={cur}' if cur else '')
        d = get(u)
        if not d:
            break
        out += d['results']
        if not d.get('has_more'):
            break
        cur = d['next_cursor']
    return out


def fetch_tree(bid):
    """Return block list with nested '_children' (not descending into child pages)."""
    blocks = children(bid)
    need = [b for b in blocks if b.get('has_children') and b['type'] not in ('child_page', 'child_database')]
    with ThreadPoolExecutor(4) as ex:
        for b, kids in zip(need, ex.map(lambda b: fetch_tree(b['id']), need)):
            b['_children'] = kids
    return blocks


def nid(x):
    return x.replace('-', '')


# ---------------- crawl ----------------
pages = {}  # id -> {title, parent, blocks, kids:[ids]}


def crawl(pid, title, parent):
    pid = nid(pid)
    if pid in pages:
        return
    print('fetch', title[:60], file=sys.stderr)
    blocks = fetch_tree(pid)
    pages[pid] = {'title': title, 'parent': parent, 'blocks': blocks, 'kids': []}
    if parent:
        pages[parent]['kids'].append(pid)

    def walk(bs):
        for b in bs:
            if b['type'] == 'child_page':
                yield b
            yield from walk(b.get('_children', []))

    for b in walk(blocks):
        crawl(b['id'], b['child_page']['title'], pid)


# ---------------- paths ----------------
def slug(title):
    parts = [p.strip() for p in title.split('｜')]
    m = re.match(r'^([A-G]\d{2})$', parts[0])
    if m and len(parts) >= 2:
        base = f'{parts[0]}-{parts[1]}'
    else:
        base = title
    base = re.sub(r'[\\/:*?"<>|｜：·]+', '-', base)
    base = re.sub(r'[\s&,.;()（）《》？?！!\'’“”]+', '-', base)
    base = re.sub(r'-+', '-', base).strip('-')
    base = re.sub(r'^[^\w\u4e00-\u9fff]+', '', base)  # drop leading emoji
    return base[:80].strip('-') or 'untitled'


paths = {}


LAYOUT = {
    '43851f3253a981c39ad9d69b8f0f2301': 'papers',
    '43951f3253a9819e8865ec8c9f035b0d': 'papers/A-内容与变换',
    '43951f3253a9815aa38eda87aa98078a': 'papers/B-几何靠什么涌现',
    '43951f3253a98101b195ee19a80a41bf': 'papers/C-SMT谱系',
    '43951f3253a9814a8656c7d01f566d50': 'papers/D-涌现的边界',
    '43951f3253a981fd8ef0c4a36b2ba3b5': 'papers/E-光场和相机',
    '43951f3253a9816387b7d3d7ada6f3a2': 'papers/F-立场文章',
    '43951f3253a981f7a9e6e2e359e1cadf': 'papers/G-预测冗余与抽象理论',
    '43951f3253a9811badb1e8e9172043b9': 'discussions/讨论01-隐式表征如何涌现',
    '43951f3253a981549b3bfdc7bbd01572': 'discussions/讨论02-光场几何与3DGS',
    '43951f3253a9818c9f02c56ef40fefcf': 'discussions/From-Redundancy-to-Emergence.md',
    '43851f3253a981c1985ddc3755f317d4': 'notes/从预测到抽象-24篇双语导读',
    '43a51f3253a98193aeebed419972a968': 'notes/尝试01-Rosetta-Neurons',
}
ROOT_OUT = None


def assign(pid, d):
    p = pages[pid]
    name = slug(p['title'])
    if pid in LAYOUT:
        tgt = os.path.join(ROOT_OUT, LAYOUT[pid])
        if tgt.endswith('.md'):
            paths[pid] = tgt; return
        paths[pid] = os.path.join(tgt, 'README.md')
        for k in p['kids']:
            assign(k, tgt)
        return
    if p['parent'] and pages[p['parent']]['parent'] is None and not p['kids']:
        d = os.path.join(ROOT_OUT, 'notes')
    if p['kids']:
        folder = os.path.join(d, name) if p['parent'] else d
        paths[pid] = os.path.join(folder, 'README.md')
        for k in p['kids']:
            assign(k, folder)
    else:
        paths[pid] = os.path.join(d, name + '.md')


# ---------------- render ----------------
files_seen = []


def link_for(target, cur):
    target = nid(target)
    if target in paths:
        return os.path.relpath(paths[target], os.path.dirname(paths[cur])).replace(' ', '%20')
    return f'https://www.notion.so/{target}'


def rt(arr, cur):
    s = ''
    for t in arr or []:
        typ = t['type']
        if typ == 'equation':
            s += f"${t['equation']['expression']}$"
            continue
        if typ == 'mention':
            m = t['mention']
            if m['type'] == 'page':
                s += f"[{t['plain_text']}]({link_for(m['page']['id'], cur)})"
            elif m['type'] == 'database':
                s += f"[{t['plain_text']}]({link_for(m['database']['id'], cur)})"
            else:
                s += t['plain_text']
            continue
        txt = t['plain_text']
        if not txt:
            continue
        a = t.get('annotations', {})
        if a.get('code'):
            txt = f'`{txt}`'
        else:
            lead = len(txt) - len(txt.lstrip()); trail = len(txt) - len(txt.rstrip())
            core = txt.strip()
            if core:
                if a.get('bold'): core = f'**{core}**'
                if a.get('italic'): core = f'*{core}*'
                if a.get('strikethrough'): core = f'~~{core}~~'
                txt = txt[:lead] + core + (txt[len(txt) - trail:] if trail else '')
        href = t.get('href')
        if href and NOTION_HOSTED.search(href):
            txt = f'{txt}（Notion 附件 `{hosted_name(href)}`，未随仓库导出）'
            href = None
        if href:
            m = re.search(r'notion\.(?:so|com)/(?:.*?[-/])?([0-9a-f]{32})', href)
            if m and m.group(1) in paths:
                href = link_for(m.group(1), cur) + (('#' + href.split('#', 1)[1]) if '#' in href else '')
            txt = f'[{txt}]({href})'
        s += txt
    return s


NOTION_HOSTED = re.compile(r'X-Amz-|prod-files-secure|secure\.notion-static|file\.notion\.so|s3[.-][a-z0-9-]*\.amazonaws\.com')


def hosted_name(url):
    return urllib.request.unquote(os.path.basename(url.split('?')[0])) or 'file'


def file_name(obj):
    f = obj.get('file') or obj.get('external') or {}
    url = f.get('url', '')
    name = obj.get('name') or os.path.basename(url.split('?')[0])
    return urllib.request.unquote(name), obj.get('type'), url


def render(bs, cur, ind=0):
    out = []
    pad = '  ' * ind
    num = 0
    for b in bs:
        t = b['type']
        d = b.get(t, {})
        kids = b.get('_children', [])
        num = num + 1 if t == 'numbered_list_item' else 0
        if t == 'paragraph':
            out.append(pad + rt(d['rich_text'], cur)); out.append('')
            if kids: out += render(kids, cur, ind + 1)
        elif t in ('heading_1', 'heading_2', 'heading_3', 'heading_4'):
            lvl = min(int(t[-1]) + 1, 6)  # page title is H1
            text = rt(d['rich_text'], cur)
            if d.get('is_toggleable'):
                out.append(f'{pad}<details><summary><b>{text}</b></summary>\n')
                out += render(kids, cur, ind); out.append(pad + '</details>\n')
            else:
                out.append(f'{pad}{"#" * lvl} {text}'); out.append('')
                if kids: out += render(kids, cur, ind)
        elif t == 'bulleted_list_item':
            out.append(f'{pad}- {rt(d["rich_text"], cur)}')
            if kids: out += render(kids, cur, ind + 1)
        elif t == 'numbered_list_item':
            out.append(f'{pad}{num}. {rt(d["rich_text"], cur)}')
            if kids: out += render(kids, cur, ind + 1)
        elif t == 'to_do':
            out.append(f'{pad}- [{"x" if d.get("checked") else " "}] {rt(d["rich_text"], cur)}')
            if kids: out += render(kids, cur, ind + 1)
        elif t == 'toggle':
            out.append(f'{pad}<details><summary>{rt(d["rich_text"], cur)}</summary>\n')
            out += render(kids, cur, ind); out.append(pad + '</details>\n')
        elif t == 'quote':
            body = rt(d['rich_text'], cur).split('\n')
            out += [pad + '> ' + l for l in body]
            for l in render(kids, cur, 0):
                out.append(pad + '> ' + l if l else pad + '>')
            out.append('')
        elif t == 'callout':
            icon = (d.get('icon') or {}).get('emoji', '')
            body = (icon + ' ' + rt(d['rich_text'], cur)).strip().split('\n')
            out += [pad + '> ' + l for l in body]
            for l in render(kids, cur, 0):
                out.append(pad + '> ' + l if l else pad + '>')
            out.append('')
        elif t == 'code':
            lang = d.get('language', '')
            lang = '' if lang == 'plain text' else lang
            out.append(f'{pad}```{lang}')
            out += [pad + l for l in ''.join(x['plain_text'] for x in d['rich_text']).split('\n')]
            out.append(pad + '```'); out.append('')
        elif t == 'equation':
            out.append(f'{pad}$$\n{pad}{d["expression"]}\n{pad}$$'); out.append('')
        elif t == 'divider':
            out.append(pad + '---'); out.append('')
        elif t == 'child_page':
            out.append(f'{pad}- 📄 [{d["title"]}]({link_for(b["id"], cur)})')
        elif t == 'child_database':
            out.append(f'{pad}- 🗃️ {d["title"]} (Notion database: https://www.notion.so/{nid(b["id"])})')
        elif t == 'link_to_page':
            tgt = d.get('page_id') or d.get('database_id')
            title = pages.get(nid(tgt), {}).get('title', 'Notion page')
            out.append(f'{pad}- 🔗 [{title}]({link_for(tgt, cur)})')
        elif t in ('image', 'pdf', 'file', 'video', 'audio'):
            name, kind, url = file_name(d)
            cap = rt(d.get('caption'), cur)
            if kind == 'external' and not NOTION_HOSTED.search(url):
                out.append(f'{pad}{"!" if t == "image" else ""}[{cap or name}]({url})')
            else:
                files_seen.append((paths[cur], t, name))
                out.append(f'{pad}> 📎 *{t}: `{name}`*' + (f' — {cap}' if cap else '') + ' （Notion 附件，未随仓库导出）')
            out.append('')
        elif t in ('bookmark', 'embed', 'link_preview'):
            url = d.get('url', '')
            cap = rt(d.get('caption'), cur)
            if NOTION_HOSTED.search(url):
                files_seen.append((paths[cur], t, hosted_name(url)))
                out.append(f'{pad}> 📎 *{t}: `{hosted_name(url)}`*' + (f' — {cap}' if cap else '') + ' （Notion 附件，未随仓库导出）')
            else:
                out.append(f'{pad}[{cap or url}]({url})')
            out.append('')
        elif t == 'table':
            rows = kids
            for i, r in enumerate(rows):
                cells = [rt(c, cur).replace('|', '\\|').replace('\n', '<br>') for c in r['table_row']['cells']]
                out.append(pad + '| ' + ' | '.join(cells) + ' |')
                if i == 0:
                    out.append(pad + '|' + '---|' * len(cells))
            out.append('')
        elif t in ('column_list', 'column', 'synced_block', 'template'):
            out += render(kids, cur, ind)
        elif t == 'table_of_contents' or t == 'breadcrumb':
            pass
        else:
            out.append(f'{pad}<!-- unsupported block: {t} -->')
    return out


def main():
    root, outdir = nid(sys.argv[1]), sys.argv[2]
    cache = os.path.join(os.path.dirname(os.path.abspath(outdir)), '.notion_cache.json')
    global pages
    if os.path.exists(cache) and '--refresh' not in sys.argv:
        pages.update(json.load(open(cache)))
    else:
        meta = get(f'{API}/pages/{root}')
        title = ''.join(x['plain_text'] for x in next(
            v for v in meta['properties'].values() if v['type'] == 'title')['title'])
        crawl(root, title, None)
        json.dump(pages, open(cache, 'w'), ensure_ascii=False)
    global ROOT_OUT
    ROOT_OUT = outdir
    assign(root, outdir)
    for pid, p in pages.items():
        path = paths[pid]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        body = '\n'.join(render(p['blocks'], pid))
        body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'
        head = f'# {p["title"]}\n\n> Notion 原页：https://www.notion.so/{pid}\n\n'
        open(path, 'w').write(head + body)
    with open(os.path.join(os.path.dirname(os.path.abspath(outdir)), '.notion_files.tsv'), 'w') as f:
        for row in files_seen:
            f.write('\t'.join(row) + '\n')
    print(len(pages), 'pages;', len(files_seen), 'attachments skipped', file=sys.stderr)


if __name__ == '__main__':
    main()
