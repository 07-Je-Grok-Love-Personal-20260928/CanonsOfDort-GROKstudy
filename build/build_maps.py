# -*- coding: utf-8 -*-
from common import *
from schematics import SCENES_SVG, scene_block

# live map panel reused across scenes
PANEL='''<div class="imap glass rv" id="liveMap" data-scene="delegates" data-lenis-prevent>
  <div class="imap-bar">
    <label>🗺️ 底图
      <select class="src-sel" aria-label="选择地图底图"></select>
    </label>
    <span class="imap-status">等待加载…</span>
    <button class="btn" id="mapLoad" type="button">加载真实地图</button>
  </div>
  <div class="imap-canvas" role="application" aria-label="交互地图"></div>
  <div class="imap-fallback"><p>⚠️ 当前网络下所有在线底图都无法加载。<br>请直接阅读上方<strong>离线示意图</strong>（不依赖网络）。可稍后点选其他底图重试。</p></div>
</div>
<p class="tiny muted">底图可切换，失败会自动换源；示意图可离线阅读。</p>'''

TABS=''.join(f'<button type="button" data-scene="{k}"{" class=on" if k=="delegates" else ""}">{t}</button>'
             for k,t in [
               ('provinces','🇳🇱 七省'),('dordrecht','🏛️ 会场'),('delegates','🇪🇺 代表'),
               ('parties','⚔️ 两派'),('war','⚔️ 战争'),('world','🌍 传播')])

# hide all but delegates initially? Better show all stacked on maps page with tabs that also filter.
# On maps page I'll show ALL schematics stacked for reading, and the live map is sticky-ish with tabs.
# Tabs switch the live map scene AND can scroll to the schematic.

blocks=[]
for k in ['provinces','dordrecht','delegates','parties','war','world']:
    title,svg,why=SCENES_SVG[k]
    blocks.append(
      f'<article class="mapscene glass rv" id="ms-{k}" data-scene="{k}">'
      f'<h3 class="h3c" id="{k}" data-toc="{title}">{title}</h3>'
      f'<div class="ms-grid"><div class="ms-svg">{svg}</div><div class="ms-why">{mk(why)}</div></div>'
      f'</article>')

b=f'''<div class="hero big rv"><div class="hero-glow"></div>
<div class="chips"><span class="chip">🗺️ 六张离线示意图</span><span class="chip">📡 多种底图 · 自动切换</span><span class="chip">🔌 断网也可读示意图</span></div>
<h1>🌍 地图册 · 历史地理</h1>
<p class="sub">每一幅都先给一张<strong class="m-core">可离线阅读的手绘示意图</strong>，再配同一主题的<strong>真实交互地图</strong>。底图提供多种全球可用来源，失败会自动换源；若全部失败，示意图仍在。</p></div>'''

b+=sec('howto','🔑','怎么用这本地图册',
  call('key','两层一起看','上面是**概念图**（不靠网络、可动画）；下面是**真实地图**（可缩放、换底图、点标记）。先看示意图抓住结构，再进真实地图核对位置。')+
  call('hook','六张图记一段历史','^^七省^^知道政治骨架 → ^^会场^^落到一座城 → ^^代表^^看见国际性 → ^^两派^^看见裂缝 → ^^战争^^看见窗口 → ^^传播^^看见后世。')+
  table(['示意图','要记住的一件事'],[
    ['🇳🇱 七省共和国','全国大会是对“各省主权”的挑战；多特在荷兰省南端、河网交汇处。'],
    ['🏛️ 多特城与会场','讨论在射手公会大厅，宣读在大教堂。'],
    ['🇪🇺 欧洲代表','国际改革宗大会；法国座位空着，次年自行采纳。'],
    ['⚔️ 两派地理','城市摄政 vs 难民教会/多数牧师；裂缝既是神学也是政治。'],
    ['⚔️ 八十年战争','大会开在十二年停战的窗口里。'],
    ['🌍 教义传播','裁决 → 法国采纳 → 与威斯敏斯特一致 → 后世欧陆改革宗传承。'],
  ]))

