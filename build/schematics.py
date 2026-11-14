# -*- coding: utf-8 -*-
"""Offline SVG schematics for history/maps. Live SVG mounts only in view; static WebP otherwise."""
import os, json as _json
_SCHMETA=_json.load(open('sch_meta.json')) if os.path.exists('sch_meta.json') else {}

def wrap(vb, aria, inner, cls=''):
    w,h=vb.split()[2:]
    kid=(cls or 'sch').split()[0]
    svg=(f'<svg viewBox="{vb}" role="img" aria-label="{aria}" xmlns="http://www.w3.org/2000/svg" '
         f'preserveAspectRatio="xMidYMid meet">'
         f'<style>.sch text,.sch .t{{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;'
         f'paint-order:stroke;stroke:var(--bg,transparent);stroke-width:3px;stroke-linejoin:round}}</style>'
         f'{inner}</svg>')
    meta=_SCHMETA.get(kid)
    if meta and os.path.exists('../img/sch/'+kid+'-dark.webp'):
        iw,ih=meta.get('w',int(float(w))),meta.get('h',int(float(h)))
        return (f'<div class="sch {cls}" data-anim="1" data-id="{kid}">'
                f'<img class="sch-img sch-d" alt="{aria}" width="{iw}" height="{ih}" decoding="async" loading="lazy" src="img/sch/{kid}-dark.webp">'
                f'<img class="sch-img sch-l" alt="" width="{iw}" height="{ih}" decoding="async" loading="lazy" src="img/sch/{kid}-light.webp">'
                f'<template class="sch-live">{svg}</template></div>')
    return f'<div class="sch {cls}" data-anim="1" data-id="{kid}">{svg}</div>'

