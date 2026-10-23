# -*- coding: utf-8 -*-
import json, re, html as H
from bs4 import BeautifulSoup
SRC='data/'
VERSION='v1.0.0'; DATE='2026-10-23'
CCI='https://ccifellowship.org'
PAGES=[('index.html','🏠 总览'),('history.html','🗺️ 历史·地理'),('head1.html','👑 第一项'),('head2.html','✝️ 第二项'),('head34.html','🕊️ 第三、四项'),('head5.html','🛡️ 第五项'),('compare.html','⚖️ 三项对比'),('texts-dort.html','📜 多特原文'),('texts-creeds.html','📖 普世信经'),('texts-belgic.html','📘 比利时信条'),('texts-heidelberg.html','📗 海德堡'),('memory.html','🧠 记忆训练'),('sources.html','🔗 资料来源')]
def load(k): return json.load(open(SRC+f'src_{k}.json'))
def clean_html(h):
    """keep source text verbatim; only make links absolute and strip classes"""
    s=BeautifulSoup(h,'lxml')
    for a in s.find_all('a'):
        href=a.get('href','')
        if href.startswith('/'): a['href']=CCI+href
        a['target']='_blank'; a['rel']='noopener'
    for t in s.find_all(True):
        if t.name in('a',): continue
        for at in list(t.attrs):
            if at!='class' or t.name!='div': del t[at]
    b=s.body
    return b.decode_contents() if b else ''
def text_of(h):
    s=BeautifulSoup(h,'lxml')
    for t in s.find_all('sup'): t.decompose()
    return s.get_text()
def page(fname,title,body,extra_head='',extra_js='',mermaid=False,leaflet=False,desc='多特信经深度研读 · GROKstudy'):
    nav=''.join(f'<a href="{f}">{t}</a>' for f,t in PAGES)
    libs=''
    if mermaid: libs+='<script src="vendor/mermaid.min.js"></script>'
    if leaflet: extra_head+='<link rel="stylesheet" href="vendor/leaflet.css"><script src="vendor/leaflet.js"></script>'
    return f'''<!doctype html><html lang="zh-Hans" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} · 多特信经 GROKstudy</title><meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🌷</text></svg>">
<link rel="stylesheet" href="assets/style.css">{extra_head}
<script>try{{var t=localStorage.getItem('gs-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head><body>
<div class="bg-orbs"><i></i><i></i><i></i><i></i></div>
<header class="topbar">
 <button class="btn icon-btn" id="tocBtn" title="目录 显示/隐藏" aria-label="目录">☰</button>
 <a class="brand" href="index.html">🌷 <b>多特信经</b> <small class="muted">GROKstudy</small></a>
 <nav class="nav">{nav}</nav>
 <button class="btn icon-btn hide-sm" id="fsDn" title="字体缩小">A-</button>
 <button class="btn icon-btn hide-sm" id="fsUp" title="字体放大">A+</button>
 <button class="btn icon-btn" id="themeBtn" title="明暗切换">🌓</button>
</header>
<div class="progress"></div>
<aside class="toc" id="toc"><h4>📑 本页目录 <button class="btn" id="tocClose" title="隐藏目录">✕</button></h4>
<input id="tocFilter" placeholder="🔍 筛选目录…"><ol id="tocList"></ol>
<hr style="border-color:var(--line)"><h4>🧭 全站页面</h4><ol>{''.join(f'<li><a href="{f}">{t}</a></li>' for f,t in PAGES)}</ol></aside>
<div class="scrim"></div>
<main id="main">{body}</main>
<footer><div>🌷 多特信经 · Canons of Dort — <b>CanonsOfDort-{DATE}-{VERSION}-GROKstudy</b>。信经/信条原文一律引自 <a href="{CCI}" target="_blank" rel="noopener">基督教华人网络团契 ccifellowship.org</a>（敬拜手册），讲解为 GROKstudy 原创研读笔记，仅供学习。</div></footer>
<button class="btn icon-btn totop" title="回到顶部">⬆</button>
{libs}<script src="assets/app.js"></script>{extra_js}
</body></html>'''
def sec(id,ico,title,inner,cls='block'):
    return f'<section class="{cls}"><h2 class="sec rv" id="{id}"><span class="ico">{ico}</span>{title}</h2>{inner}</section>'
def call(kind,title,text):
    return f'<div class="call k-{kind} rv"><b class="t">{title}</b>{text}</div>'
def table(headers,rows):
    th=''.join(f'<th>{h}</th>' for h in headers)
    tr=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
    return f'<div class="table-wrap rv"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
def mm(code): return f'<div class="mm glass rv"><pre class="mermaid">{H.escape(code)}</pre></div>'
