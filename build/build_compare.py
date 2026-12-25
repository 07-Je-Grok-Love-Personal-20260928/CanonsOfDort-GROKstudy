# -*- coding: utf-8 -*-
from common import *
from memory_maps import icon_memory_map
import re

bc_src = load('belgic')
hc_src = load('heidelberg')
dt_src = load('dort')
hc_q = {}
for x in hc_src:
    for qa in x.get('qa', []):
        m = re.match(r'(\d+)', qa['q'])
        if m: hc_q[int(m.group(1))] = qa
dt_byp = {x['path'].split('canons-of-dort')[1]: x for x in dt_src}

b='''<div class="hero big rv"><div class="hero-glow"></div><div class="chips"><span class="chip">📘 1561</span><span class="chip">📗 1563</span><span class="chip">📜 1619</span></div><h1>⚖️ 三项联合信条 · 深度对比</h1><p class="sub">比利时信条（1561）· 海德堡要理问答（1563）· 多特信经（1619）—— 同一个信仰，三种声音：<b class="em-sky">告白</b>、<b class="em-green">教导</b>、<b class="em-red">辩正</b>。</p></div>'''

# 5-mode icon memory map for compare
CMP_CATS=[
    ('bc','📘','比利时强项','#2563eb'),
    ('hc','📗','海德堡强项','#059669'),
    ('dt','📜','多特聚焦','#e11d48'),
    ('all','🤝','三者共通','#7c3aed'),
]
CMP_ITEMS=[
    {'n':'01','ico':'📖','lab':'圣经权威与正典','kw':'BC 3–7 · 唯独圣经','cat':'bc','color':'#2563eb','href':'#matrix'},
    {'n':'02','ico':'🕊️','lab':'三一神与普世信经','kw':'BC 8–9 · HC 23–25','cat':'all','color':'#7c3aed','href':'#ecumenical'},
    {'n':'03','ico':'🍂','lab':'原罪与全然败坏','kw':'BC 15 · HC 8 · III/IV.3','cat':'dt','color':'#e11d48','href':'#ex-depravity'},
    {'n':'04','ico':'👑','lab':'神永恒的拣选','kw':'BC 16 · HC 54 · I.7','cat':'dt','color':'#e11d48','href':'#ex-election'},
    {'n':'05','ico':'✝️','lab':'基督的补赎果效','kw':'BC 21 · HC 37 · II.8','cat':'dt','color':'#d97706','href':'#ex-atonement'},
    {'n':'06','ico':'🔥','lab':'有效呼召与重生','kw':'BC 24 · HC 65 · III/IV.11','cat':'dt','color':'#7c3aed','href':'#ex-calling'},
    {'n':'07','ico':'⚖️','lab':'唯独因信称义','kw':'BC 22–23 · HC 60–61','cat':'all','color':'#7c3aed','href':'#same'},
    {'n':'08','ico':'🛡️','lab':'圣徒蒙保守与安慰','kw':'BC 24 · HC 1 · V.8','cat':'dt','color':'#059669','href':'#ex-perseverance'},
    {'n':'09','ico':'🤝','lab':'恩典之约与儿女','kw':'BC 34 · HC 74 · I.17','cat':'all','color':'#0ea5e9','href':'#ex-covenant'},
    {'n':'10','ico':'⛪','lab':'真教会与圣礼','kw':'BC 27–35 · HC 65–82','cat':'bc','color':'#2563eb','href':'#matrix'},
    {'n':'11','ico':'🙏','lab':'十诫与主祷文','kw':'HC 第三部 · 感恩生活','cat':'hc','color':'#059669','href':'#heat'},
    {'n':'12','ico':'🏛️','lab':'政权与末世审判','kw':'BC 36–37 · 公开告白','cat':'bc','color':'#2563eb','href':'#heat'},
]
b+=sec('cmpmap','🗺️','三项对比五模式记忆图',icon_memory_map('compare','三项联合信条 12 大主题对照地图','切换 5 种模式快速记忆三份信条的交集与分工，点击可直达对应原文对照',CMP_ITEMS,CMP_CATS))