# ---------- 1. Seven provinces 1618 ----------
def svg_provinces():
    # stylized Dutch Republic, west=left (North Sea)
    lands=[
      ('holland','M 40 140 C 50 90 80 70 110 80 C 150 95 155 150 150 200 C 148 250 140 280 120 300 C 90 325 55 300 50 260 C 44 210 32 180 40 140 Z','荷兰 Holland'),
      ('zeeland','M 48 310 C 60 300 90 305 100 325 C 95 345 70 360 52 350 C 40 340 38 320 48 310 Z','泽兰 Zeeland'),
      ('utrecht','M 150 190 C 175 180 200 190 205 215 C 200 240 170 250 155 240 C 140 225 138 200 150 190 Z','乌得勒支'),
      ('gelderland','M 205 175 C 250 150 300 160 320 200 C 325 250 290 290 240 285 C 210 275 200 230 205 175 Z','海尔德兰'),
      ('overijssel','M 230 110 C 270 95 320 105 330 140 C 325 170 280 180 240 170 C 220 155 215 125 230 110 Z','上艾瑟尔'),
      ('friesland','M 150 50 C 190 30 240 40 250 75 C 240 100 190 110 160 100 C 140 85 135 60 150 50 Z','弗里斯兰'),
      ('groningen','M 250 40 C 290 25 340 40 345 75 C 335 100 290 105 260 90 C 245 70 240 50 250 40 Z','格罗宁根'),
    ]
    # generality lands (not a province)
    gen='M 130 300 C 180 290 240 300 260 340 C 240 370 180 375 140 360 C 120 340 115 315 130 300 Z'
    sea='M 0 0 H 160 C 80 80 20 160 10 260 C 5 340 40 400 0 420 V 0 Z'
    cities=[
      (108,155,'阿姆斯特丹','c-acad'),
      (78,215,'海牙','c-pol'),
      (100,188,'莱顿','c-acad'),
      (138,228,'豪达','c-rem'),
      (118,248,'多特','c-syn pulse'),
      (108,235,'鹿特丹','c-city'),
      (190,200,'乌得勒支城','c-city'),
      (155,95,'弗拉讷克','c-acad'),
      (328,88,'格罗宁根城','c-city'),
      (70,335,'米德尔堡','c-city'),
      (200,265,'卢夫斯泰因','c-pol'),
    ]
    paths=''.join(f'<path class="land {k}" d="{d}"><title>{t}</title></path>' for k,d,t in lands)
    labs=''.join(f'<text class="plab {k}" x="{cx}" y="{cy}" text-anchor="middle" font-size="11" font-weight="700">{t.split()[0]}</text>'
                 for (k,d,t), (cx,cy) in zip(lands,[(95,200),(75,332),(175,215),(260,220),(280,140),(195,70),(300,65)]))
    # better label positions hardcoded
    labs='''
      <text class="plab" x="95" y="200" text-anchor="middle" font-size="12" font-weight="800">荷兰</text>
      <text class="plab" x="72" y="338" text-anchor="middle" font-size="10" font-weight="700">泽兰</text>
      <text class="plab" x="178" y="218" text-anchor="middle" font-size="10" font-weight="700">乌得勒支</text>
      <text class="plab" x="262" y="225" text-anchor="middle" font-size="11" font-weight="700">海尔德兰</text>
      <text class="plab" x="282" y="142" text-anchor="middle" font-size="10" font-weight="700">上艾瑟尔</text>
      <text class="plab" x="198" y="72" text-anchor="middle" font-size="10" font-weight="700">弗里斯兰</text>
      <text class="plab" x="305" y="68" text-anchor="middle" font-size="10" font-weight="700">格罗宁根</text>
      <text class="plab dim" x="195" y="340" text-anchor="middle" font-size="9">一般领地</text>
    '''
    dots=''.join(f'<g class="dot" transform="translate({x},{y})"><circle r="5" class="{cls}"/><text x="8" y="4" font-size="9">{n}</text></g>' for x,y,n,cls in cities)
    inner=f'''
    <rect class="skybg" x="0" y="0" width="400" height="420" rx="16"/>
    <path class="sea" d="{sea}"/>
    <text class="sea-t" x="28" y="40" font-size="10" opacity=".7">北海</text>
    {paths}
    <path class="land gen" d="{gen}"/>
    <path class="river" d="M 90 250 C 130 255 150 260 170 250 C 200 240 220 255 250 270" fill="none"/>
    {labs}{dots}
    <g class="legend-mini" transform="translate(250,350)">
      <circle class="c-syn" r="4" cx="0" cy="0"/><text x="8" y="4" font-size="9">大会会址</text>
      <circle class="c-acad" r="4" cx="0" cy="16"/><text x="8" y="20" font-size="9">大学/学术</text>
      <circle class="c-pol" r="4" cx="0" cy="32"/><text x="8" y="36" font-size="9">政治中心</text>
    </g>
    <text x="200" y="408" text-anchor="middle" font-size="10" class="cap">联省共和国七省 · 1618（示意图，非精确边界）</text>
    '''
    return wrap('0 0 400 420','1618年联省共和国七省示意图',inner,'sch-prov')

