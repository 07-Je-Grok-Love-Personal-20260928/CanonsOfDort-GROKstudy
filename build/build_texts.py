# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS, ART
import re
def toolbar(target,hl=False):
    hb=f'<button class="btn on" data-toggle="hl-on" data-target="{target}">🖍️ 重点标亮</button>' if hl else ''
    return f'''<div class="sticky-tools">{hb}<button class="btn on" data-toggle="hide-sup" data-target="{target}">🔢 脚注号</button>
<button class="btn" data-toggle="kw-on" data-target="{target}">🎨 关键词着色</button>
<button class="btn" data-toggle="cloze" data-target="{target}">🧩 填空背诵</button>
<button class="btn reciteBtn" data-target="{target}">🙈 遮盖背诵（点击段落显示）</button>
<button class="btn tts" data-target="{target}">🔊 朗读全文</button></div>'''
def legend():
    return '<p class="legend muted tiny">🖍️ 标亮＝<mark class="o-core">核心句</mark> <mark class="o-key">重点句</mark>（仅多特原文页）。🎨 关键词着色：<span class="em-red">■ 拣选/定旨</span> <span class="em-gold">■ 基督/救赎</span> <span class="em-vio">■ 恩典/圣灵/重生</span> <span class="em-green">■ 信心/悔改/保守</span> <span class="em-sky">■ 圣约/律法/福音</span>（着色、填空、遮盖只改变显示，不改变原文文字）</p>'
note=call('note','原文说明',f'以下文字逐字引自 <a href="{CCI}/books/book-of-praise" target="_blank" rel="noopener">ccifellowship.org《敬拜手册》</a>，未作任何改动（含原站的标点与个别排版符号）；上标数字为原站经文脚注编号。')
# ---------- Dort ----------
dort=load('dort'); byp={x['path'].split('canons-of-dort')[1]:x for x in dort}
b=f'<div class="hero rv"><div class="hero-glow"></div><h1>📜 多特信经 · 干净阅读版</h1><p class="sub">第一项、第二项、第三四项、第五项教义 —— 全部正面条文与错谬反驳，便于通读与背诵。</p></div>'
b+=sec('intro','📝','原站导言',f'<div class="glass clean rv">{clean_html(dort[0]["html"])}</div>')
inner=''
for hk in ['h1','h2','h34','h5']:
    h=HEADS[hk]; s=byp['/'+h['sec']]
    items=sorted([x for p,x in byp.items() if p.startswith('/'+h['sec']+'/')],key=lambda x:int(x['path'].rsplit('/',1)[1]))
    inner+=f'<h2 class="sec" id="d-{hk}" style="color:{h["color"]}"><span class="ico">{h["icon"]}</span>{H.escape(s["title"])}</h2>'
    started=False
    for x in items:
        n=x['path'].rsplit('/',1)[1]
        if x['title']=='错谬反驳':
            inner+=f'<h3 class="art-group" id="d-{hk}-rejg" data-toc="错谬反驳">错谬反驳</h3>'
            tag='h4'
        else:
            if not started:
                inner+=f'<h3 class="art-group" id="d-{hk}-arts" data-toc="正面条文">正面条文</h3>'; started=True
            tag='h4'
        hl=ART[hk].get(int(n),{}).get('hl',[]) if x['title']!='错谬反驳' else []
        inner+=f'<div class="item" id="d-{hk}-{n}"><{tag} id="d-{hk}-{n}h" data-toc="{H.escape(x["title"])}">{H.escape(x["title"])}</{tag}><div class="rtext">{highlight(clean_html(x["html"]),hl,"t"+hk+n)}</div></div>'
b+=toolbar('dortText',True)+f'<div class="glass clean kwable hl-on hide-sup" id="dortText">{inner}</div>'
open('../texts-dort.html','w').write(page('texts-dort.html','多特信经 原文干净版',b,notes=[note,legend()]))
# ---------- Creeds ----------
cr=load('creeds')
b=f'<div class="hero rv"><div class="hero-glow"></div><h1>📖 三大普世信经</h1><p class="sub">使徒信经 · 尼西亚信经 · 亚他那修信经 —— 比利时信条第9条“甘愿接受”的信经。</p></div>'
b+=f'<div class="glass rv clean">{clean_html(cr[0]["html"])}</div>'
b+=toolbar('creedText')
inner=''
ids={'使徒信经':'apostles','尼西亚信经':'nicene','亚他那修信经':'athanasian'}
for x in cr[1:]:
    s=BeautifulSoup(clean_html(x['html']),'lxml')
    box=s.find('div',class_='alert'); 
    creed=box.decode_contents() if box else ''
    if box: box.decompose()
    intro=s.body.decode_contents() if s.body else ''
    inner+=f'<h2 class="sec" id="{ids[x["title"]]}"><span class="ico">✝️</span>{x["title"]}</h2><details class="muted"><summary>原站导言</summary><div class="clean">{intro}</div></details><div class="creedbox rtext">{creed}</div>'