rows=[['📅 年代','1561','1563','1618–1619'],
['📍 地点','南尼德兰（今比利时）','德国海德堡（普法尔茨）','荷兰多特雷赫特'],
['✍️ 作者','德布利（个人起草，后经会议修订）','乌尔西努、俄利维亚努等（受选帝侯委托）','国际改革宗大会（荷兰 + 外国代表）'],
['🔥 处境','西班牙天主教政府的逼迫','路德宗与改革宗之争、领地内教会统一','教会内部的抗辩派争议 + 联省政治危机'],
['📐 体裁','信仰告白（37条，系统陈述）','要理问答（129问，问答体）','教会会议裁决（5项教义：59条正面 + 34条驳斥）'],
['🗣️ 语气','“我们相信……”——向世界公开承认','“我/你”——第一人称的安慰与感恩','“正反并陈”——牧养式陈述 + 驳斥错谬'],
['🎯 对象','政府与逼迫者、全体信徒','青年、家庭、会众（讲道与教导）','牧师、神学家、教会会议、会众'],
['⚔️ 主要对手','罗马天主教、重洗派','罗马天主教（如Q80弥撒）及其他误解','抗辩派（阿米念主义）'],
['🧭 结构','神论→圣经→创造与堕落→基督→救恩→教会→政府→末世','罪与愁苦→得救→感恩（使徒信经、圣礼、十诫、主祷文）','拣选→基督的死→败坏与归正→持守'],
['💎 核心关键词','真教会、唯独圣经、三位一体','唯一的安慰','恩典的主权'],
['🔭 视野','全景地图（广度）','心灵家书（温度）','显微镜/护城墙（深度、焦点）']]
VENN='''<svg viewBox="0 0 560 440" class="venn" role="img" aria-label="三项联合信条维恩图">
<circle cx="200" cy="165" r="130" fill="#2563eb" fill-opacity=".2" stroke="#3b82f6" stroke-width="2"/>
<circle cx="360" cy="165" r="130" fill="#059669" fill-opacity=".2" stroke="#10b981" stroke-width="2"/>
<circle cx="280" cy="300" r="130" fill="#e11d48" fill-opacity=".2" stroke="#f43f5e" stroke-width="2"/>
<g font-size="13" text-anchor="middle" fill="currentColor">
<text x="140" y="110" font-weight="700" font-size="15">📘 比利时信条</text><text x="140" y="132">教会 · 圣礼</text><text x="140" y="150">政府 · 末世</text>
<text x="420" y="110" font-weight="700" font-size="15">📗 海德堡</text><text x="420" y="132">唯一的安慰</text><text x="420" y="150">十诫 · 主祷文</text>
<text x="280" y="392" font-weight="700" font-size="15">📜 多特信经</text><text x="280" y="412">补赎范围 · 恩典能力</text>
<text x="280" y="92">使徒信经</text><text x="280" y="110">圣礼</text>
<text x="190" y="278">拣选</text><text x="190" y="296">败坏</text><text x="370" y="278">保守</text><text x="370" y="296">安慰</text>
<text x="280" y="205" font-weight="800" font-size="15">唯独恩典</text><text x="280" y="225">三一 · 基督</text><text x="280" y="243">因信称义</text></g></svg>'''
HEAT=[('三一神 · 普世信经',3,3,1),('圣经的权威',3,2,1),('创造与堕落',3,3,2),('基督的位格',3,3,2),('拣选与弃绝',2,1,3),('补赎的范围与果效',1,2,3),('败坏 · 意志 · 重生',2,2,3),('因信称义',3,3,1),('成圣与善行',2,3,2),('保守与确据',1,2,3),('教会与治理',3,1,1),('圣礼',3,3,1),('政府',3,0,0),('十诫 · 祷告',0,3,0),('末世审判',3,1,0)]
def cell(v): return f'<span class="heat h{v}" title="{"—·○◐●"[v+1] if v else "未涉及"}">{["—","○ 提及","◐ 论述","● 重点"][v]}</span>'
heat=table(['主题','📘 比利时信条','📗 海德堡','📜 多特信经'],[(t,cell(a),cell(b2),cell(c)) for t,a,b2,c in HEAT],cls='heatt')
b+=sec('venn','🎯','一图看懂：交集与重心',f'<div class="grid g2"><div class="glass rv center">{VENN}</div><div class="glass rv">'+call('core','三句话记住三份信条','📘 **比利时信条＝告白**：我们信什么（广度）。<br>📗 **海德堡＝安慰**：这信仰对我意味着什么（温度）。<br>📜 **多特＝辩正**：恩典到底是不是完全的恩典（深度）。')+call('hook','记忆钩','^^告白·教导·辩正^^ ＝ ^^地图·家书·显微镜^^')+call('err','易错','多特信经!!不是!!“加尔文主义五要点”的全部；它只处理被抗辩派挑战的五点，其余教义以比利时信条与海德堡为前提。')+'</div></div>')
b+=sec('heat','🌡️','侧重热力表：不同着力点',heat)
b+=sec('table','📊','总体对比表',table(['维度','📘 比利时信条','📗 海德堡要理问答','📜 多特信经'],rows))

