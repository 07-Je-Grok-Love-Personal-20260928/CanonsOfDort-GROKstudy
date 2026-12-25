# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS, ART, REJ, REJ_DETAIL, TYPES
from memory_maps import icon_memory_map
dort=load('dort')
bypath={x['path'].split('canons-of-dort')[1]:x for x in dort}
ORDER=['h1','h2','h34','h5']
ROM={'h1':'I','h2':'II','h34':'III/IV','h5':'V'}
CN='一二三四五六七八九十'
def head_items(hk):
    s=HEADS[hk]['sec']
    it=[x for p,x in bypath.items() if p.startswith('/'+s+'/')]
    it.sort(key=lambda x:int(x['path'].rsplit('/',1)[1])); return it
def refs_html(refs):
    if not refs: return ''
    return '<details class="refs"><summary>📌 原站经文出处（'+str(len(refs))+'）</summary><ol>'+''.join(f'<li>{H.escape(r)}</li>' for r in refs)+'</ol></details>'
def build_head(hk):
    h=HEADS[hk]; c=h['color']; items=head_items(hk); idx=ORDER.index(hk)
    arts_src=[x for x in items if x['title']!='错谬反驳']; n_art=len(arts_src)
    secnode=bypath['/'+h['sec']]
    sub=secnode['title'].replace(h['no'],'').strip()
    body=f'''<div class="hero rv" style="--c:{c}"><div class="hero-glow"></div>
<div class="chips"><span class="chip">{h['icon']} {h['no']}</span><span class="chip">🌷 {h['tulip']} · {h['tulipEn']}</span><span class="chip">🙏 {h['who']} · {h['verb']}</span></div>
<h1><span class="h-no">{h['no']}</span><span class="h-name">{H.escape(sub)}</span></h1>
<p class="sub">❓ <b>核心问题：</b>{h['q']}</p>
<div class="kpis"><div><b data-count="{n_art}">0</b><span>条正面陈述</span></div><div><b data-count="{len(REJ[hk])}">0</b><span>条错谬反驳</span></div><div><b>{h['tulip']}</b><span>TULIP</span></div></div></div>'''
    # 30-second view + 5-mode icon memory map
    mm_items=[]
    tcount={}
    for x in arts_src:
        n=int(x['path'].rsplit('/',1)[1]); e=ART[hk][n]; ic,tl,tc=TYPES[e['t']]
        tcount[e['t']]=tcount.get(e['t'],0)+1
        m=re.match(r'(第.+?条)\s*(.*)',x['title']); tt=m.group(2) if m else x['title']
        mm_items.append({'n':str(n),'ico':ic,'lab':tt,'kw':e['m'],'cat':e['t'],'color':tc,'href':f'#{hk}-a{n}'})
    mm_cats=[(k,TYPES[k][0],TYPES[k][1],TYPES[k][2]) for k in TYPES if k in tcount]
    mmap_html=icon_memory_map(f'{hk}-art',f'{h["no"]} · 条文图标记忆图（{n_art} 条）','切换 5 种模式：网格速览 / 主题分类 / 记忆钩 / 遮盖自测 / 逻辑脉络；点击卡片直达条文',mm_items,mm_cats)
    tb=bars([(f'{TYPES[k][0]} {TYPES[k][1]}',v,TYPES[k][2]) for k,v in tcount.items()],unit=' 条',maxv=n_art)
    core=''.join(f'<li><span class="n3">{i+1}</span><span>{mk(t)}</span></li>' for i,t in enumerate(h['core3']))
    ov=f'''<div class="grid g2">
<div class="glass rv"><h3 class="h3c" id="core3" data-toc="三句话核心">🎯 三句话核心</h3><ol class="core3">{core}</ol>{call('hook','一句口诀',h['hook'])}</div>
<div class="glass rv"><h3 class="h3c" id="tilebar" data-toc="条文结构分布">📊 条文结构分布</h3>{tb}</div></div>
<div style="margin-top:14px"><h3 class="h3c" id="tilemap" data-toc="五模式记忆图" style="margin:0 0 8px">🧩 五模式图标记忆图</h3>{mmap_html}</div>'''
    body+=sec('glance','⚡','30 秒速览',ov)
    ctx=f'''<div class="grid g3">
<div class="glass rv">{call('hard','抗辩派的主张',h['rem'])}{call('why','为什么写这一项',h['why'])}</div>
<div class="glass rv">{call('bib','整本圣经的视角（圣经神学）',h['bible'])}</div>
<div class="glass rv">{call('cov','圣约神学视角',h['covenant'])}</div></div>'''
    body+=sec('overview','🔭','先看整体：为何写 · 圣经 · 圣约',ctx)
    body+=sec('flow','🔀','逻辑流程图',mm(h['flow'],'括号内数字＝本项条目编号'))
    arts=''
    last_t=None
    for x in arts_src:
        n=int(x['path'].rsplit('/',1)[1]); aid=f'{hk}-a{n}'
        e=ART[hk][n]; ic,tl,tc=TYPES[e['t']]
        if e['t']!=last_t:
            last_t=e['t']
            arts+=f'<h3 class="art-group" id="{hk}-g-{e["t"]}" data-toc="{ic} {tl}">{ic} {tl}</h3>'
        m=re.match(r'(第.+?条)\s*(.*)',x['title']); lab=m.group(1) if m else ''; tt=m.group(2) if m else x['title']
        orig=highlight(clean_html(x['html']),e.get('hl',[]),f'{hk}.{n}')
        err=f'<div class="ax err"><span class="cb">⚠️ 易错</span>{mk(e["x"])}</div>' if e.get('x') else ''
        toc_tt = (tt[:11]+'…') if len(tt)>13 else tt
        arts+=f'''<article class="glass art rv" style="--c:{c}" id="{aid}">
<header class="art-h"><h4 id="{aid}-h" data-toc="{lab} {H.escape(toc_tt)}"><span class="num">{n}</span><span class="at">{H.escape(tt)}<small>{lab} · <i style="--t:{tc}">{ic} {tl}</i></small></span></h4>
<div class="tools"><button class="tb memBtn" data-id="{aid}" title="标记为已背诵">☆ 已背</button><button class="tb tts" data-target="{aid}-o" title="朗读原文">🔊</button><button class="tb reciteBtn" data-target="{aid}" title="遮盖原文，点击显示">🙈</button></div></header>
<p class="kline">{mk(e['k'])}</p>
<div class="orig" id="{aid}-o"><div class="rtext">{orig}</div></div>{refs_html(x['refs'])}
<div class="expl"><div class="ex d"><span class="cb">🔬 解析</span>{mk(e['d'])}</div><div class="ex a"><span class="cb">🌱 应用</span>{mk(e['a'])}</div></div>
<div class="afoot"><div class="ax hook"><span class="cb">🪝 记忆钩</span><span class="m-hook">{e['m']}</span></div>{err}</div>
</article>'''
    body+=sec('articles','📜',f'逐条精读（{n_art} 条）',arts,sub='每条：<strong class="m-core">一句话核心</strong> → 原文（<mark class="o-core">核心句</mark>/<mark class="o-key">重点句</mark>标亮）→ 解析 → 应用 → <span class="m-hook">记忆钩</span>/<span class="m-err">易错</span>。点 ☆ 记录背诵进度。')
    # pitfalls
    body+=sec('pitfalls','⚠️','易错点汇总',table(['❌ 常见误解','✅ 信经的回答'],[(f'<span class="m-err">{a}</span>',b) for a,b in h['errs']]))
    rej=[x for x in items if x['title']=='错谬反驳'][0]
    rom=ROM[hk]
    rows=[]
    for i,(a,b) in enumerate(REJ[hk]):
        pos_nums, logic, take = REJ_DETAIL[hk][i]
        pos_links=' '.join(f'<a class="pos-lk" href="#{hk}-a{pn}">{rom}.{pn}</a>' for pn in pos_nums)
        detail_html=(
            f'<div class="rej-meta">'
            f'<div><span class="cb">🧩 驳斥逻辑</span> {mk(logic)}</div>'
            f'<div class="rej-row"><span class="cb">🔗 对应正面</span> {pos_links}</div>'
            f'<div class="rej-row"><span class="cb">🌱 牧养提示</span> {mk(take)}</div>'
            f'</div>'
        )
        rows.append((f'<b>错谬{CN[i]}</b>',f'<span class="x-no">✗</span> {a}',f'<span class="x-ok">✓</span> {b}{detail_html}'))
    head_note=call('note','如何读错谬反驳表','表格中的概括、驳斥逻辑与牧养提示为 GROKstudy 研读整理，并已逐条链接至本页对应正面条文；正式原文见表格下方，逐字引自 ccifellowship.org。')
    rj=table(['编号','抗辩派错谬（概括）','多特驳斥要点 · 逻辑与正面对应'],rows,cls='rej-t')
    rj+=f'''<article class="glass art rv" style="--c:{c}" id="{hk}-rej"><header class="art-h"><h3 id="{hk}-rej-h" data-toc="错谬反驳原文"><span class="num">⚔️</span><span class="at">错谬反驳 · 原文</span></h3><div class="tools"><button class="tb tts" data-target="{hk}-rej-o">🔊</button></div></header>
<details><summary>展开 / 收起原文（{len(REJ[hk])} 条）</summary><div class="orig" id="{hk}-rej-o">{clean_html(rej['html'])}</div></details></article>'''
    body+=sec('rejection','🛡️','错谬反驳（正反一一对应）',rj)
    cr=f'''<div class="grid g2"><div class="glass rv"><h3 class="h3c" id="xref" data-toc="信条互参">🔗 信条互参</h3>
<p><span class="tag" style="--c:#2563eb">三项联合信条</span> {mk(h['tfu'])}</p><p><span class="tag" style="--c:#64748b">威斯敏斯特（参考）</span> {mk(h['wcf'])}</p>
<p><span class="tag" style="--c:#7c3aed">钥匙经文</span> {'　'.join(f'<span class="m-bib">{v}</span>' for v in h['verses'])}</p></div>
<div class="glass rv"><h3 class="h3c" id="apply" data-toc="生活应用">🌱 生活应用</h3><ul class="ticks">{''.join(f'<li>{mk(a)}</li>' for a in h['apply'])}</ul></div></div>'''
    body+=sec('xr','🧩','互参 · 应用',cr)
    prev=ORDER[idx-1] if idx>0 else None; nxt=ORDER[idx+1] if idx<3 else None
    pg='<nav class="pager">'
    pg+=f'<a class="glass" href="{HEADS[prev]["slug"]}.html"><small>上一项</small>⬅ {HEADS[prev]["no"]} · {HEADS[prev]["short"]}</a>' if prev else '<a class="glass" href="maps.html"><small>上一页</small>⬅ 地图册</a>'
    pg+=f'<a class="glass r" href="{HEADS[nxt]["slug"]}.html"><small>下一项</small>{HEADS[nxt]["no"]} · {HEADS[nxt]["short"]} ➡</a>' if nxt else '<a class="glass r" href="compare.html"><small>下一页</small>三项联合信条对比 ➡</a>'
    body+=pg+'</nav>'
    open(f'../{h["slug"]}.html','w').write(page(h['slug']+'.html',f'{h["no"]} {h["short"]}',body,notes=[head_note]))
for hk in ORDER: build_head(hk)
if MISSING: print('!! highlight phrases not found:',MISSING)
print('heads ok')
