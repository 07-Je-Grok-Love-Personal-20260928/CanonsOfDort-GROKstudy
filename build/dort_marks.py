# -*- coding: utf-8 -*-
"""Canons of Dort Continental Reformed 6-category semantic marking engine + automated zero-leak gate.
STRICT RULE: wraps inline <span class="sem s-{cat}"> tags ONLY; never alters a single character of text."""
import re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

CATS = [
    ('core', [
        '无条件拣选', '特定救赎', '确定的补赎', '完全败坏', '全然败坏', '有效恩典',
        '不可抗拒的恩典', '圣徒蒙保守', '永恒美意', '基督宝血', '救恩的金链',
        '白白的恩典', '神的定旨', '主权拣选', '十字架', '蒙拣选', '归正', '重生',
        '称义', '得荣耀', '代赎', '补赎', '救赎', '赎罪', '拣选', '弃绝', '预定',
        '信心', '悔改', '中保', '元首', '宝血', '永生', '美意', '恩典'
    ]),
    ('cov', [
        '亚伯拉罕之约', '救赎之约', '行为之约', '恩典之约', '三项联合信条',
        '蒙恩之道', '三一神', '真信徒', '神的话语', '圣洗礼', '圣约儿女',
        '新约', '圣约', '圣父', '圣子', '圣灵', '福音', '圣礼', '圣餐',
        '圣道', '教会', '选民', '应许'
    ]),
    ('warn', [
        '半伯拉纠主义', '伯拉纠主义', '反律主义', '先行恩典', '宿命论', '决志主义',
        '抗辩派', '阿米念', '伯拉纠', '错谬', '驳斥', '误解', '傲慢', '绝望',
        '放纵', '跌倒', '罪责', '永死', '忿怒', '罪恶', '律法', '绝非', '不可'
    ]),
    ('pastor', [
        '荣耀归神', '甘心乐意', '救恩确据', '牧养安慰', '无亏的良心',
        '确据', '确信', '安慰', '谦卑', '敬畏', '宣教', '忠心', '感恩',
        '喜乐', '警醒', '祷告', '盼望', '圣洁', '爱神', '牧养', '怜悯', '慈爱', '信实'
    ]),
    ('struct', [
        '总而言之', '另一方面', '一方面', '第一', '第二', '第三', '第四', '第五',
        '首先', '其次', '最后', '正面', '反面', '其一', '其二', '其三'
    ]),
    ('logic', [
        '由此可见', '换言之', '因此', '然而', '因为', '所以', '不仅', '而且',
        '既不', '也不', '相反', '故此', '纵然', '既然', '以致', '并非', '而是', '反而'
    ]),
]

# Build single longest-match regex across all 6 categories
WORD_TO_CAT = {}
ALL_WORDS = []
for cat, words in CATS:
    for w in words:
        if w not in WORD_TO_CAT:
            WORD_TO_CAT[w] = cat
            ALL_WORDS.append(w)
ALL_WORDS.sort(key=len, reverse=True)
PATTERN = re.compile('(' + '|'.join(re.escape(w) for w in ALL_WORDS) + ')')

SKIP_TAGS = {'script', 'style', 'a', 'button', 'summary', 'h1', 'h2', 'h3', 'h4', 'sup', 'code', 'pre', 'svg', 'title', 'option', 'input', 'textarea', 'mark'}
SKIP_CLASSES = {'ref', 'sem', 'toc', 'crumb', 'src-foot', 'pager', 'mmap', 'quiz', 'm-core', 'm-key', 'm-hard', 'm-err', 'm-hook', 'm-dim', 'badge', 'pos-lk', 'chip', 'sec-n', 'pn'}

def should_skip(node):
    p = node.parent
    while p and getattr(p, 'name', None):
        if p.name in SKIP_TAGS:
            return True
        cls = set(p.get('class') or [])
        if cls & SKIP_CLASSES:
            return True
        p = p.parent
    return False

def mark_html_file(path: Path):
    raw = path.read_text(encoding='utf-8')
    soup = BeautifulSoup(raw, 'html.parser')
    main = soup.select_one('main')
    if not main:
        return 0
    total = 0
    # Process paragraph-level containers so per-block cap keeps reading clean & scannable
    blocks = main.select('p, li, td, .orig, .rtext, .call, .a, .ex, .ax, .kline, .cx')
    seen_nodes = set()
    for blk in blocks:
        used_words = set()
        blk_count = 0
        # Walk text nodes inside this block
        for tn in list(blk.descendants):
            if not isinstance(tn, NavigableString):
                continue
            if id(tn) in seen_nodes or not tn.parent:
                continue
            seen_nodes.add(id(tn))
            txt = str(tn)
            if len(txt.strip()) < 2 or should_skip(tn):
                continue
            if not PATTERN.search(txt):
                continue
            parts = []
            last = 0
            changed = False
            for m in PATTERN.finditer(txt):
                w = m.group(1)
                if w in used_words or blk_count >= 12:
                    continue
                used_words.add(w)
                blk_count += 1
                total += 1
                changed = True
                if m.start() > last:
                    parts.append(NavigableString(txt[last:m.start()]))
                sp = soup.new_tag('span')
                sp['class'] = ['sem', f's-{WORD_TO_CAT[w]}']
                sp.string = w
                parts.append(sp)
                last = m.end()
            if changed:
                if last < len(txt):
                    parts.append(NavigableString(txt[last:]))
                tn.replace_with(*parts)
    if total > 0:
        path.write_text(str(soup), encoding='utf-8')
    return total

def scan_leaks(root: Path):
    """Automated build gate: verify 0 raw template/f-string/markdown leaks in generated HTML."""
    leaks = []
    for f in sorted(root.glob('*.html')):
        soup = BeautifulSoup(f.read_text(encoding='utf-8'), 'html.parser')
        for t in soup.select('script, style, code, pre'):
            t.decompose()
        txt = soup.get_text(' ')
        for pat, desc in [
            (r'\{\{[^}]+\}\}', 'raw {{template}}'),
            (r'\bf["\'][^"\']*\{[^}]+\}', 'raw f-string'),
            (r'\*\*[^*\n]{2,40}\*\*', 'unrendered **bold**'),
            (r'==[^=\n]{2,40}==', 'unrendered ==mark=='),
            (r'~~[^~\n]{2,40}~~', 'unrendered ~~strike~~'),
            (r'\^\^[^\^\n]{2,40}\^\^', 'unrendered ^^hook^^'),
            (r'（ccifellowship\.org\s*原文）|（原文逐字）', 'inline source label'),
        ]:
            m = re.search(pat, txt)
            if m:
                leaks.append((f.name, desc, m.group(0)[:50]))
    return leaks

def main():
    root = Path(__file__).resolve().parent.parent
    grand = 0
    per_page = {}
    for f in sorted(root.glob('*.html')):
        if f.name == '404.html':
            continue
        n = mark_html_file(f)
        per_page[f.name] = n
        grand += n
    leaks = scan_leaks(root)
    print(f'dort_marks: {grand} semantic spans across {len(per_page)} pages; leaks={len(leaks)}')
    if leaks:
        for lk in leaks[:10]:
            print('  LEAK:', lk)
        raise SystemExit(1)

if __name__ == '__main__':
    main()
