# -*- coding: utf-8 -*-
import json, re, os, hashlib, html as H
from bs4 import BeautifulSoup, NavigableString
from bible import linkify_html
SRC='data/'
VERSION='v8.0.0'; DATE='2027-01-01'
CCI='https://ccifellowship.org'
NAV_GROUPS=[
 ('①','🌷','多特',[
  ('1.1','index.html','🌷','五项总览','59条正面 + 34条驳斥 · 速查背诵首页'),
  ('1.2','analysis.html','🔬','深度分析','救赎史 · 圣约骨架 · 1610抗辩对照 · 思维导图'),
  ('1.3','head1.html','👑','第一项·无条件拣选','18 条正面教义 + 9 条错谬反驳'),
  ('1.4','head2.html','✝️','第二项·特定救赎','9 条正面教义 + 7 条错谬反驳'),
  ('1.5','head34.html','🕊️','第三四项·败坏与恩典','17 条正面教义 + 9 条错谬反驳'),
  ('1.6','head5.html','🛡️','第五项·圣徒蒙保守','15 条正面教义 + 9 条错谬反驳'),
 ]),
 ('②','🔎','专题',[
  ('2.1','topics.html','🔎','多特专题研读','普世宣教 · 圣约儿女 I.17 · 牧养确据'),
  ('2.2','compare.html','⚖️','三项联合信条对比','比利时 · 海德堡 · 多特逐字并排'),
 ]),
 ('③','🏛️','背景',[
  ('3.1','history.html','🏛️','历史·地理','六幕剧 · 抗辩危机 · 传承时间线'),
  ('3.2','maps.html','🌍','地图册','交互地图 · 六幅离线示意图'),
 ]),
 ('④','📜','相信',[
  ('4.1','texts-dort.html','📜','多特原文','多特信经干净阅读版'),
  ('4.2','texts-creeds.html','📖','普世信经','使徒 · 尼西亚 · 亚他那修'),
  ('4.3','texts-belgic.html','📘','比利时信条','1561 · 37 条全文'),
  ('4.4','texts-heidelberg.html','📗','海德堡要理问答','1563 · 129 问全文'),
 ]),
 ('⑤','🧠','记忆',[
  ('5.1','memory.html','🧠','记忆训练','五模式地图 · 35 题测验 · 研读计划'),
  ('5.2','glossary.html','📚','核心术语表','25 条核心术语 · 拉丁/荷兰/英文'),
 ]),
 ('⑥','📑','资料',[
  ('6.1','sources.html','📑','参考来源','出处核验 · 版本历史'),
 ]),
]
MK_STYLES=[
 ('pastel','🌸','清雅荧光','柔和淡彩底色 + 清爽彩字'),
 ('ink','🖋️','神学彩墨','宝石色文字 + 精细下划线'),
 ('pill','💊','结构胶囊','逻辑结构圆胶囊 + 核心暖底'),
 ('editorial','📰','双色底纹','杂志双色色带 + 左侧强调条'),
 ('pen','✏️','手账划线','实线 / 波浪 / 虚线 / 双线笔触'),
 ('typo','🔠','层级缩放','核心放大加粗 + 连接词微标'),
 ('morandi','🎨','日系莫兰迪','低饱和莫兰迪柔雅色系'),
 ('flash','⚡','高对比速背','强视觉区分 · 适合快读速背'),
 ('rubric','📜','古卷朱批','改教古卷朱红 / 靛青 / 古铜批注'),
 ('glow','✨','极简微光','轻盈微光底晕 + 精致细线'),
 ('sermon','🎙️','讲台大纲','讲道提纲式重点框与引导线'),
 ('underline','📏','线条秩序','纯几何彩色线条 · 零底色干扰'),
 ('off','🧽','纯净无标','关闭语义标记 · 回归纯净阅读'),
]
MK_PALS=[
 ('reformed','改革宗经典','#be123c','#0369a1','#6d28d9','#047857'),
 ('forest','清新森系','#047857','#0f766e','#b45309','#15803d'),
 ('warm','暖阳书卷','#b45309','#c2410c','#9f1239','#0f766e'),
 ('jewel','宝石典雅','#7e22ce','#1d4ed8','#be185d','#047857'),
 ('ink','极简雅墨','#1e293b','#334155','#475569','#0f172a'),
 ('tulip','郁金香玫瑰','#e11d48','#7c3aed','#db2777','#059669'),
 ('delft','代尔夫特青蓝','#1d4ed8','#0284c7','#4f46e5','#0d9488'),
 ('rembrandt','伦勃朗暖金','#a16207','#9a3412','#7c2d12','#15803d'),
 ('rubric','古卷朱砂','#b91c1c','#1e3a8a','#92400e','#065f46'),
 ('ocean','海洋碧波','#0369a1','#0891b2','#1d4ed8','#059669'),
 ('morandi','莫兰迪柔雾','#9d4e66','#4a6b82','#7a6a58','#4f7a65'),
 ('flash','高对比速记','#dc2626','#2563eb','#9333ea','#16a34a'),
]
# 16 Refined Color Themes (12 Light + 4 Dark), default = dawn (晨曦米白)
THEMES=[
 ('dawn','light','🌅','晨曦米白','#faf6ef','#1f2433','#b45309','#1d4ed8'),
 ('parchment','light','📜','羊皮纸','#f4ecd8','#2c241b','#9a3412','#7c2d12'),
 ('ivory','light','🕊️','象牙宣纸','#f9f8f3','#1f2328','#334155','#b91c1c'),
 ('celadon','light','🏺','瓷青雅韵','#eef6f5','#182b2c','#0f766e','#0284c7'),
 ('delft','light','💙','代尔夫特蓝','#f2f6ff','#16223d','#1d4ed8','#0ea5e9'),
 ('tulip','light','🌷','郁金香粉','#fdf6fa','#251828','#e11d48','#7c3aed'),
 ('polder','light','🌿','圩田青岚','#f1faf4','#162920','#059669','#65a30d'),
 ('sakura','light','🌸','樱花云霞','#fef4f8','#2b1a24','#db2777','#a855f7'),
 ('lavender','light','💜','薰衣草雾','#f6f3ff','#1f1b33','#7c3aed','#6366f1'),
 ('amber','light','☀️','暖阳琥珀','#fff8ed','#2b2014','#d97706','#e11d48'),
 ('forest','light','🌲','翡翠松风','#eef8f1','#14281d','#047857','#ca8a04'),
 ('morandi','light','🎨','莫兰迪雅灰','#f3f2f0','#27272a','#6b5b7b','#4a6b82'),
 ('midnight','dark','🌌','深夜墨蓝','#0b1120','#e8edf7','#60a5fa','#a78bfa'),
 ('rembrandt','dark','🕯️','伦勃朗金夜','#150f09','#f3eadc','#f59e0b','#fb7185'),
 ('obsidian','dark','🌠','黑曜极光','#07151c','#e5f3f7','#22d3ee','#a855f7'),
 ('pine','dark','🌙','墨林静夜','#071610','#e5f4ec','#34d399','#facc15'),
]
BIBLE_SOURCES=[
 ('rcuv-local','和合本修订版 2010（本地离线主源 · 默认）','零延迟离线直出，覆盖单节/单章/多章'),
 ('fhl-rcuv','信望爱 FHL · 和合本修订版 2010（在线）','实时拉取 FHL rcuv，超时自动回退本地'),
 ('fhl-unv','信望爱 FHL · 传统和合本 CUV（在线）','对照 1919 传统和合本，自动回退本地'),
 ('fhl-tcv','信望爱 FHL · 现代中文译本 TCV（在线）','白话意译对照，自动回退本地'),
 ('bolls-cuvs','Bolls.life · 和合本简体 CUVS（在线）','全球 CDN 备用源，自动回退本地'),
 ('fhl-lcc','信望爱 FHL · 吕振中译本（在线）','贴近原文直译对照，自动回退本地'),
]
PAGES=[(f,ic,t) for _,_,_,items in NAV_GROUPS for _,f,ic,t,_ in items]
def load(k): return json.load(open(SRC+f'src_{k}.json'))
def clean_html(h):
    """keep source text verbatim; only make links absolute and strip attributes"""
    s=BeautifulSoup(h,'lxml')
    for a in s.find_all('a'):
        href=a.get('href','')
        if href.startswith('/'): a['href']=CCI+href
        a['target']='_blank'; a['rel']='noopener'
    for t in s.find_all(True):
        if t.name=='a': continue
        for at in list(t.attrs):
            if at!='class' or t.name!='div': del t[at]
    b=s.body
    return b.decode_contents() if b else ''
