# -*- coding: utf-8 -*-
"""Build compact client-side search index data/search-index.json from built HTML pages."""
import json, re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
PAGES = [
    ('index.html', '总览'),
    ('history.html', '历史·地理'),
    ('maps.html', '地图册'),
    ('head1.html', '第一项'),
    ('head2.html', '第二项'),
    ('head34.html', '第三四项'),
    ('head5.html', '第五项'),
    ('topics.html','专题研读'),('compare.html', '三项对比'),
    ('texts-dort.html', '多特原文'),
    ('texts-creeds.html', '普世信经'),
    ('texts-belgic.html', '比利时信条'),
    ('texts-heidelberg.html', '海德堡'),
    ('memory.html', '记忆训练'),
    ('glossary.html', '术语表'),
    ('sources.html', '来源'),
]

def clean(s, limit=180):
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:limit]

def build():
    items = []
    for fname, cat in PAGES:
        p = ROOT / fname
        if not p.exists():
            continue
        soup = BeautifulSoup(p.read_text(encoding='utf-8'), 'lxml')
        main = soup.select_one('main')
        if not main:
            continue
        for tag in main.select('script,style,sup,.src-foot,.mm-tabs,.tools'):
            tag.decompose()
        # Index articles (.art)
        seen_ids = set()
        for art in main.select('article.art[id]'):
            aid = art['id']
            seen_ids.add(aid)
            h = art.select_one('h3,h4')
            title = clean(h.get_text(' ', strip=True), 80) if h else aid
            k = art.select_one('.kline')
            orig = art.select_one('.orig')
            body = clean((k.get_text(' ', strip=True) if k else '') + ' ' + (orig.get_text(' ', strip=True) if orig else ''), 200)
            items.append({'u': f'{fname}#{aid}', 'c': cat, 't': title, 'b': body})
        # Index glossary cards (.gl-card)
        for gl in main.select('.gl-card[id]'):
            gid = gl['id']
            seen_ids.add(gid)
            h = gl.select_one('h3,b')
            title = clean(h.get_text(' ', strip=True), 80) if h else gid
            body = clean(gl.get_text(' ', strip=True), 220)
            items.append({'u': f'{fname}#{gid}', 'c': cat, 't': title, 'b': body})
        # Index recitation items (.item[id])
        for it in main.select('.item[id]'):
            iid = it['id']
            if iid in seen_ids:
                continue
            seen_ids.add(iid)
            h = it.select_one('h3,h4,.q')
            title = clean(h.get_text(' ', strip=True), 90) if h else iid
            rt = it.select_one('.rtext')
            body = clean(rt.get_text(' ', strip=True) if rt else it.get_text(' ', strip=True), 180)
            items.append({'u': f'{fname}#{iid}', 'c': cat, 't': title, 'b': body})
        # Index major sections (h2[id])
        for h2 in main.select('h2[id]'):
            hid = h2['id']
            if hid in seen_ids:
                continue
            seen_ids.add(hid)
            title = clean(h2.get_text(' ', strip=True), 80)
            sec = h2.find_parent('section')
            body = clean(sec.get_text(' ', strip=True), 180) if sec else ''
            items.append({'u': f'{fname}#{hid}', 'c': cat, 't': title, 'b': body})
    out = ROOT / 'data' / 'search-index.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(items, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'search-index: {len(items)} entries, {out.stat().st_size} bytes')

if __name__ == '__main__':
    build()