b+=f'<div class="glass kwable hide-sup" id="creedText">{inner}</div>'
open('../texts-creeds.html','w').write(page('texts-creeds.html','三大普世信经',b,notes=[note,legend()]))
# ---------- Belgic ----------
bc=load('belgic')
b=f'<div class="hero rv"><div class="hero-glow"></div><h1>📘 比利时信条 · 干净阅读版</h1><p class="sub">德布利（Guido de Brès）1561 · 共37条 —— 三项联合信条之一。</p></div>'
b+=sec('bintro','📝','原站导言',f'<div class="glass clean rv">{clean_html(bc[0]["html"])}</div>')
def _short_toc(t):
    t = t.strip()
    return (t[:13]+'…') if len(t)>14 else t
inner=''.join(f'<div class="item" id="bc{i}"><h3 id="bc{i}h" data-toc="{H.escape(_short_toc(x["title"]))}">{H.escape(x["title"])}</h3><div class="rtext">{clean_html(x["html"])}</div></div>' for i,x in enumerate(bc[1:],1))
b+=toolbar('bcText')+f'<div class="glass clean kwable hide-sup" id="bcText">{inner}</div>'
open('../texts-belgic.html','w').write(page('texts-belgic.html','比利时信条 原文干净版',b,notes=[note,legend()]))
# ---------- Heidelberg ----------
hc=load('heidelberg')
b=f'<div class="hero rv"><div class="hero-glow"></div><h1>📗 海德堡要理问答 · 干净阅读版</h1><p class="sub">乌尔西努 & 俄利维亚努 · 1563 · 共129问 —— 三部：人的罪和愁苦 · 我们的得救 · 感恩。</p></div>'
hc_intro=call('note','导言',f'原站导言见 <a href="{CCI}/books/book-of-praise/confessions/heidelberg-catechism" target="_blank" rel="noopener">ccifellowship.org 海德堡要理问答</a>。本页按“部—主题—问答”排列，便于背诵。')
inner=''
for x in hc[1:]:
    if not x['title'].startswith('主日'):
        tag='h2' if x['depth']==1 else 'h3'
        pid=re.sub(r'\W','',x['path'].split('catechism/')[1])
        if tag=='h2': inner+=f'<h2 class="sec" id="hc-{pid}"><span class="ico">📗</span>{H.escape(x["title"])}</h2>'
        else: inner+=f'<h3 id="hc-{pid}" style="color:var(--sky)">◆ {H.escape(x["title"])}</h3>'
        continue
    for qa in x.get('qa',[]):
        num=re.match(r'(\d+)',qa['q']).group(1)
        qraw=qa['q']
        qm=re.match(r'(\d+)[．.\s]*问[：:]?\s*(.*)$', qraw)
        if qm:
            qhtml=f'<span class="qa-n">{qm.group(1)}</span><span class="badge-q">Q</span><span class="q-ask">问：</span><span class="q-txt">{H.escape(qm.group(2))}</span>'
        else:
            qhtml=H.escape(qraw)
        ans=clean_html(qa['a'])
        ans=re.sub(r'(<p[^>]*>)?(\s*)(答：)', r'\1\2<span class="badge-a">A</span><span class="a-lab">\3</span>', ans, count=1)
        inner+=f'<div class="item" id="q{num}"><div class="q">{qhtml}</div><div class="rtext">{ans}</div></div>'
b+=toolbar('hcText')+f'<div class="glass clean kwable hide-sup" id="hcText">{inner}</div>'
open('../texts-heidelberg.html','w').write(page('texts-heidelberg.html','海德堡要理问答 原文干净版',b,notes=[note,hc_intro,legend()]))
print('texts ok')