def text_of(h):
    s=BeautifulSoup(h,'lxml')
    for t in s.find_all('sup'): t.decompose()
    return s.get_text()
MISSING=[]
def highlight(h, phrases, ctx=''):
    """display-only marks over verbatim text: wraps exact phrases (may span tags, sup ignored) in <mark>. text itself unchanged."""
    if not phrases: return h
    s=BeautifulSoup(f'<div id="__r">{h}</div>','lxml'); root=s.find(id='__r')
    for i,ph in enumerate(phrases):
        kind='o-core' if i==0 else 'o-key'
        nodes=[n for n in root.find_all(string=True) if not n.find_parent('sup') and not n.find_parent('mark')]
        full=''.join(str(n) for n in nodes)
        idx=full.find(ph)
        if idx<0: MISSING.append((ctx,ph)); continue
        end=idx+len(ph); pos=0
        for n in nodes:
            t=str(n); a,b=pos,pos+len(t); pos=b
            if b<=idx or a>=end: continue
            s0=max(idx,a)-a; e0=min(end,b)-a
            m=s.new_tag('mark'); m['class']=kind; m.string=t[s0:e0]
            parts=[]
            if s0>0: parts.append(NavigableString(t[:s0]))
            parts.append(m)
            if e0<len(t): parts.append(NavigableString(t[e0:]))
            n.replace_with(*parts)
    return root.decode_contents()