# ---------- 2. Dordrecht scene ----------
def svg_dordrecht():
    inner='''
    <rect class="skybg" width="640" height="360" rx="16"/>
    <defs>
      <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#7dd3fc" stop-opacity=".55"/><stop offset="1" stop-color="#fef3c7" stop-opacity=".35"/>
      </linearGradient>
      <linearGradient id="rivG" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#0369a1"/><stop offset="1" stop-color="#0ea5e9"/>
      </linearGradient>
    </defs>
    <rect class="dusk" width="640" height="220" fill="url(#skyG)" rx="16"/>
    <!-- distant town silhouette -->
    <g class="town" fill="currentColor" opacity=".55">
      <rect x="40" y="140" width="28" height="60" rx="2"/>
      <rect x="80" y="120" width="36" height="80" rx="2"/>
      <rect x="130" y="150" width="24" height="50"/>
      <polygon points="80,120 98,92 116,120"/>
    </g>
    <!-- Grote Kerk tower (left) -->
    <g class="kerk" transform="translate(200,40)">
      <rect x="28" y="70" width="80" height="110" fill="#9a3412"/>
      <rect x="48" y="10" width="40" height="70" fill="#7f1d1d"/>
      <polygon points="48,10 68,-28 88,10" fill="#450a0a"/>
      <rect x="58" y="22" width="10" height="18" fill="#fde68a" class="win pulse"/>
      <rect x="70" y="22" width="10" height="18" fill="#fde68a" class="win pulse d2"/>
      <text x="68" y="200" text-anchor="middle" font-size="11" font-weight="700">大教堂 Grote Kerk</text>
      <text x="68" y="214" text-anchor="middle" font-size="9">1619.5.6 公开宣读</text>
    </g>
    <!-- Kloveniersdoelen hall -->
    <g class="hall" transform="translate(360,90)">
      <rect x="0" y="40" width="170" height="80" rx="4" fill="#b45309"/>
      <rect x="0" y="20" width="170" height="24" fill="#78350f"/>
      <g class="win">
        ''' + ''.join(f'<rect class="win pulse d{i%3}" x="{12+i*20}" y="52" width="12" height="16" fill="#fde68a"/>' for i in range(7)) + '''
      </g>
      <text x="85" y="140" text-anchor="middle" font-size="11" font-weight="700">射手公会大厅</text>
      <text x="85" y="154" text-anchor="middle" font-size="9">Kloveniersdoelen · 会议主会场</text>
    </g>
    <!-- river -->
    <path class="riverbed" d="M -10 230 C 80 210 200 250 320 230 C 440 210 540 250 660 225 L 660 370 L -10 370 Z" fill="url(#rivG)"/>
    <!-- boats sailing (transform only) -->
    <g class="boat b1" transform="translate(80,250)">
      <polygon points="0,16 40,16 30,8 10,8" fill="#1e293b"/>
      <polygon points="18,8 18,-16 32,8" fill="#f8fafc"/>
    </g>
    <g class="boat b2" transform="translate(400,260)">
      <polygon points="0,14 48,14 36,6 10,6" fill="#1e293b"/>
      <polygon points="20,6 20,-18 38,6" fill="#fef3c7"/>
    </g>
    <!-- windmill -->
    <g class="mill" transform="translate(560,150)">
      <rect x="-6" y="20" width="12" height="50" fill="#57534e"/>
      <g class="sails"><rect x="-4" y="-36" width="8" height="72" fill="#d6d3d1"/><rect x="-36" y="-4" width="72" height="8" fill="#d6d3d1"/></g>
    </g>
    <g class="banner" transform="translate(20,16)">
      <rect width="168" height="36" rx="18" fill="#059669"/>
      <text x="84" y="23" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">1618.11.13 大会开幕</text>
    </g>
    <text x="320" y="348" text-anchor="middle" font-size="10" fill="#e0f2fe">默兹河 / 瓦尔河交汇 · 多特雷赫特是水上商埠，也是七省中资格最老的城市之一</text>
    '''
    return wrap('0 0 640 360','多特雷赫特城与大会会场情景图',inner,'sch-city')

