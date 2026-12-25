# -*- coding: utf-8 -*-
import html as H

MODES = [
    ('grid', '🧩', '图标网格'),
    ('cat',  '🎨', '主题分类'),
    ('kw',   '🔑', '关键词'),
    ('cover','🙈', '记忆遮盖'),
    ('flow', '⛓️', '逻辑脉络'),
]

def icon_memory_map(mid, title, subtitle, items, cats=None):
    """
    Build a compact switchable 5-mode icon memory map.
    items: list of dicts:
      - n: short number/code (e.g. '1', 'I.1', '1610', 'U')
      - ico: emoji icon
      - lab: full untruncated core-topic label
      - kw: short keyword / memory hook / year
      - cat: category key (matching cats)
      - color: hex or CSS var
      - href: anchor or page link (e.g. '#h1-a1' or 'head1.html')
    cats: list of (key, icon, label, color)
    """
    tabs = ''.join(
        f'<button type="button" class="mm-tab{" on" if i==0 else ""}" data-mm-mode="{k}" aria-pressed="{"true" if i==0 else "false"}">{ic} {lb}</button>'
        for i, (k, ic, lb) in enumerate(MODES)
    )
    cat_bar = ''
    if cats:
        pills = '<button type="button" class="mm-cat on" data-mm-cat="">全部</button>' + ''.join(
            f'<button type="button" class="mm-cat" data-mm-cat="{H.escape(k)}" style="--mc:{c}">{ic} {H.escape(lb)}</button>'
            for k, ic, lb, c in cats
        )
        cat_bar = f'<div class="mm-cats">{pills}</div>'
    cover_bar = '<div class="mm-covbar"><span class="tiny muted">点击单个卡片翻开自测，或：</span><button type="button" class="tb mm-cov-all">👁️ 全部显示</button></div>'
    cat_map = {k: (ic, lb, c) for k, ic, lb, c in (cats or [])}
    tiles = []
    for idx, it in enumerate(items, 1):
        c = it.get('color') or (cat_map[it['cat']][2] if it.get('cat') in cat_map else 'var(--a1)')
        cat_lb = cat_map[it['cat']][1] if it.get('cat') in cat_map else ''
        href = H.escape(it.get('href', '#'))
        n = H.escape(str(it.get('n', idx)))
        ico = it.get('ico', '📌')
        lab = H.escape(it['lab'])
        kw = H.escape(it.get('kw', ''))
        cat = H.escape(it.get('cat', ''))
        tiles.append(
            f'<a class="mm-tile" href="{href}" data-cat="{cat}" data-step="{idx}" style="--mc:{c}">'
            f'<span class="mm-top"><span class="mm-n">{n}</span><span class="mm-ico">{ico}</span>'
            f'{f"<span class=mm-tag>{H.escape(cat_lb)}</span>" if cat_lb else ""}</span>'
            f'<span class="mm-lab">{lab}</span>'
            f'{f"<span class=mm-kw>{kw}</span>" if kw else ""}'
            f'</a>'
        )
    sub_h = f'<p class="tiny muted mm-sub">{H.escape(subtitle)}</p>' if subtitle else ''
    return (
        f'<div class="mmap glass rv" id="mmap-{H.escape(mid)}" data-mode="grid">'
        f'<div class="mm-head"><div><b>🗺️ {H.escape(title)}</b>{sub_h}</div>'
        f'<div class="mm-tabs" role="tablist" aria-label="记忆图模式">{tabs}</div></div>'
        f'{cat_bar}{cover_bar}'
        f'<div class="mm-grid">{"".join(tiles)}</div>'
        f'</div>'
    )
