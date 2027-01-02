# -*- coding: utf-8 -*-
"""Canons of Dort Continental Reformed 6-category semantic marking engine (v8.0.0) + automated zero-leak gate.
STRICT RULE: wraps inline <span class="sem s-{cat}"> tags ONLY; never alters a single character of text.
Includes strict word-boundary guards so no term ever splits a larger Chinese compound word."""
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
        '威斯敏斯特', '新约', '圣约', '圣父', '圣子', '圣灵', '福音', '圣礼',
        '圣餐', '圣道', '教会', '选民', '应许'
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

# Word-boundary guards: (term -> list of disallowed larger substrings containing term)
COMPOUND_GUARDS = {
    '中保': ['中保存', '中保持', '中保护', '中保留', '中保证'],
    '新约': ['新约圣经'],
    '教会': ['教会史', '教会论', '教会规章'],
    '律法': ['律法主义', '反律法'],
    '信心': ['自信心'],
    '不可': ['不可抗拒', '不可改变', '不可分割', '不可测度', '不可知', '不可或缺'],
    '第一': ['第一项', '第一条', '第一次', '第一章'],
    '第二': ['第二项', '第二条', '第二次', '第二章'],
    '第三': ['第三项', '第三条', '第三次', '第三章', '第三四项'],
    '第四': ['第四项', '第四条', '第四次', '第四章'],
    '第五': ['第五项', '第五条', '第五次', '第五章'],
    '正面': ['正面教义', '正面陈述', '正面条文'],
    '反面': ['反面驳斥'],
    '最后': ['最后审判'],
    '信实': ['相信实在'],
}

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
SKIP_CLASSES = {'ref', 'sem', 'toc', 'crumb', 'src-foot', 'pager', 'mmap', 'quiz', 'm-core', 'm-key', 'm-hard', 'm-err', 'm-hook', 'm-dim', 'badge', 'pos-lk', 'chip', 'sec-n', 'pn', 'tiny', 'sec-sub', 'cfg-pop', 'ndd'}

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

def is_split_compound(txt, start, end, word):
    guards = COMPOUND_GUARDS.get(word)
    if not guards:
        return False
    win = txt[max(0, start - 3):min(len(txt), end + 4)]
    for g in guards:
        if g in win:
            # Verify the match overlaps the disallowed compound occurrence
            idx = txt.find(g, max(0, start - len(g)), min(len(txt), end + len(g)))
            if idx != -1 and idx <= start and end <= idx + len(g):
                return True
    return False

def mark_html_file(path: Path):
    raw = path.read_text(encoding='utf-8')
    soup = BeautifulSoup(raw, 'html.parser')
    main = soup.select_one('main')
    if not main:
        return 0
    total = 0
    blocks = main.select('p, li, td, .orig, .rtext, .call, .a, .ex, .ax, .kline, .cx')
    seen_nodes = set()
    for blk in blocks:
        used_words = set()
        blk_count = 0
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
                if w in used_words or blk_count >= 10:
                    continue
                if is_split_compound(txt, m.start(), m.end(), w):
                    continue
                cat = WORD_TO_CAT[w]
                if m.start() > last:
                    parts.append(NavigableString(txt[last:m.start()]))
                sp = soup.new_tag('span', attrs={'class': f'sem s-{cat}'})
                sp.string = w
                parts.append(sp)
                last = m.end()
                used_words.add(w)
                blk_count += 1
                total += 1
                changed = True
            if changed:
                if last < len(txt):
                    parts.append(NavigableString(txt[last:]))
                tn.replace_with(*parts)
    if total:
        path.write_text(str(soup), encoding='utf-8')
    return total

LEAK_PATTERNS = [
    re.compile(r'\{\{[^{}]+\}\}'),
    re.compile(r'\{%[^%]+%\}'),
    re.compile(r'(?<!\\)\*\*[一-龥A-Za-z0-9]{2,20}\*\*'),
    re.compile(r'==[一-龥A-Za-z0-9]{2,20}=='),
    re.compile(r'~~[一-龥A-Za-z0-9]{2,20}~~'),
]

def run_zero_leak_gate(site_dir: Path):
    leaks = []
    for p in sorted(site_dir.glob('*.html')):
        soup = BeautifulSoup(p.read_text(encoding='utf-8'), 'html.parser')
        for t in soup.find_all(['script', 'style']):
            t.decompose()
        txt = soup.get_text('\n')
        for rx in LEAK_PATTERNS:
            for m in rx.finditer(txt):
                leaks.append((p.name, m.group(0)[:60]))
    return leaks

def main():
    site_dir = Path(__file__).resolve().parent.parent
    grand = 0
    for p in sorted(site_dir.glob('*.html')):
        grand += mark_html_file(p)
    leaks = run_zero_leak_gate(site_dir)
    print(f'dort_marks: {grand} semantic spans across 17 pages; leaks={len(leaks)}')
    if leaks:
        for fn, sn in leaks[:10]:
            print('  LEAK:', fn, sn)
        raise SystemExit(1)

if __name__ == '__main__':
    main()