# ---------- 3. Europe delegate routes ----------
def svg_europe():
    # simplified western Europe, NL highlighted
    cities={
      'Dordrecht':(250,155,'#059669'),
      'London':(150,145,'#38bdf8'),
      'Edinburgh':(130,70,'#38bdf8'),
      'Paris':(190,230,'#f43f5e'),
      'Heidelberg':(300,200,'#38bdf8'),
      'Kassel':(310,165,'#38bdf8'),
      'Herborn':(295,180,'#38bdf8'),
      'Bremen':(280,120,'#38bdf8'),
      'Emden':(265,125,'#38bdf8'),
      'Geneva':(250,280,'#38bdf8'),
      'Bern':(265,265,'#38bdf8'),
      'Basel':(275,255,'#38bdf8'),
      'Zürich':(290,260,'#38bdf8'),
      'Schaffhausen':(295,248,'#38bdf8'),
    }
    def pt(n):
        x,y,c=cities[n]; return x,y
    routes=['London','Edinburgh','Paris','Heidelberg','Kassel','Herborn','Bremen','Emden','Geneva','Bern','Basel','Zürich','Schaffhausen']
    dx,dy=pt('Dordrecht')
    lines=[]
    dots_mv=[]
    for i,n in enumerate(routes):
        x,y=pt(n)
        blocked=' blocked' if n=='Paris' else ''
        lines.append(f'<path class="route{blocked}" id="r{i}" d="M {x} {y} Q {(x+dx)/2-10} {(y+dy)/2-20} {dx} {dy}" fill="none"/>')
        if n!='Paris':
            dots_mv.append(f'<circle r="3.5" class="trav t{i%5}" fill="#38bdf8"><animateMotion dur="{3.2+i*0.13:.2f}s" repeatCount="indefinite" calcMode="linear"><mpath href="#r{i}"/></animateMotion></circle>')
    cityg=''
    for n,(x,y,c) in cities.items():
        lab=n if n!='Dordrecht' else '多特'
        cls='hub' if n=='Dordrecht' else ('blocked' if n=='Paris' else '')
        r='8' if n=='Dordrecht' else '4.5'
        pul=' pulse' if n=='Dordrecht' else ''
        ty='-10' if n=='Dordrecht' else '-7'
        cityg+=f'<g class="dot {cls}" transform="translate({x},{y})"><circle r="{r}" fill="{c}" class="{pul.strip()}"/><text x="8" y="{ty}" font-size="9">{lab}</text></g>'
    inner=f'''
    <rect class="skybg" width="480" height="380" rx="16"/>
    <!-- landmass blobs -->
    <path class="land eu" d="M 120 40 C 170 20 200 50 190 90 C 185 110 160 120 140 100 C 115 80 100 55 120 40 Z"/>
    <path class="land eu" d="M 100 120 C 130 110 170 120 200 110 C 260 100 300 90 340 120 C 380 160 400 230 360 280 C 330 330 260 350 210 330 C 150 310 120 270 110 220 C 100 170 80 140 100 120 Z"/>
    <path class="land nl" d="M 230 130 C 255 120 275 135 270 160 C 260 175 235 175 225 160 C 218 145 220 135 230 130 Z"/>
    <text x="150" y="30" font-size="10" class="dim">苏格兰</text>
    <text x="155" y="100" font-size="10">英格兰</text>
    <text x="170" y="270" font-size="10">法兰西</text>
    <text x="340" y="200" font-size="10">德意志</text>
    <text x="250" y="320" font-size="10">瑞士 / 日内瓦</text>
    <text x="236" y="122" font-size="10" font-weight="800">联省</text>
    {''.join(lines)}
    {''.join(dots_mv)}
    {cityg}
    <g transform="translate(16,350)" font-size="9">
      <circle r="4" fill="#059669"/><text x="8" y="4">多特会址</text>
      <circle r="4" cx="80" fill="#38bdf8"/><text x="88" y="4">外国代表团</text>
      <circle r="4" cx="180" fill="#f43f5e"/><text x="188" y="4">法国被禁，座位空着</text>
    </g>
    '''
    return wrap('0 0 480 380','欧洲各代表团前往多特雷赫特的路线示意图',inner,'sch-eu')

# ---------- 4. Remonstrant / Counter-Remonstrant ----------
def svg_parties():
    # Holland zoom: cities colored by leaning (schematic)
    rem=[(90,80,'阿姆斯特丹'),(70,150,'鹿特丹'),(85,120,'哈勒姆'),(100,170,'豪达')]
    mixed=[(55,130,'海牙'),(80,140,'莱顿'),(140,130,'乌得勒支')]
    ctr=[(80,210,'米德尔堡/泽兰'),(160,60,'弗拉讷克'),(200,50,'格罗宁根'),(170,100,'上艾瑟尔'),(180,160,'海尔德兰乡村'),(70,90,'难民教会')]
    def dots(arr,cls):
        return ''.join(f'<g class="dot {cls}" transform="translate({x},{y})"><circle r="8" class="pulse"/><text x="12" y="4" font-size="10">{n}</text></g>' for x,y,n in arr)
    inner=f'''
    <rect class="skybg" width="400" height="300" rx="16"/>
    <path class="land holland" d="M 30 40 C 80 20 160 40 170 100 C 175 170 140 230 80 250 C 30 230 10 140 30 40 Z" opacity=".5"/>
    <text x="50" y="30" font-size="11" font-weight="700">神学地图：谁在哪里占上风？（约 1610–1618）</text>
    {dots(rem,'c-rem')}
    {dots(mixed,'c-mix')}
    {dots(ctr,'c-ctr')}
    <g transform="translate(16,270)" font-size="9">
      <circle class="c-rem" r="5"/><text x="10" y="4">抗辩派偏强（城市摄政）</text>
      <circle class="c-mix" r="5" cx="150"/><text x="160" y="4">拉锯</text>
      <circle class="c-ctr" r="5" cx="210"/><text x="220" y="4">反抗辩派偏强</text>
    </g>
    '''
    return wrap('0 0 400 300','抗辩派与反抗辩派区域分布示意图',inner,'sch-party')