BOOKS='创|出|利|民|申|书|士|得|撒上|撒下|王上|王下|代上|代下|拉|尼|斯|伯|诗|箴|传|歌|赛|耶|哀|结|但|何|珥|摩|俄|拿|弥|鸿|哈|番|该|亚|玛|太|可|路|约壹|约贰|约叁|约|徒|罗|林前|林后|加|弗|腓|西|帖前|帖后|提前|提后|多|门|来|雅|彼前|彼后|犹|启'
REF=re.compile(r'(?<![\u4e00-\u9fff])((?:'+BOOKS+r')\d+(?::\d+(?:[-,，]\d+)*)?(?:[;；]\s?(?:(?:'+BOOKS+r')?\d+(?::\d+(?:[-,]\d+)*)?))*)')
REF2=re.compile(r'((?:'+BOOKS+r')\d+:\d+(?:[-,]\d+(?::\d+)?)*)')
def mk(s):
    """inline marking system -> spans"""
    if s is None: return ''
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong class="m-core">\1</strong>',s)
    s=re.sub(r'==(.+?)==',r'<mark class="m-key">\1</mark>',s)
    s=re.sub(r'~~(.+?)~~',r'<span class="m-hard">\1</span>',s)
    s=re.sub(r'!!(.+?)!!',r'<span class="m-err">\1</span>',s)
    s=re.sub(r'\^\^(.+?)\^\^',r'<span class="m-hook">\1</span>',s)
    s=re.sub(r'%%(.+?)%%',r'<span class="m-dim">\1</span>',s)
    # scripture refs (only outside tags)
    parts=re.split(r'(<[^>]+>)',s)
    for i,p in enumerate(parts):
        if p.startswith('<'): continue
        parts[i]=REF2.sub(r'<span class="m-bib">\1</span>',p)
    return ''.join(parts)
KINDS={'core':('🎯','核心'),'key':('⭐','重点'),'hard':('🧗','难点'),'bib':('📖','经文'),'err':('⚠️','易错'),'hook':('🪝','记忆钩'),'app':('🌱','应用'),'cov':('🤝','圣约'),'note':('ℹ️','说明'),'why':('❓','为何写')}
def call(kind,title,text,cls=''):
    ic,lab=KINDS.get(kind,('•',''))
    return f'<div class="call k-{kind} rv {cls}"><div class="ct"><span class="cb">{ic} {lab}</span><b>{title}</b></div><div class="cx">{mk(text)}</div></div>'
def sec(id,ico,title,inner,cls='block',sub=''):
    sb=f'<p class="sec-sub">{sub}</p>' if sub else ''
    return f'<section class="{cls}" id="s-{id}"><h2 class="sec" id="{id}"><span class="ico">{ico}</span><span>{title}</span></h2>{sb}{inner}</section>'
