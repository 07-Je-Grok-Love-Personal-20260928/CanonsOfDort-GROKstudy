# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS, ART, REJ
import re
dort=load('dort')
bypath={x['path'].split('canons-of-dort')[1]:x for x in dort}
ORDER=['h1','h2','h34','h5']
def head_items(hk):
    sec_=HEADS[hk]['sec']
    items=[x for p,x in bypath.items() if p.startswith('/'+sec_+'/') ]
    items.sort(key=lambda x:int(x['path'].rsplit('/',1)[1]))
    return items
def refs_html(refs):
    if not refs: return ''
    return '<details class="refs"><summary>📌 经文出处（'+str(len(refs))+'）</summary><ol>'+''.join(f'<li>{H.escape(r)}</li>' for r in refs)+'</ol></details>'
def build_head(hk):
    h=HEADS[hk]; c=h['color']; items=head_items(hk); idx=ORDER.index(hk)
    secnode=bypath['/'+h['sec']]
    body=f'''<div class="hero rv" style="background:linear-gradient(135deg,{c}66,rgba(15,23,42,.35))">
<div class="chips"><span class="chip">{h['icon']} {h['no']}</span><span class="chip">🌷 TULIP：{h['tulip']} · {h['tulipEn']}</span><span class="chip">📜 {len(items)-1} 条正面陈述 + 错谬反驳 {len(REJ[hk])} 条</span></div>
<h1>{h['no']}<br><span style="font-size:.6em">{secnode['title'].replace(h['no'],'').strip()}</span></h1>
<p class="sub">❓ 核心问题：{h['q']}</p></div>'''
    # overview
    ov=f'''<div class="grid g2">
<div class="glass rv">{call('hard','⚔️ 抗辩派的主张（问题从哪里来）',h['rem'])}{call('key','🎯 为什么写这一项（前因后果）',h['why'])}</div>
<div class="glass rv">{call('bib','📖 整本圣经的视角（圣经神学）',h['bible'])}{call('cov','🤝 圣约神学视角',h['covenant'])}</div></div>'''
    body+=sec('overview','🔭','先看整体：为什么、写什么、怎么用',ov)
    body+=sec('flow','🔀','逻辑流程图',mm(h['flow'])+'<p class="muted center">括号内数字为本项教义条目编号</p>')
    # articles
    arts=''
    for x in items:
        n=int(x['path'].rsplit('/',1)[1]); isrej=(x['title']=='错谬反驳')
        aid=f'{hk}-a{n}' if not isrej else f'{hk}-rej'
        title=H.escape(x['title'])
        if isrej: continue
        e=ART[hk].get(n,{})
        m=re.match(r'(第.+?条)\s*(.*)',x['title']); lab=m.group(1) if m else ''; tt=m.group(2) if m else x['title']
        arts+=f'''<article class="glass art rv" style="--c:{c}" id="{aid}">
<div class="art-h"><h3 id="{aid}-h" data-toc="{lab} {H.escape(tt)}"><span class="num">{n}</span>{lab}　{H.escape(tt)}</h3>
<div class="tools"><button class="btn tts" data-target="{aid}-o">🔊 朗读</button><button class="btn reciteBtn" data-target="{aid}">🙈 背诵</button></div></div>
<div class="orig kwable" id="{aid}-o"><div class="rtext">{clean_html(x['html'])}</div></div>{refs_html(x['refs'])}
<div class="expl">
<div style="border-left:4px solid var(--gold)"><h5>🎯 一句话核心</h5><p><b>{e.get('k','')}</b></p></div>
<div style="border-left:4px solid var(--violet)"><h5>🔬 深度解析</h5><p>{e.get('d','')}</p></div>
<div style="border-left:4px solid var(--emerald)"><h5>🌱 应用</h5><p>{e.get('a','')}</p></div>
</div></article>'''
    body+=sec('articles','📜',f'逐条精读（{len(items)-1} 条）',arts)
    # rejection
    rej=[x for x in items if x['title']=='错谬反驳'][0]
    rows=[(f'<b>错谬{["一","二","三","四","五","六","七","八","九"][i]}</b>',f'<span class="em-red">✗</span> {a}',f'<span class="em-green">✓</span> {b}') for i,(a,b) in enumerate(REJ[hk])]
    rj=call('note','ℹ️ 说明','下表是 GROKstudy 对每条错谬与驳斥的<b>概括</b>，便于记忆；正式原文见表格下方（逐字引自 ccifellowship.org）。')
    rj+=table(['编号','抗辩派错谬（概括）','多特会议驳斥要点（概括）'],rows)
    rj+=f'''<article class="glass art rv" style="--c:{c};margin-top:16px" id="{hk}-rej"><div class="art-h"><h3 id="{hk}-rej-h" data-toc="错谬反驳 原文">⚔️ 错谬反驳 · 原文</h3><div class="tools"><button class="btn tts" data-target="{hk}-rej-o">🔊 朗读</button></div></div>
<details open><summary>展开/收起原文</summary><div class="orig kwable" id="{hk}-rej-o">{clean_html(rej['html'])}</div></details></article>'''
    body+=sec('rejection','🛡️','错谬反驳（Rejection of Errors）',rj)
    # cross refs & application
    cr=f'''<div class="grid g2"><div class="glass rv"><h3 id="xref" data-toc="信条互参">🔗 信条互参</h3>
<p>🟦 <b>三项联合信条：</b>{h['tfu']}</p><p>🟪 <b>威斯敏斯特准则（长老会改革宗，参考）：</b>{h['wcf']}</p>
<p>📖 <b>钥匙经文：</b>{'、'.join(f'<span class="verse">{v}</span>' for v in h['verses'])}</p></div>
<div class="glass rv"><h3 id="apply" data-toc="生活应用">🌱 生活应用</h3><ul class="tight">{''.join(f'<li>{a}</li>' for a in h['apply'])}</ul>{call('key','🧠 记忆钩子',h['hook'])}</div></div>'''
    body+=sec('xr','🧩','互参 · 应用 · 记忆',cr)
    prev=ORDER[idx-1] if idx>0 else None; nxt=ORDER[idx+1] if idx<3 else None
    pg='<div class="pager">'
    pg+=f'<a class="glass card" href="{HEADS[prev]["slug"]}.html">⬅ 上一项：{HEADS[prev]["no"]} {HEADS[prev]["short"]}</a>' if prev else '<a class="glass card" href="history.html">⬅ 历史背景</a>'
    pg+=f'<a class="glass card" style="text-align:right" href="{HEADS[nxt]["slug"]}.html">下一项：{HEADS[nxt]["no"]} {HEADS[nxt]["short"]} ➡</a>' if nxt else '<a class="glass card" style="text-align:right" href="compare.html">三项联合信条对比 ➡</a>'
    pg+='</div>'
    body+=pg
    open(f'../{h["slug"]}.html','w').write(page(h['slug']+'.html',f'{h["no"]} {h["short"]}',body,mermaid=True))
for hk in ORDER: build_head(hk)
print('heads ok')