b+=sec('live','📡','真实交互地图（多源底图）',
  f'<div class="scene-tabs">{TABS}</div>{PANEL}')

b+=sec('atlas','🖼️','六幅示意图（离线）',''.join(blocks))

# tile source note
b+=sec('rhythm','🗓️','大会节奏与读图对照',
  table(['日期 / 场所','对应示意图','为什么要看'],[
    ['1618-11-13 开幕','多特城与会场','先建立「河网交汇的水上商埠」空间感，再看真实底图。'],
    ['议事：射手公会大厅','多特城与会场、欧洲代表汇聚','各国代表团如何抵达、法国席位为何空着。'],
    ['1619-05-06 大教堂宣读','多特城与会场','议事在厅、宣告在堂，两者不要混为一谈。'],
    ['更广的背景','七省、两派地理、八十年战争、世界传播','信经诞生于联邦政治、战争停火与教义论争交织的共和国。'],
  ])
)


b+=sec('chrono','⏳','时空对照：一年、两座城、一条路线',
  table(['时间','地点','发生了什么','神学上留下什么'],[
    ['1618-11-13','多特雷赫特 · 射手公会大厅','大会开幕，各国代表入席。','一场地方争论被提升为改革宗世界的公共裁决。'],
    ['1618-12 至 1619-01','同一会场','抗辩派被传召、辩论，后被除出会场。','争议被明确为五项教义，而不是散乱的抱怨。'],
    ['1619-04-23','多特雷赫特','五项教义正典通过。','欧陆改革宗获得可公开核对的共同标准。'],
    ['1619-05-06','大教堂（Grote Kerk）','信经向会众宣读。','工作台变成讲台：厅里议决，堂里交给教会。'],
    ['1619 之后','海牙、莱顿、再往欧洲与新大陆','代表返程；信经被印刷、翻译、收入教会法规。','地方大会的文字成为联合信条之一。'],
  ])+call('hook','一条线记住','十一月开幕，四月通过，五月宣读；路线的中心始终是==多特雷赫特==，辐射向联省与各国教会。')
)

b+=sec('tiles','📡','底图来源说明',
  table(['底图','类型','测试（2026-11-14，构建环境）'],[
    ['Esri 地形 / 街道 / 卫星 / 浅灰 / 国家地理','全球商业公共切片，速度很快','✅ 可达，真实地图；默认优先'],
    ['OSM 德国、OSM 法国、OSM 人道图层、CyclOSM、OpenTopoMap','OpenStreetMap 生态公共镜像/风格','✅ 可达，真实地图'],
    ['高德标准、高德卫星','国内可访问的公共栅格切片','✅ 标准图层可达；卫星偶有超时，已纳入自动回退'],
    ['OpenStreetMap.org 官方','OSM 官方','⚠️ 本构建网络返回 200 但内容是 403 占位图，故不作为默认；部分家庭网络可用'],
    ['ÖPNVKarte','OSM 衍生','✅ 可达（探测走图片加载）'],
    ['CARTO、Stadia、Stamen、Wikimedia、天地图、MapTiler','—','❌ 需密钥、403/418，或返回“需要 API key”的占位图，未采用'],
  ]))

b+='<nav class="pager"><a class="glass" href="history.html"><small>上一页</small>⬅ 历史 · 地理</a><a class="glass r" href="head1.html"><small>下一页</small>📜 第一项：拣选与弃绝 ➡</a></nav>'

open('../maps.html','w').write(page('maps.html','地图册 · 历史地理',b,map_=True,desc='多特信经历史地图册：离线示意图 + 多源交互地图',notes=[call('note','底图与示意图','底图可切换；若某一源失败会自动换下一个。官方 OSM.org 在部分网络（含部分亚洲/机房出口）会返回“403 占位图”，因此默认优先使用 Esri 与 OSM 德国/法国镜像。高德源面向国内网络。示意图始终可离线阅读。边界与路线均为教学示意，不是测量图。'),call('note','使用说明','切换底图后，最后一次成功的来源会记在本机浏览器。示意图在任何情况下都可以阅读，不依赖底图。')]))
print('maps page ok')