# ---------- 5. Eighty Years' War ----------
def svg_war():
    inner='''
    <rect class="skybg" width="480" height="360" rx="16"/>
    <!-- north republic -->
    <path class="land nl" d="M 80 40 C 160 10 240 30 260 80 C 270 130 230 170 180 180 C 120 185 70 150 60 100 C 55 70 60 50 80 40 Z"/>
    <!-- south spanish -->
    <path class="land es" d="M 70 200 C 140 170 230 180 280 230 C 290 290 220 330 140 330 C 70 320 50 250 70 200 Z"/>
    <text x="150" y="100" text-anchor="middle" font-size="13" font-weight="800">联省共和国</text>
    <text x="150" y="118" text-anchor="middle" font-size="10">改革宗占主导</text>
    <text x="170" y="270" text-anchor="middle" font-size="13" font-weight="800">西属尼德兰</text>
    <text x="170" y="288" text-anchor="middle" font-size="10">西班牙 · 天主教</text>
    <!-- truce / front line -->
    <path class="front" d="M 40 185 C 120 175 200 190 300 200"/>
    <text x="310" y="198" font-size="9" font-weight="700">1609 停战线（示意）</text>
    <!-- battles -->
    <g class="dot c-war" transform="translate(95,145)"><circle r="5" class="pulse"/><text x="8" y="4" font-size="9">莱顿解围 1574</text></g>
    <g class="dot c-war" transform="translate(70,175)"><circle r="5"/><text x="8" y="4" font-size="9">布里尔 1572</text></g>
    <g class="dot c-es" transform="translate(150,230)"><circle r="5"/><text x="8" y="4" font-size="9">安特卫普陷落 1585</text></g>
    <g class="dot c-syn pulse" transform="translate(120,160)"><circle r="7"/><text x="10" y="4" font-size="10" font-weight="800">多特 1618</text></g>
    <g class="dot c-pol" transform="translate(200,310)"><circle r="5"/><text x="8" y="4" font-size="9">瓦朗谢讷 · 德布利殉道</text></g>
    <text x="240" y="50" font-size="11" font-weight="700">八十年战争 1568–1648</text>
    <text x="240" y="66" font-size="9">十二年停战（1609–1621）打开了召开全国大会的窗口</text>
    '''
    return wrap('0 0 480 360','八十年战争与十二年停战线示意图',inner,'sch-war')