# Thematic side-by-side CCI verbatim excerpts (6 themes)
EX_THEMES = [
    ('ex-election', '👑 拣选', 'BC 第16条 · HC 第54问 · 多特 I.7', 16, 54, '/section1/7', 'head1.html#h1-a7'),
    ('ex-depravity', '🍂 败坏', 'BC 第15条 · HC 第8问 · 多特 III/IV.3', 15, 8, '/section3-4/3', 'head34.html#h34-a3'),
    ('ex-atonement', '✝️ 补赎', 'BC 第21条 · HC 第37问 · 多特 II.8', 21, 37, '/section2/8', 'head2.html#h2-a8'),
    ('ex-calling', '🕊️ 呼召与重生', 'BC 第24条 · HC 第65问 · 多特 III/IV.11', 24, 65, '/section3-4/11', 'head34.html#h34-a11'),
    ('ex-perseverance', '🛡️ 保守与确据', 'BC 第24条 · HC 第1问 · 多特 V.8', 24, 1, '/section5/8', 'head5.html#h5-a8'),
    ('ex-covenant', '🤝 恩典之约与儿女', 'BC 第34条 · HC 第74问 · 多特 I.17', 34, 74, '/section1/17', 'head1.html#h1-a17'),
]
ex_blocks = []
for eid, etitle, esub, bc_i, hc_i, dt_p, dt_href in EX_THEMES:
    bc_item = bc_src[bc_i]
    hc_item = hc_q[hc_i]
    dt_item = dt_byp[dt_p]
    bc_html = clean_html(bc_item['html'])
    hc_html = f'<p><b>{H.escape(hc_item["q"])}</b></p>' + clean_html(hc_item['a'])
    dt_html = clean_html(dt_item['html'])
    ex_blocks.append(
        f'<details class="glass rv cmp-ex" id="{eid}">'
        f'<summary><span class="cmp-ex-t">{etitle}</span> <span class="muted tiny">{esub}</span></summary>'
        f'<div class="grid g3 cmp-ex-grid">'
        f'<div class="cmp-col"><div class="cmp-col-h">📘 <a href="texts-belgic.html#bc{bc_i}">{H.escape(bc_item["title"])}</a></div><div class="orig hide-sup">{bc_html}</div></div>'
        f'<div class="cmp-col"><div class="cmp-col-h">📗 <a href="texts-heidelberg.html#q{hc_i}">海德堡 第{hc_i}问</a></div><div class="orig hide-sup">{hc_html}</div></div>'
        f'<div class="cmp-col"><div class="cmp-col-h">📜 <a href="{dt_href}">多特 {H.escape(dt_item["title"])}</a></div><div class="orig hide-sup">{dt_html}</div></div>'
        f'</div></details>'
    )
b+=sec('excerpts','📜','六大主题 · CCI 原文并排对照','<p class="sec-sub">以下 6 组展开项均逐字引自 ccifellowship.org《敬拜手册》，未作任何改写，可并排细读三份信条在核心教义上的内在一致。</p>' + ''.join(ex_blocks))