def table(headers,rows,cls=''):
    th=''.join(f'<th>{h}</th>' for h in headers)
    tr=''.join('<tr>'+''.join(f'<td>{mk(c) if isinstance(c,str) else c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div class="table-wrap rv {cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
def bars(items,unit='',maxv=None,cls=''):
    """items: (label,value,color[,note]) -> animated css bar chart"""
    mx=maxv or max(i[1] for i in items)
    out=''.join(f'<div class="bar"><span class="bl">{i[0]}</span><span class="bt"><i style="--w:{i[1]/mx:.4f};--c:{i[2]}"></i></span><b class="bv">{i[1]}{unit}</b>{f"<small class=bn>{i[3]}</small>" if len(i)>3 else ""}</div>' for i in items)
    return f'<div class="bars rv {cls}">{out}</div>'
# ---------- mermaid prerender (build-time SVG, served as isolated WebP when available) ----------
MMC='mm_cache.json'; MMP='mm_pending.json'
MMMETA='mm_meta.json'; MMDIR='../img/mm/'
_cache=json.load(open(MMC)) if os.path.exists(MMC) else {}
_mmmeta=json.load(open(MMMETA)) if os.path.exists(MMMETA) else {}
def mm(code,cap=''):
    h=hashlib.sha1(code.encode()).hexdigest()[:12]
    c=_cache.get(h)
    capt=f'<figcaption>{cap}</figcaption>' if cap else ''
    if not c:
        p=json.load(open(MMP)) if os.path.exists(MMP) else {}
        p[h]=code; json.dump(p,open(MMP,'w'),ensure_ascii=False)
        return f'<figure class="mm glass rv"><div class="mm-d">⏳ diagram {h}</div>{capt}</figure>'
    meta=_mmmeta.get(h)
    if meta and os.path.exists(MMDIR+h+'-d.webp') and os.path.exists(MMDIR+h+'-l.webp'):
        w,ht=meta.get('w',800),meta.get('h',200)
        wide = ' data-wide="1"' if (ht > 0 and w / ht >= 2.1) else ''
        cue = '<div class="mm-cue tiny muted">↔ 左右滑动 · 点击放大</div>' if wide else '<div class="mm-cue tiny muted">🔍 点击放大</div>'
        return (f'<figure class="mm glass rv"{wide} data-zoom="1"><div class="mm-in">'
                f'<img class="mm-d" src="img/mm/{h}-d.webp" width="{w}" height="{ht}" alt="{H.escape(cap)}" decoding="async" loading="lazy">'
                f'<img class="mm-l" src="img/mm/{h}-l.webp" width="{w}" height="{ht}" alt="{H.escape(cap)}" decoding="async" loading="lazy">'
                f'</div>{cue}{capt}</figure>')
    return f'<figure class="mm glass rv"><div class="mm-in"><div class="mm-d">{c["d"]}</div><div class="mm-l">{c["l"]}</div></div>{capt}</figure>'
LEGEND_INLINE=[('m-core','核心','<strong class="m-core">加粗＋主题色</strong>','一句话主干，必须记住'),
 ('m-key','重点','<mark class="m-key">荧光底色</mark>','关键词、关键定义'),
 ('m-hard','难点','<span class="m-hard">红色波浪线</span>','需要反复思考的难处'),
 ('m-err','易错','<span class="m-err">橙色虚线</span>','最常见的误解'),
 ('m-bib','经文','<span class="m-bib">罗8:30</span>','紫色实线＋衬线体（自动识别）'),
 ('m-hook','记忆钩','<span class="m-hook">先爱后信</span>','口诀、联想，背诵用'),
 ('m-dim','淡化','<span class="m-dim">次要信息</span>','可略读'),
 ('o-core','原文核心句','<mark class="o-core">原文中的核心句</mark>','只改显示，不改原文'),
 ('o-key','原文重点句','<mark class="o-key">原文中的重点句</mark>','只改显示，不改原文')]
def legend_html(full=True):
    il=''.join(f'<li><span class="lg-s">{s}</span><span class="lg-n">{n}</span><span class="lg-d">{d}</span></li>' for _,n,s,d in LEGEND_INLINE)
    bl=''.join(f'<span class="lgb k-{k}">{ic} {lab}</span>' for k,(ic,lab) in KINDS.items() if k!='why')
    return f'<div class="legend-box"><ul class="lg">{il}</ul><div class="lgb-row"><span class="muted">提示框：</span>{bl}</div></div>'
CN_NUM='零一二三四五六七八九十'
def cn_num(n):
    if 1<=n<=10: return CN_NUM[n]
    if n<20: return '十'+(CN_NUM[n-10] if n>10 else '')
    if n<=99:
        a,b=divmod(n,10)
        return CN_NUM[a]+'十'+(CN_NUM[b] if b else '')
    return str(n)

def _slug(text, used):
    base=re.sub(r'\s+','-', re.sub(r'[^\w\u4e00-\u9fff]+','-', text, flags=re.U)).strip('-')[:48] or 'sec'
    if base[0].isdigit(): base='s-'+base
    cand=base; i=2
    while cand in used:
        cand=f'{base}-{i}'; i+=1
    used.add(cand); return cand

def build_toc(body):
    """Assign missing heading ids, stamp 一/二/三 on h2, return (body, nested toc html)."""
    soup=BeautifulSoup('<div id="__b">'+body+'</div>','lxml')
    root=soup.find(id='__b') or soup.body
    used={h.get('id') for h in root.find_all(id=True) if h.get('id')}
    items=[]
    h2i=h3i=h4i=0
    for h in root.find_all(['h2','h3','h4']):
        if h.find_parent(class_=['toc','pop','topbar','nav']): continue
        lv=int(h.name[1])
        raw=h.get('data-toc') or h.get_text(' ',strip=True)
        raw=re.sub(r'\s+',' ',raw).strip()
        tid=h.get('id')
        if not tid:
            tid=_slug(h.get('data-toc') or raw, used)
            h['id']=tid
        else:
            used.add(tid)
        if lv==2:
            h2i+=1; h3i=0
            if not h.select_one('.sec-n'):
                badge=soup.new_tag('span'); badge['class']='sec-n'; badge['aria-hidden']='true'; badge.string=cn_num(h2i)+'、'
                h.insert(0, badge)
        elif lv==3:
            h3i+=1; h4i=0
            if not h.select_one('.sec-n'):
                badge=soup.new_tag('span'); badge['class']='sec-n sub'; badge['aria-hidden']='true'; badge.string=f'{h2i}.{h3i}'
                h.insert(0, badge)
        elif lv==4:
            h4i+=1
            if not h.select_one('.sec-n'):
                badge=soup.new_tag('span'); badge['class']='sec-n sub'; badge['aria-hidden']='true'; badge.string=f'{h2i}.{h3i}.{h4i}'
                h.insert(0, badge)
        label=h.get('data-toc') or re.sub(r'^\s*[零一二三四五六七八九十百]+、\s*','', raw)
        # strip a leading numeral we just added from text extraction
        label=re.sub(r'^\s*[零一二三四五六七八九十]+、\s*','', label).strip() or raw
        items.append((lv, tid, H.escape(label)))
    def nest(items):
        roots=[]; cur2=cur3=None
        for lv,tid,txt in items:
            node={'lv':lv,'id':tid,'txt':txt,'ch':[]}
            if lv==2:
                roots.append(node); cur2=node; cur3=None
            elif lv==3:
                (cur2['ch'] if cur2 else roots).append(node); cur3=node
            else:
                (cur3 or cur2 or {'ch':roots})['ch'].append(node) if (cur3 or cur2) else roots.append(node)
                if cur3: pass
                elif cur2: pass
        return roots
    tree=nest(items)
    def render(nodes, depth=1, prefix=''):
        out=[]
        for i,n in enumerate(nodes,1):
            if depth==1:
                lab=f'<span class="toc-n">{cn_num(i)}、</span>{n["txt"]}'; pfx=str(i)
            else:
                pfx=f'{prefix}.{i}'; lab=f'<span class="toc-n">{pfx}</span>{n["txt"]}'
            kids=render(n['ch'], depth+1, pfx) if n['ch'] else ''
            tog=(f'<button class="toc-tw" type="button" aria-expanded="true" title="展开或折叠"></button>' if n['ch'] else '')
            out.append(f'<li class="tl{depth}{" open" if n["ch"] else ""}" data-ord="{pfx}">{tog}<a href="#{n["id"]}">{lab}</a>{kids}</li>')
        return (''.join(out) if depth==1 else f'<ol class="toc-sub">{"".join(out)}</ol>')
    toc=render(tree,1)
    return root.decode_contents(), toc
def sources_footer(notes=None, open_default=False):
    bits=[
        f'<p>本页为 <b>CanonsOfDort-{DATE}-{VERSION}-GROKstudy</b>。信经/信条原文一律逐字引自 <a href="{CCI}" target="_blank" rel="noopener">ccifellowship.org</a>《敬拜手册》，未作改写；讲解、图表与历史叙述为 GROKstudy 原创研读笔记，立场为欧陆改革宗正统（三项联合信条）。</p>',
        '<p>点击经文引用弹出的正文取自<strong>中文和合本修订版（2010）</strong>。数据来自信望爱圣经工具 <a href="https://bible.fhl.net/json/" target="_blank" rel="noopener">bible.fhl.net</a> 的 <code>rcuv</code> 版本（官方名称「和合本2010」），并与 1919 和合本对照核验（例如约 3:16 作「上帝爱世人…独一的儿子」，而非「神爱世人…独生子」）。本站仅预载实际引用的经节，供离线对照；版权属香港圣经公会。</p>',
    ]
    for n in (notes or []):
        if n: bits.append(f'<div class="src-item">{n}</div>')
    op=' open' if open_default else ''
    return f'<details class="src-foot" id="src-foot"{op}><summary>说明与来源</summary><div class="src-foot-body">{"".join(bits)}</div></details>'

def page(fname,title,body,extra_js='',map_=False,desc='多特信经深度研读 · GROKstudy',notes=None,src_open=False):
    body,toc=build_toc(body)
    body=linkify_html(body)
    body=body+sources_footer(notes, src_open)
    has_refs='data-ref=' in body
    REFPOP='''<div id="refPop" class="ref-pop" hidden role="dialog" aria-modal="false" aria-label="经文">
  <div class="ref-pop-h"><b id="refPopLab"></b><small id="refPopSrc">和合本修订版 2010</small><button type="button" class="ib sm" id="refPopX" aria-label="关闭">✕</button></div>
  <div class="ref-pop-b" id="refPopBody"></div>
</div>''' if has_refs else ''
    BIBLE_JS='<script src="assets/bible.js" defer></script>' if has_refs else ''
    nav_parts=[]
    crumb_html=''
    for gn,gi,gt,items in NAV_GROUPS:
        g_on=any(f==fname for _,f,_,_,_ in items)
        links=[]
        for pn,f,ic,t,sub in items:
            on=' class="on"' if f==fname else ''
            links.append(f'<a{on} href="{f}"><span class="pn">{pn}</span><span>{ic} {t}</span><small>{sub}</small></a>')
            if f==fname:
                crumb_html=f'<nav class="crumb" aria-label="当前位置"><a href="index.html">🌷 多特信经</a><i>›</i><span>{gn} {gi} {gt}</span><i>›</i><span class="cur">{pn} {ic} {t}</span></nav>'
        nav_parts.append(f'<div class="ng{" on" if g_on else ""}"><button type="button" class="ngb" aria-expanded="false" aria-haspopup="true"><span class="gn">{gn}</span><span class="gi">{gi}</span><span>{gt}</span><i>▾</i></button><div class="ndd" role="menu"><b class="ndh">{gn} {gi} {gt}</b>{"".join(links)}</div></div>')
    nav=''.join(nav_parts)
    toc_pages_parts=[]
    for gn,gi,gt,items in NAV_GROUPS:
        pl=''.join(f'<a{" class=on" if f==fname else ""} href="{f}"><span class="pn">{pn}</span><span>{ic} {t}</span></a>' for pn,f,ic,t,_ in items)
        toc_pages_parts.append(f'<div class="tpg"><b class="tpgh">{gn} {gi} {gt}</b>{pl}</div>')
    toc_pages=''.join(toc_pages_parts)
    theme_btns=''.join(
        f'<button type="button" class="th-btn" data-th="{tid}" data-mode="{md}" style="background:{bg};color:{fg};border-color:{a1}55" title="{nm}">'
        f'<span class="th-dot" style="background:linear-gradient(135deg,{a1},{a2})"></span>'
        f'<span class="th-nm">{ic} {nm}</span></button>'
        for tid,md,ic,nm,bg,fg,a1,a2 in THEMES
    )
    mk_style_btns=''.join(f'<button type="button" class="mk-opt" data-mk="{k}"><span class="mko-i">{ic}</span><span><b>{nm}</b><small>{ds}</small></span></button>' for k,ic,nm,ds in MK_STYLES)
    mk_pal_btns=''.join(f'<button type="button" class="mkp-btn" data-mkp="{k}" title="{nm}"><span class="mkp-sw"><i style="background:{c1}"></i><i style="background:{c2}"></i><i style="background:{c3}"></i><i style="background:{c4}"></i></span><span>{nm}</span></button>' for k,nm,c1,c2,c3,c4 in MK_PALS)
    bsrc_btns=''.join(f'<button type="button" class="bsrc-btn" data-bsrc="{bid}"><b>{nm}</b><small>{ds}</small></button>' for bid,nm,ds in BIBLE_SOURCES)
    return f'''<!doctype html><html lang="zh-Hans" data-theme="light" data-pal="dawn" data-mkstyle="pastel" data-mkpal="reformed"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} · 多特信经 GROKstudy</title><meta name="description" content="{desc}"><meta name="color-scheme" content="light dark">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🌷</text></svg>">
<script>(function(){{var d=document.documentElement,s=localStorage;d.classList.add('js');try{{var darks={{midnight:1,rembrandt:1,obsidian:1,pine:1}};var pal=s.getItem('gs-pal')||'dawn';d.dataset.pal=pal;d.dataset.theme=s.getItem('gs-theme')||(darks[pal]?'dark':'light');d.dataset.mkstyle=s.getItem('gs-mkstyle')||'pastel';d.dataset.mkpal=s.getItem('gs-mkpal')||'reformed';var f=s.getItem('gs-fs');if(f)d.style.setProperty('--fs',f+'px');var lh=s.getItem('gs-lh');if(lh)d.style.setProperty('--lh',lh);var ls=s.getItem('gs-ls');if(ls)d.style.setProperty('--ls',ls);if(s.getItem('gs-prog')==='0')d.classList.add('no-prog');if(s.getItem('gs-ruler')==='1')d.classList.add('ruler-on');if(innerWidth>=1100&&s.getItem('gs-toc')!=='0')d.classList.add('toc-open');var tw=s.getItem('gs-tocw');if(tw)d.style.setProperty('--tocw',tw+'px');if(s.getItem('gs-motion')==='0')d.classList.add('no-motion')}}catch(e){{}}}})()</script>
<link rel="stylesheet" href="assets/style.css">
{('<link rel="stylesheet" href="vendor/leaflet.css">\n<link rel="stylesheet" href="assets/maps.css">') if map_ else ''}
<script src="assets/app.js" defer></script>
{BIBLE_JS}
{('<script src="assets/maps.js" defer></script>') if map_ else ''}
</head><body>
<div class="sky" aria-hidden="true"><i></i><i></i></div>
<header class="topbar">
 <button class="ib" id="tocBtn" title="目录 显示/隐藏" aria-label="目录">☰</button>
 <a class="brand" href="index.html" title="多特信经 · 五项总览" aria-label="多特信经首页"><span class="logo">🌷</span></a>
 <nav class="nav" aria-label="全站分组导航">{nav}</nav>
 <button class="ib" id="srchBtn" title="全站搜索 ( / )" aria-label="全站搜索">🔍</button>
 <button class="ib cfg-btn" id="cfgBtn" title="主题 · 标记 · 经文源 · 阅读辅助" aria-label="外观与阅读设置" aria-expanded="false">🎨</button>
</header>
<div class="progress"><i></i></div>
<div class="focus-ruler" id="focusRuler" hidden aria-hidden="true"></div>
<div class="pop cfg-pop" id="cfgPop" hidden role="dialog" aria-label="外观与阅读设置">
  <div class="cfg-tabs" role="tablist" aria-label="设置分类">
    <button type="button" class="cfg-tab on" data-ctab="themes" role="tab" aria-selected="true">🎨 主题 16</button>
    <button type="button" class="cfg-tab" data-ctab="marks" role="tab" aria-selected="false">🖍️ 标记 12×12</button>
    <button type="button" class="cfg-tab" data-ctab="bible" role="tab" aria-selected="false">📖 经文 6源</button>
    <button type="button" class="cfg-tab" data-ctab="aids" role="tab" aria-selected="false">🛠️ 辅助</button>
  </div>
  <div class="cfg-pane on" data-cpane="themes">
    <div class="cfg-sec-h"><b>16 套精选主题（默认晨曦米白）</b><small class="muted">12 浅色 · 4 深色</small></div>
    <div class="th-grid">{theme_btns}</div>
  </div>
  <div class="cfg-pane" data-cpane="marks">
    <div class="cfg-sec-h"><b>12 套语义标记体系 + 纯净无标</b><small class="muted">快捷键 M</small></div>
    <div class="mk-opts">{mk_style_btns}</div>
    <div class="cfg-sec-h" style="margin-top:10px"><b>12 套独立标记配色</b><small class="muted">与 12 体系自由组合</small></div>
    <div class="mkp-grid">{mk_pal_btns}</div>
    <div class="mk-leg tiny muted"><span><i class="sem s-core">核心</i></span><span><i class="sem s-cov">圣约</i></span><span><i class="sem s-logic">逻辑</i></span><span><i class="sem s-struct">结构</i></span><span><i class="sem s-warn">警诫</i></span><span><i class="sem s-pastor">牧养</i></span></div>
  </div>
  <div class="cfg-pane" data-cpane="bible">
    <div class="cfg-sec-h"><b>6 个可切换圣经来源</b><small class="muted">超时自动回退本地 RCUV 2010</small></div>
    <div class="bsrc-list">{bsrc_btns}</div>
  </div>
  <div class="cfg-pane" data-cpane="aids">
    <div class="cfg-sec-h"><b>字号与排版</b></div>
    <div class="seg"><button type="button" id="fsDn">A−</button><button type="button" id="fsRe">标准</button><button type="button" id="fsUp">A+</button></div>
    <div class="cfg-sec-h" style="margin-top:8px"><b>行距</b></div>
    <div class="seg"><button type="button" data-lh="1.68">紧凑</button><button type="button" data-lh="1.9">舒适</button><button type="button" data-lh="2.18">宽松</button></div>
    <div class="cfg-sec-h" style="margin-top:8px"><b>字距</b></div>
    <div class="seg"><button type="button" data-ls="0.015em">标准</button><button type="button" data-ls="0.045em">舒展</button></div>
    <div class="cfg-sec-h" style="margin-top:8px"><b>阅读与背诵辅助</b></div>
    <div class="aids-grid">
      <button type="button" class="tb" id="rulerBtn">📏 专注阅读标尺</button>
      <button type="button" class="tb" id="progBtn">📊 顶部进度条</button>
      <button type="button" class="tb" id="reciteAllBtn">🙈 全页背诵遮盖</button>
      <button type="button" class="tb" id="smoothBtn">🌊 丝滑滚动</button>
      <button type="button" class="tb" id="motionBtn">🎞️ 浮动云动画</button>
      <button type="button" class="tb" id="memResetBtn">🔄 重置已背 (<span id="memCnt">0</span>)</button>
    </div>
  </div>
</div>
<aside class="toc" id="toc" data-lenis-prevent><div class="toc-h"><b>📑 本页目录</b><button class="ib sm" id="tocClose" title="隐藏目录">✕</button></div>
<div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span><button type="button" data-lv="1" aria-pressed="false" title="只看一级">1级</button><button type="button" data-lv="2" aria-pressed="false" title="展开到二级">2级</button><button type="button" data-lv="3" aria-pressed="false" title="展开到三级">3级</button><button type="button" data-lv="9" aria-pressed="false" title="全部展开">全部</button></div>
<input id="tocFilter" placeholder="🔍 筛选目录…" aria-label="筛选目录"><ol id="tocList">{toc}</ol><div class="toc-resizer" id="tocResize" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0"></div>
<div class="tocpages"><div class="toc-h"><b>🧭 全站导航</b></div>{toc_pages}</div></aside>
<div class="scrim"></div>
<main id="main">{crumb_html}{body}</main>
<footer><div>🌷 <b>多特信经 GROKstudy</b> · <span class="ver-pill">{VERSION} · {DATE}</span> · <a href="#src-foot">说明与来源</a></div></footer>
<button class="ib totop" title="回到顶部" aria-label="回到顶部">⬆</button>
<div class="dock" id="dock">
  <button type="button" class="dock-fab" id="dockFab" aria-label="快捷导航" aria-expanded="false" title="快捷导航"><i></i><i></i></button>
  <div class="dock-pop dock-mini" id="dockPop" hidden role="toolbar" aria-label="页面快捷导航">
    <button type="button" data-nav="back" title="后退" aria-label="后退">◀</button>
    <button type="button" data-nav="fwd" title="前进" aria-label="前进">▶</button>
    <button type="button" data-nav="top" title="到顶部" aria-label="到顶部">⬆</button>
    <button type="button" data-nav="bottom" title="到底部" aria-label="到底部">⬇</button>
    <button type="button" data-nav="home" title="首页" aria-label="首页">⌂</button>
    <button type="button" data-nav="toc" title="目录 显示/隐藏" aria-label="目录">☰</button>
  </div>
</div>
{REFPOP}
<div class="srch-modal" id="srchModal" hidden role="dialog" aria-modal="true" aria-label="全站搜索">
  <div class="srch-box glass">
    <div class="srch-h"><input id="srchIn" type="search" placeholder="🔍 搜索条文、术语、历史、对比、信经…" autocomplete="off" aria-label="搜索关键词"><button type="button" class="ib sm" id="srchClose" aria-label="关闭搜索">✕</button></div>
    <div class="srch-meta tiny muted" id="srchMeta">输入关键词即可全站检索（按 Esc 关闭）</div>
    <div class="srch-res" id="srchRes"></div>
  </div>
</div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="放大查看图表">
  <div class="lb-bar"><span id="lbTitle" class="tiny"></span><div class="lb-btns"><button type="button" class="tb" id="lbOut" aria-label="缩小">−</button><button type="button" class="tb" id="lbReset" aria-label="重置">1:1</button><button type="button" class="tb" id="lbIn" aria-label="放大">＋</button><button type="button" class="tb" id="lbClose" aria-label="关闭">✕</button></div></div>
  <div class="lb-stage" id="lbStage"><img id="lbImg" alt=""></div>
</div>
{extra_js}
</body></html>'''