# ---------- 6. World spread ----------
def svg_world():
    # simple continent blobs
    inner='''
    <rect class="skybg" width="640" height="340" rx="16"/>
    <g class="land eu" opacity=".85">
      <path d="M 280 70 C 330 50 360 80 350 110 C 330 130 290 135 270 115 C 255 95 260 78 280 70 Z"/>
      <path d="M 300 120 C 330 115 350 150 340 190 C 320 220 290 200 285 160 C 282 135 290 125 300 120 Z"/>
    </g>
    <path class="land na" d="M 80 50 C 150 30 180 70 170 120 C 150 170 100 180 70 150 C 50 110 50 70 80 50 Z" opacity=".85"/>
    <path class="land sa" d="M 140 190 C 180 180 195 230 185 280 C 170 320 140 310 130 260 C 125 220 125 200 140 190 Z" opacity=".85"/>
    <path class="land af" d="M 300 160 C 350 150 380 200 370 250 C 350 300 310 290 300 240 C 292 200 290 170 300 160 Z" opacity=".85"/>
    <path class="land as" d="M 370 50 C 480 30 560 80 540 140 C 500 180 430 170 400 130 C 380 100 385 65 370 50 Z" opacity=".85"/>
    <path class="land oc" d="M 500 220 C 560 210 590 250 570 280 C 540 295 505 270 500 220 Z" opacity=".7"/>
    <!-- ripples from Dort -->
    <g class="hub" transform="translate(310,95)">
      <circle class="ripple r1" r="8"/><circle class="ripple r2" r="8"/><circle class="ripple r3" r="8"/>
      <circle r="6" fill="#059669"/>
      <text x="10" y="-8" font-size="11" font-weight="800">多特 1619</text>
    </g>
    <g class="dot c-syn" transform="translate(300,165)"><circle r="5" class="pulse"/><text x="8" y="4" font-size="9">阿莱斯 1620 法教会采纳</text></g>
    <g class="dot c-acad" transform="translate(230,88)"><circle r="5" class="pulse d2"/><text x="8" y="4" font-size="9">威斯敏斯特 1646</text></g>
    <g class="dot c-acad" transform="translate(120,110)"><circle r="5" class="pulse d3"/><text x="8" y="4" font-size="9">北美（后世）</text></g>
    <g class="dot c-city" transform="translate(330,250)"><circle r="5" class="pulse d2"/><text x="8" y="4" font-size="9">南非（后世）</text></g>
    <g class="dot c-city" transform="translate(470,110)"><circle r="5" class="pulse d3"/><text x="8" y="4" font-size="9">东亚（当代）</text></g>
    <text x="320" y="325" text-anchor="middle" font-size="10">涟漪按时间依次展开：不是“殖民扩张图”，而是教义被教会会议承认与后世传承的示意。</text>
    '''
    return wrap('0 0 640 340','多特信经影响的世界传播示意图',inner,'sch-world')

SCENES_SVG={
  'provinces':('🇳🇱 七省共和国 1618',svg_provinces(),'七省各有主权，荷兰省最富最强；召开“全国大会”本身就是对省权的挑战。多特（Dordrecht）在荷兰省南端、河网交汇处，既是资格最老的城市之一，又比海牙、阿姆斯特丹较少直接卷入派系街巷冲突。'),
  'dordrecht':('🏛️ 多特城与会场',svg_dordrecht(),'大会在射手公会大厅（Kloveniersdoelen）举行，信经于 1619 年 5 月 6 日在大教堂（Grote Kerk）公开宣读。城市靠水而立：商路、难民、印刷品都从这条河网进出。'),
  'delegates':('🇪🇺 欧洲代表汇聚',svg_europe(),'这是一场国际改革宗大会：英王詹姆士一世派代表团，德意志改革宗诸邦、瑞士诸城与日内瓦均出席。法国代表被路易十三禁止，座位空着以示尊重；1620 年法国教会在阿莱斯自行采纳信经。'),
  'parties':('⚔️ 两派地理',svg_parties(),'抗辩派在若干荷兰城市的摄政阶层中更有力量；反抗辩派在泽兰、弗里斯兰、难民教会与多数牧师中占优。地图不是“一城一色”的精确普查，而是帮助记住：**争论沿着城市自治与全国教会、省权与联省团结的裂缝展开。**'),
  'war':('⚔️ 八十年战争',svg_war(),'多特大会开在“十二年停战”（1609–1621）的窗口里。没有这场与西班牙的暂停，全国大会几乎不可想象。战争把南方的殉道记忆（德布利）带到北方，也把“谁才是真正的改革宗”变成一个关乎共和国生存的问题。'),
  'world':('🌍 教义的传播',svg_world(),'信经首先是为联省教会所作的裁决，随即被法国改革宗教会采纳，并与后来的威斯敏斯特准则在恩典教义上一致。后世欧陆改革宗教会（北美、南非等）仍以此为订阅准则之一。涟漪表示承认与传承，并不意味着各地历史相同。'),
}

def scene_block(key, extra=''):
    title,svg,why=SCENES_SVG[key]
    return f'<article class="mapscene glass rv" id="ms-{key}" data-scene="{key}"><header class="ms-h"><h3 class="h3c" id="{key}" data-toc="{title}">{title}</h3></header><div class="ms-grid"><div class="ms-svg">{svg}</div><div class="ms-why">{why}{extra}</div></div></article>'