b+=sec('same','🤝','相同点：同一个信仰','<div class="grid g3">'+''.join(f'<div class="glass card rv"><h3 style="margin-top:0">{a}</h3><p>{c}</p></div>' for a,c in [
('📖 唯独圣经','三者都以圣经为最高、唯一无误的权威（BC 3-7；HC 21-22；多特全篇以经文为据）。'),
('✝️ 唯独基督','救恩唯独在基督里：BC 20-22，HC 1、12-18、29-30，多特第二项。'),
('🎁 唯独恩典 · 唯独信心','因信称义、信心是神的恩赐：BC 22-23，HC 21、60-61，多特第三四项第14条。'),
('🕊️ 三一神论','都以普世信经为基础（BC 8-9明确接受三大信经；HC 23-25讲解使徒信经）。'),
('💒 教会与蒙恩之道','重视讲道与圣礼：BC 27-35，HC 65-82，多特 III/IV.17、V.14。'),
('🙌 荣耀归神 · 牧养安慰','都不是冷冰冰的学术文献，而是为教会的敬拜、安慰与成圣而写。')])+'</div>')
topics=[['拣选','第16条','第54问','第一项（全部）','第3章'],
['原罪与败坏','第14-15条','第5-11问','第三四项 1-4','第6章'],
['自由意志','第14条','第8问','第三四项 3、16','第9章'],
['基督的补赎','第20-21条','第12-18、37、40问','第二项 1-4','第8章'],
['补赎的范围与果效','第21条（为“我们”）','第1、37问','第二项 5-9','第8章5、8节'],
['呼召与重生','第24条','第8、21、65问','第三四项 6-17','第10章'],
['信心','第22-23条','第21、60-61问','第三四项 14','第14章'],
['成圣与善行','第24条','第86-91问','第五项 12-13','第13、16章'],
['持守与确据','第24、35条','第1、54问','第五项（全部）','第17-18章'],
['恩典之约与儿女','第34条','第74问','第一项 17','第7、28章'],
['蒙恩之道','第33-35条','第65-68问','第三四项 17；第五项 14','第25章'],
['普世信经','第9条','第23问（使徒信经）','—','—']]
b+=sec('matrix','🧩','主题互参矩阵（含威斯敏斯特）',table(['主题','📘 比利时信条','📗 海德堡要理问答','📜 多特信经','📙 威斯敏斯特信仰告白'],topics))
why=f'''<div class="grid g3">
<div class="glass card rv" style="border-top:4px solid #38bdf8"><h3>📘 告白：向世界说</h3><p><b>要解决的问题：</b>逼迫者指控改革宗信徒是叛乱者、异端。</p><p><b>回答：</b>我们信的是大公的、合乎圣经的基督教信仰，并愿在一切合法的事上顺服政府。</p><p class="muted">功能：<b>身份认同</b>与<b>公开辩护</b></p></div>
<div class="glass card rv" style="border-top:4px solid #34d399"><h3>📗 教导：向心灵说</h3><p><b>要解决的问题：</b>如何把信仰传给下一代与普通会众？</p><p><b>回答：</b>用问答体，以“唯一的安慰”为主线：罪—恩—感恩。</p><p class="muted">功能：<b>教育、讲道、敬拜</b></p></div>
<div class="glass card rv" style="border-top:4px solid #e11d48"><h3>📜 辩正：向教会内部说</h3><p><b>要解决的问题：</b>教会内部出现修改恩典教义的主张。</p><p><b>回答：</b>以教会会议的权威，对争议点作精确界定，并以牧养方式驳斥错谬。</p><p class="muted">功能：<b>护卫纯正教义</b>与<b>合一</b></p></div></div>
{call('key','为什么需要三份而不是一份？','<ol class="tight"><li><b>不同的历史问题需要不同的回答：</b>1561年的问题是“我们是谁”（对外）；1563年的问题是“如何教导”（对内）；1618年的问题是“恩典是否完全出于神”（对内部偏差）。</li><li><b>不同的文体有不同的用途：</b>告白适合公开宣认与签署，问答适合背诵与讲道，会议裁决适合精确界定争议。</li><li><b>互补而非重复：</b>比利时信条给出全景；海德堡要理问答给出温度；多特信经在“恩典教义”这一焦点上给出深度。多特信经本身也明确以前两者为基础——它是在已有信条上的“放大镜”，而不是另起炉灶。</li><li><b>历史的连续性与合一：</b>多特大会同时确认了比利时信条与海德堡要理问答，使三者成为荷兰改革宗及其后裔教会的“合一的标准”（Three Forms of Unity），圣职人员须签署认同。</li></ol>')}
{call('hard','三份会不会互相矛盾？','不会。抗辩派曾要求修订比利时信条与海德堡要理问答，多特会议审查后确认二者合乎圣经、无需修改。多特信经并没有增加“新教义”，而是把BC 16（拣选）、BC 14-15（败坏）、HC 1、54（安慰与保守）等已有内容在争议点上说得更精确。')}'''
b+=sec('why','❓','为什么需要三份信条？',why)
b+=sec('flowuse','🔀','三者在教会生活中的分工',mm('flowchart LR\n  E["三大普世信经<br/>使徒 · 尼西亚 · 亚他那修"] --> B["📘 比利时信条<br/>公开告白"]\n  E --> HC["📗 海德堡要理问答<br/>教导与讲道"]\n  B --> D["📜 多特信经<br/>恩典教义的界定"]\n  HC --> D\n  B --> L1["圣职签署 · 对外辩护"]\n  HC --> L2["讲道教导 · 青年要理班 · 家庭"]\n  D --> L3["教会会议 · 牧养安慰 · 辨别异端"]\n  style E fill:#0ea5e9,color:#fff\n  style B fill:#2563eb,color:#fff\n  style HC fill:#059669,color:#fff\n  style D fill:#e11d48,color:#fff'))
eco=table(['普世信经','年代','核心','与多特信经的关系'],[
['使徒信经','约4世纪（源自2世纪罗马洗礼信条）','三一神与基督的救赎事实','多特五项教义都建立在“我信圣而公之教会……罪得赦免……永生”之上'],
['尼西亚信经','325 / 381','子与父同质；圣灵是主','第二项第4条：基督之死有无限价值，因为他是真神'],
['亚他那修信经','约5-6世纪','三位一体与基督二性','第二项第4条：真人、圣洁的人，也是真神；救恩论以正统基督论为根基']])
b+=sec('ecumenical','🌐','三大普世信经：共同根基',eco+'<p class="center"><a class="btn" href="texts-creeds.html">📖 阅读三大普世信经原文</a></p>')
b+=sec('wcf','📙','与威斯敏斯特准则比较',table(['方面','多特信经（欧陆改革宗）','威斯敏斯特信仰告白（长老会改革宗）'],[
['年代/地点','1619 荷兰','1646 英格兰（威斯敏斯特会议）'],['范围','聚焦五项争议教义','完整系统神学（33章）'],['语气','牧养、劝勉、驳斥并陈','精炼、系统、法理式'],['圣约神学','隐含（恩典之约、新约、信徒儿女）','明确（第7章：行为之约与恩典之约）'],['预定论','堕落后预定论式表述为主，避免争议细节','亦未裁定堕落前/后之争，表述更系统（第3章）'],['共同点','恩典教义完全一致；英国代表曾出席多特','威斯敏斯特神学家熟知多特，并在第3、8、10、17章中呼应']]))
b+='<nav class="pager"><a class="glass" href="head5.html"><small>上一页</small>⬅ 第五项</a><a class="glass r" href="texts-dort.html"><small>下一页</small>📜 多特信经原文 ➡</a></nav>'
open('../compare.html','w').write(page('compare.html','三项联合信条对比',b,notes=[
    call('note','如何读热力表','● 重点＝专门、详细的论述；◐ 论述＝有成段讲解；○ 提及＝简短涉及。此为教学概括。'),
    call('note','关于原文对照','“六大主题 · CCI 原文并排对照”中的所有信条正文均由程序直接读取自 ccifellowship.org《敬拜手册》抓取数据，逐字保留。'),
    call('note','关于威斯敏斯特','威斯敏斯特信仰告白（1646）属长老会改革宗，此处作为参考互参，不属三项联合信条。'),
]))
print('compare ok')
