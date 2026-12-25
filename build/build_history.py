# -*- coding: utf-8 -*-
from common import *
from schematics import SCENES_SVG
from memory_maps import icon_memory_map
import json

b='''<div class="hero big rv"><div class="hero-glow"></div><img class="hero-img" src="img/engraving.jpg" alt="" width="420" height="300" decoding="async">
<div class="chips"><span class="chip">🇳🇱 低地国家</span><span class="chip">⚔️ 八十年战争</span><span class="chip">🕊️ 十二年停战</span></div>
<h1>🗺️ 历史 · 故事线 · 地理 · 文化</h1><p class="sub">把信经放回 17 世纪初的低地国家：<mark class="m-key">战争中的新兴共和国</mark>、大学讲堂的神学争论、<span class="m-hard">省议会与亲王的权力角力</span>，以及一场汇聚欧洲改革宗的国际大会与四百年传承。</p></div>'''

TL=[('1559/60','奥德瓦特','雅各·阿米念（Jacobus Arminius）出生。','#94a3b8'),
('1561','南尼德兰','德布利写成《比利时信条》，向西班牙腓力二世表明改革宗信徒是守法的公民。','#38bdf8'),
('1563','海德堡','选帝侯腓德烈三世下令编写的《海德堡要理问答》出版。','#38bdf8'),
('1566','低地国家','“破坏圣像运动”；安特卫普会议采纳比利时信条。','#94a3b8'),
('1567','瓦朗谢讷','德布利为主殉道。','#f43f5e'),
('1568','低地国家','反抗西班牙的“八十年战争”开始（1568–1648）。','#f43f5e'),
('1571','埃姆登','流亡教会召开埃姆登会议，确立长老会制教会秩序并采纳两份信条。','#38bdf8'),
('1575','莱顿','莱顿大学创立——莱顿城抵挡西班牙围城的“奖赏”。','#a78bfa'),
('1579/81','乌得勒支 · 海牙','《乌得勒支同盟》（1579）；《断绝法案》（1581）宣布不再效忠腓力二世。','#94a3b8'),
('1584','代尔夫特','“沉默者”奥兰治亲王威廉遇刺。其子莫里斯（Maurits）后任执政。','#f43f5e'),
('1588','阿姆斯特丹','阿米念在阿姆斯特丹任牧师，讲解罗马书第7、9章时引起争议。','#a78bfa'),
('1603','莱顿','阿米念任莱顿大学神学教授，与同事戈马鲁斯（Franciscus Gomarus）激烈争论预定论。','#a78bfa'),
('1609','莱顿 · 安特卫普','阿米念去世（10月）；同年西班牙与联省签订“十二年停战”（1609–1621）。','#a78bfa'),
('1610','豪达','1月，46位牧师签署由乌滕博加特（Uytenbogaert）起草的《抗辩书》（Remonstrance）五条，呈交荷兰省议会——“抗辩派”由此得名。','#e11d48'),
('1611','海牙','反抗辩派提出《反抗辩书》七条；海牙会议双方辩论无果。','#e11d48'),
('1617','海牙','奥尔登巴内费尔特推动“严厉决议”，允许城市招募地方雇佣兵；莫里斯公开站在反抗辩派一边。','#f59e0b'),
('1618.8','海牙','莫里斯逮捕奥尔登巴内费尔特、格劳秀斯（Hugo Grotius）等人。','#f59e0b'),
('1618.11.13','多特雷赫特','联省议会召集的全国大会开幕，主席为博格曼（Johannes Bogerman）。','#059669'),
('1618.12.6','多特雷赫特','以埃皮斯科皮乌斯（Simon Episcopius）为首的13位抗辩派代表出席。','#059669'),
('1619.1.14','多特雷赫特','抗辩派代表因拒不配合大会程序而被逐出会场。','#059669'),
('1619.4.23','多特雷赫特','多特信经由全体代表签署。','#059669'),
('1619.5.6','多特雷赫特','信经在大教堂（Grote Kerk）公开宣读。','#059669'),
('1619.5.13','海牙','奥尔登巴内费尔特被处决。','#f43f5e'),
('1619.5.29','多特雷赫特','大会闭幕。此前还决议新译圣经（国家译本）、修订教会规章、加强要理问答教导。','#059669'),
('1620','阿莱斯（法国）','法国改革宗教会在阿莱斯会议上采纳多特信经。','#38bdf8'),
('1621','卢夫斯泰因城堡','格劳秀斯藏在书箱中越狱逃亡。','#94a3b8'),
('1637','莱顿','多特大会决议翻译的《国家译本》（Statenvertaling）圣经出版。','#a78bfa'),
('1643–1649','威斯敏斯特','威斯敏斯特会议召开，其信仰告白在恩典教义上与多特一致。','#38bdf8'),
('1648','明斯特','《明斯特和约》：西班牙正式承认荷兰共和国独立。','#94a3b8')]
tl=''.join(f'<div class="tl rv" style="--c:{c}"><div class="glass"><span class="yr">{y}</span> <span class="where">📍 {w}</span><div>{t}</div></div></div>' for y,w,t,c in TL)

ERA=[(1559,1568,'信仰与逼迫','#38bdf8'),(1568,1603,'独立战争','#f43f5e'),(1603,1610,'莱顿之争','#a78bfa'),(1610,1618,'抗辩危机','#e11d48'),(1618,1619.5,'多特大会','#059669'),(1619.5,1648,'余波·和约','#94a3b8')]
a0,a1=1559,1648
band=''.join(f'<div class="era" style="--l:{(x-a0)/(a1-a0)*100:.2f}%;--w:{(y-x)/(a1-a0)*100:.2f}%;--c:{c}" title="{int(x)}–{int(y)} {t}"><span>{t}</span></div>' for x,y,t,c in ERA)
ticks=''.join(f'<span style="--l:{(y-a0)/(a1-a0)*100:.2f}%">{y}</span>' for y in [1559,1568,1603,1610,1618,1648])
b+=sec('eras','📏','时代刻度：90 年一眼看完',f'<div class="glass rv"><div class="eraband-wrap"><div class="eraband">{band}</div><div class="eraticks">{ticks}</div></div>'+call('key','抓住关键年份','^^1561 比利时信条 · 1563 海德堡 · 1610 抗辩书 · 1618-19 多特^^ —— 三项联合信条 ==58 年间==先后成形。')+'</div>')

# 5-mode icon memory map for history
H_CATS=[
    ('bg','🔥','战争与奠基','#38bdf8'),
    ('cr','⚔️','争论与危机','#e11d48'),
    ('sy','🏛️','大会与裁决','#059669'),
    ('af','🌍','余波与传承','#a78bfa'),
]
H_ITEMS=[
    {'n':'1561','ico':'📘','lab':'比利时信条','kw':'德布利公开告白','cat':'bg','color':'#38bdf8','href':'#timeline'},
    {'n':'1563','ico':'📗','lab':'海德堡要理问答','kw':'唯一的安慰·教导','cat':'bg','color':'#38bdf8','href':'#timeline'},
    {'n':'1568','ico':'⚔️','lab':'八十年战争爆发','kw':'抗西班牙·难民北迁','cat':'bg','color':'#f43f5e','href':'#story'},
    {'n':'1603','ico':'🎓','lab':'莱顿大学讲堂之争','kw':'阿米念 vs 戈马鲁斯','cat':'cr','color':'#a78bfa','href':'#story'},
    {'n':'1609','ico':'🕊️','lab':'十二年停战窗口','kw':'外患暂停·内争浮出','cat':'cr','color':'#f59e0b','href':'#timeline'},
    {'n':'1610','ico':'📜','lab':'豪达《抗辩书》','kw':'46牧师五点·诉诸省议会','cat':'cr','color':'#e11d48','href':'#power'},
    {'n':'1618','ico':'👑','lab':'莫里斯逮捕大议长','kw':'联省议会召集全国大会','cat':'cr','color':'#d97706','href':'#power'},
    {'n':'1618–19','ico':'🏛️','lab':'多特国际大会','kw':'抗辩派被逐·签署五项教义','cat':'sy','color':'#059669','href':'#rem-response'},
    {'n':'1619.5','ico':'⛪','lab':'大教堂宣读与规章','kw':'议事在厅·宣告在堂','cat':'sy','color':'#059669','href':'#delegations'},
    {'n':'1620–今','ico':'🌍','lab':'四百年欧陆传承','kw':'国家译本·订阅制度·全球教会','cat':'af','color':'#a78bfa','href':'#transmission'},
]
b+=sec('histmap','🗺️','历史五模式图标记忆图',icon_memory_map('history','从 1561 到今日：10 个关键历史坐标','切换 5 种模式快速记忆多特大会的来龙去脉与后世传承',H_ITEMS,H_CATS))

b+=sec('power','🏛️','权力结构：神学与政治危机',mm('''flowchart TB
  SG["联省议会 States General<br/>召集全国大会"] --- MA["执政 莫里斯亲王<br/>军队 · 支持反抗辩派"]
  SG --- HO["荷兰省议会<br/>大议长 奥尔登巴内费尔特"]
  HO -->|"保护 · 宽容"| RE["抗辩派 Remonstrants<br/>1610 抗辩书"]
  MA -->|"1618 逮捕大议长"| HO
  CR["反抗辩派 Contra-Remonstrants<br/>难民教会 · 多数牧师"] -->|"要求全国教会会议"| SG
  SG ==>|"1618.11"| SY["🏛️ 多特大会<br/>国内+外国代表"]
  SY ==>|"1619"| CD["📜 多特信经"]
  style SY fill:#059669,color:#fff,stroke:#059669
  style CD fill:#e11d48,color:#fff,stroke:#e11d48
  style RE fill:#7c3aed,color:#fff,stroke:#7c3aed
  style MA fill:#d97706,color:#fff,stroke:#d97706''','政治与教会的交织（简化）')+call('core','一句话','表面是**预定论**之争，深处是==教会与国家谁说了算==、==各省主权与联省团结==之争。'))
b+=sec('timeline','⏳','时间线（1559–1648）',f'<div class="timeline">{tl}</div>')

# storyline
ST=[('第一幕','🔥 风暴前夜（1559–1600）','低地国家十七省属于西班牙哈布斯堡王朝。改革宗信徒遭受宗教裁判所逼迫，德布利以《比利时信条》为信仰辩护并殉道。1568年起，北方各省在奥兰治的威廉领导下反抗西班牙，宗教自由与政治独立交织在一起。大量南方（弗兰德、布拉班特）改革宗难民北迁，成为荷兰改革宗教会的骨干。'),
('第二幕','🎓 莱顿的讲堂（1603–1609）','阿米念曾在日内瓦受教于伯撒（Beza），却逐渐质疑改革宗的预定论。在莱顿大学，他与戈马鲁斯展开公开辩论：拣选是否基于神预见的信心？恩典是否可被抗拒？1609年阿米念去世，但争论并未结束，反而扩散到讲台与市政厅。'),
('第三幕','📜 《抗辩书》请愿（1610–1617）','阿米念的跟随者向荷兰省议会递交《抗辩书》，请求国家保护他们的教导，并主张由政府而非教会会议来处理争议。荷兰省大议长奥尔登巴内费尔特倾向于宽容抗辩派，并坚持各省主权；反抗辩派则要求召开全国教会会议。神学争论演变为“教会与国家”“省权与联省”的政治危机，甚至险些引发内战。'),
('第四幕','⚔️ 亲王出手（1617–1618）','执政莫里斯亲王站到反抗辩派一边，1618年解散城市雇佣兵、逮捕奥尔登巴内费尔特与格劳秀斯。联省议会随即召集全国大会，并邀请外国改革宗教会派代表出席，使之成为一次具有国际权威的会议。'),
('第五幕','🏛️ 多特大会（1618–1619）','大会在多特雷赫特的射手公会大厅（Kloveniersdoelen）举行。抗辩派代表被传召后，因坚持按自己的方式辩论、拒绝接受大会程序而被逐。大会随后逐条审查抗辩派五点，各代表团分别提交书面意见，最终形成以牧养语气写成、正反两面并陈的《多特信经》，并于1619年4月签署。'),
('第六幕','🌅 余波与宽容（1619–1650）','约两百名抗辩派牧师被免职或流放，奥尔登巴内费尔特被处决，格劳秀斯越狱逃亡。1625年莫里斯去世后，抗辩派逐渐被容忍，在阿姆斯特丹建立教会。另一方面，多特会议留下了《国家译本》圣经、《多特教会规章》和三项联合信条体系，深刻塑造了荷兰、法国、英格兰、苏格兰以及后来北美与世界各地的改革宗教会。')]
st=''.join(f'<div class="glass card rv"><span class="tag" style="--c:#7c3aed">{a}</span><h3 data-toc="{t}">{t}</h3><p>{d}</p></div>' for a,t,d in ST)
b+=sec('story','🎬','故事线：六幕剧',f'<div class="grid g3">{st}</div>')

# Remonstrant delegates stance & reaction/aftermath
REM_RESP = f'''<div class="grid g2">
<div class="glass card rv"><h3 class="h3c" data-toc="会场程序之争">⚖️ 会场中的程序之争（1618.12–1619.1）</h3>
<p>1618年12月6日，以莱顿神学教授<b>西门·埃皮斯科皮乌斯</b>（Simon Episcopius）为首的 13 位抗辩派代表应召出席。双方在定位与程序上迅速僵持：</p>
<ul class="tight">
<li><b>身份之争：</b>大会与联省议会将抗辩派定位为“被传召接受审查的教义异议方”；抗辩派则抗议称大会多数席位由反抗辩派占据，要求以“平等辩论方”身份展开自由辩论。</li>
<li><b>议题顺序之争：</b>抗辩派坚持要先重点攻击改革宗的“弃绝教义”（reprobation），借此动摇对手立场；大会主席博格曼与外国代表团坚持须按《抗辩书》五点顺序，先由抗辩派书面陈述其正面主张并逐条接受审查。</li>
<li><b>被逐与缺席审查：</b>因抗辩派多次拒绝服从大会与政治专员的程序裁定，1619年1月14日博格曼将其逐出会场。此后大会依据抗辩派已出版的著作及书面意见完成审定。</li>
</ul></div>
<div class="glass card rv"><h3 class="h3c" data-toc="会后反应与演变">🧭 会后反应与抗辩派演变（1619 之后）</h3>
<p>多特裁决公布后，联省议会执行了免职与流放令，约 200 名拒绝签署停止传讲承诺的抗辩派牧师离开讲台，但抗辩派并未消失：</p>
<ul class="tight">
<li><b>成立独立宗派（1619）：</b>流亡牧师于 1619 年秋在安特卫普成立<b>抗辩派兄弟会</b>（Remonstrant Brotherhood / Remonstrantse Broederschap），出版《抗辩派会议记录》（<i>Acta et Scripta Synodalia Dordracena Ministrorum Remonstrantium</i>, 1620）反驳多特程序。</li>
<li><b>发表信仰告白（1621）：</b>埃皮斯科皮乌斯起草《抗辩派信仰告白》（<i>Confessio Remonstrantium</i>），从最初聚焦五点扩展为更系统、强调宗教宽容与理性自由的阿米念神学。</li>
<li><b>获准回归与神学院（1630–1634）：</b>1625年莫里斯去世、其弟腓特烈·亨利继任执政后，政策转向宽容；抗辩派于 1630 年代在阿姆斯特丹公开建堂，并于 1634 年设立抗辩派神学院，后来间接影响了英国阿米念主义与 18 世纪卫斯理宗。</li>
</ul></div></div>'''
b+=sec('rem-response','🗣️','抗辩派在会场与会后的回应',REM_RESP)

# Post-1650 transmission timeline
TRANS_TL = [
    ('1619', '多特雷赫特', '<b>确立订阅制度与教会规章：</b>大会通过《多特教会规章》（Church Order of Dort）与《签署书》（Formula of Subscription），规定牧师、长老、执事与神学教授须公开签署认同《比利时信条》《海德堡要理问答》与《多特信经》，三项联合信条正式定型为欧陆改革宗的“合一标准”。', '#059669'),
    ('1620', '法国阿莱斯', '<b>法国改革宗教会采纳：</b>虽被路易十三禁止出席多特，法国全国总会于 1620 年阿莱斯会议（Synod of Alès）正式批准并要求牧者签署多特信经。', '#38bdf8'),
    ('1628', '北美新阿姆斯特丹（纽约）', '<b>跨越大西洋传至北美：</b>第一间荷兰改革宗教会（今 Marble Collegiate Church 前身）在新阿姆斯特丹建立，在阿姆斯特丹区会监督下持守三项联合信条与多特教会规章。', '#38bdf8'),
    ('1637', '荷兰莱顿', '<b>《国家译本》出版：</b>多特大会决议重译的荷兰语圣经（<i>Statenvertaling</i>）连同详尽的改革宗边注出版，将多特神学深度融入荷兰家庭敬拜与公共文化。', '#a78bfa'),
    ('1652', '南非开普敦', '<b>传入非洲南部：</b>随荷兰东印度公司建立开普殖民地，荷兰改革宗教会（NGK）扎根南非，三项联合信条成为南非归正传统（含后来 1859 年成立的 GKSA）的认信根基。', '#0ea5e9'),
    ('1834 & 1886', '荷兰本土', '<b>分离运动（Afscheiding）与哀悼复兴（Doleantie）：</b>面对 19 世纪国立教会自由派神学泛滥，德科克（Hendrik de Cock, 1834）与亚伯拉罕·凯波尔（Abraham Kuyper, 1886）先后发起复兴与重整运动，核心诉求正是回归三项联合信条与多特教会规章的严格认信订阅。', '#e11d48'),
    ('1857–1996', '北美欧陆改革宗谱系', '<b>在北美多支归正宗派延续：</b>荷兰移民先后建立北美基督教改革宗教会（CRCNA, 1857）、美国更正教改革宗教会（PRCA, 1924）、加拿大改革宗教会（CanRC, 1950）与北美联合改革宗教会（URCNA, 1996），均以三项联合信条为共同认信标准。', '#d97706'),
    ('20 世纪末至今', '华人改革宗教会', '<b>中文《敬拜手册》与全球华人认信：</b>随北美与欧陆改革宗宣教及神学翻译，三项联合信条、多特教会规章与签署书被译为中文并收入《敬拜手册》（如 ccifellowship.org 所录译本），成为众多华人欧陆改革宗教会的认信与教导根基。', '#059669'),
]
trans_html = '<div class="timeline">' + ''.join(
    f'<div class="tl rv" style="--c:{c}"><div class="glass"><span class="yr">{y}</span> <span class="where">📍 {w}</span><div>{t}</div></div></div>'
    for y, w, t, c in TRANS_TL
) + '</div>'
b+=sec('transmission','🌍','后世传承时间线（1619–今日）',trans_html)

# Six schematic cards WITH lazy-loaded thumbnails!
SCH_FILE = {
    'provinces': 'sch-prov',
    'dordrecht': 'sch-city',
    'delegates': 'sch-eu',
    'parties':   'sch-party',
    'war':       'sch-war',
    'world':     'sch-world',
}
cards=''
for k in ['provinces','dordrecht','delegates','parties','war','world']:
    title,_,why=SCENES_SVG[k]
    short=why.split('。')[0]+'。'
    sf=SCH_FILE[k]
    thumb=(f'<div class="ms-thumb-w">'
           f'<img class="ms-thumb mm-d" src="img/sch/{sf}-dark.webp" alt="{H.escape(title)}" loading="lazy" decoding="async" width="440" height="300">'
           f'<img class="ms-thumb mm-l" src="img/sch/{sf}-light.webp" alt="{H.escape(title)}" loading="lazy" decoding="async" width="440" height="300">'
           f'</div>')
    cards+=f'<a class="glass card rv ms-card" href="maps.html#ms-{k}">{thumb}<h3 class="h3c" id="sch-{k}" data-toc="{title}">{title}</h3><p>{mk(short)}</p><span class="tiny">进入地图册查看大图 ➜</span></a>'
b+=sec('schematics','🖼️','六幅示意图：空间记忆',
    f'<div class="grid g3">{cards}</div>'+call('hook','读图口诀','^^七省骨架 · 会场落点 · 代表汇聚 · 两派裂缝 · 战争窗口 · 后世涟漪^^')+
    '<p class="center"><a class="btn pri" href="maps.html">🌍 打开地图册：完整示意图（可离线）+ 多源真实地图</a></p>')

# delegations
DEL_ROWS=[
['联省共和国','多特雷赫特 / 荷兰省','东道主。会址在射手公会大厅；信经于 1619-05-06 在大教堂公开宣读。'],
['英格兰、苏格兰','伦敦、爱丁堡','英王詹姆士一世派出卡尔顿、达文南特、霍尔、沃德等；苏格兰人巴尔坎夸尔随英国代表团。'],
['普法尔茨','海德堡','海德堡要理问答的故乡；斯库尔特图斯等。'],
['黑森、不来梅、拿骚-韦特劳、瑞士','卡塞尔、不来梅、赫博恩、日内瓦/苏黎世/伯尔尼/沙夫豪森','德意志与瑞士改革宗各城的书面与出席代表。'],
['法兰西','巴黎（缺席）','王室禁止成行，会场为法国代表留空席——示意图上的红点。'],
]
b+=sec('delegations','🧭','谁来了、在哪议、何时宣读',
  table(['来源','城市','要点'],DEL_ROWS)+
  call('key','会场分工','==议事在厅，宣告在堂==：射手公会大厅（Kloveniersdoelen）容纳各国代表与政治列席；大教堂（Grote Kerk）承担公开宣读。1618-11-13 开幕，1619-05-06 宣读。')
)

b+=sec('geo','🗺️','地理位置：汇聚多特',
('<div class="scene-tabs">'
+'<button type="button" data-scene="delegates" class="on">🇪🇺 代表</button>'
+'<button type="button" data-scene="provinces">🇳🇱 七省</button>'
+'<button type="button" data-scene="dordrecht">🏛️ 会场</button>'
+'<button type="button" data-scene="parties">⚔️ 两派</button>'
+'<button type="button" data-scene="war">⚔️ 战争</button>'
+'<button type="button" data-scene="world">🌍 传播</button></div>'
+'<div class="imap glass rv" id="liveMap" data-scene="delegates" data-lenis-prevent>'
+'<div class="imap-bar"><label>🗺️ 底图 <select class="src-sel" aria-label="选择地图底图"></select></label>'
+'<span class="imap-status">等待加载…</span><button class="btn" id="mapLoad" type="button">加载真实地图</button></div>'
+'<div class="imap-canvas" role="application" aria-label="交互地图"></div>'
+'<div class="imap-fallback"><p>⚠️ 所有在线底图均失败，请改看本页示意图（可离线）。</p></div></div>'
+'<p class="tiny muted">🟢 大会 · 🟣 学术/教会 · 🔴 抗辩或逼迫 · 🔵 外国代表。底图失败会自动换源；示意图不依赖网络。详情见 <a href="maps.html">地图册</a>。</p>')+
table(['代表来源','代表人物（部分）','备注'],[
['🇳🇱 荷兰各省','博格曼（主席）、戈马鲁斯、卢贝图斯、亨米乌斯（书记）','各省教会代表 + 大学教授 + 联省议会政治代表'],
['🇬🇧 英国','乔治·卡尔顿、约翰·达文南特、约瑟·霍尔（后由古德接替）、撒母耳·沃德；苏格兰的巴尔坎夸尔','英王詹姆士一世派遣；在第二项的表述上持较温和的“普遍充足性”立场'],
['🇩🇪 普法尔茨','斯库尔特图斯、托珊努斯、阿尔丁','海德堡要理问答的故乡'],
['🇩🇪 黑森、拿骚-韦特劳、不来梅、埃姆登','阿尔施泰德、马蒂尼乌斯等','德意志改革宗诸邦'],
['🇨🇭 瑞士诸城与日内瓦','布赖廷格（苏黎世）、迪奥达蒂、特龙尚（日内瓦）','加尔文、伯撒的传统'],
['🇫🇷 法国','（未能出席）','路易十三禁止；座位空着以示尊重，1620年采纳']]))

# culture (deduplicated: 6 clean cards, 8.7-8.9 merged into section 9 below)
CU=[('⚓','商业共和国','联省共和国以航运与贸易立国，1602年成立荷兰东印度公司（VOC）。富有的城市“摄政阶层”（regenten）掌握市政，重视商业秩序与宗教宽容，多倾向抗辩派。'),
('🌊','与水争地','“神创造世界，荷兰人创造荷兰。”堤坝与围垦塑造了重视合作、地方自治与契约精神的社会——这也解释了各省主权意识之强。'),
('🏘️','七省联邦','荷兰、泽兰、乌得勒支、海尔德兰、上艾瑟尔、弗里斯兰、格罗宁根七省各自为政；荷兰省最强。召开“全国大会”本身就是对省权的挑战。'),
('🧳','难民教会','南方流亡来的改革宗信徒信仰坚定、记忆着逼迫，是反抗辩派的主力；他们视抗辩派为对殉道者信仰的背离。'),
('📚','人文主义与大学','伊拉斯谟的人文主义传统与莱顿大学的学术风气，使神学争论从大学讲堂迅速扩散到市政厅与普通市民。'),
('⛪','教会与国家','抗辩派倾向由政府主导教会事务（伊拉斯图主义）；反抗辩派主张教会由自己的会议治理——这一张力也体现在《多特教会规章》中。')]
b+=sec('culture','🏙️','文化区域特征：黄金时代前夜','<div class="grid g3">'+''.join(f'<div class="glass card rv"><h3 style="margin-top:0" data-toc="{t}">{i} {t}</h3><p>{d}</p></div>' for i,t,d in CU)+'</div>')

b+=sec('langpress','🔤','会场的声音：语言、印刷、礼仪',
  table(['层面','现场如何运作','为何要紧'],[
    ['语言','正式记录与辩论多用拉丁文；牧养与宣读面向荷兰会众。','英、德、瑞士代表能在同一张桌上辩论，使多特成为改革宗世界的共同裁决。'],
    ['印刷','莱顿与阿姆斯特丹的印刷所把神学争论变成市民可买的小册子；信经随后公开刊行。','大会的权威不只来自投票，也来自==可被公开核对的白纸黑字==。'],
    ['礼仪与会场','议事在容纳各国代表与政治列席的射手公会大厅；1619-05-06 在大教堂公开宣读。','==议事在厅，宣告在堂==：工作台与讲台各司其职。'],
    ['译本','大会决议重译《国家译本》（Statenvertaling），1637 年出版。','把多特的神学判定放到百姓能读的圣经里长期生效。'],
  ])+call('core','记住这一句','多特的力量在于：==用共同的语言辩论，用公开的印刷裁决，用教堂的宣读交给教会==。')
)

# people (8 cards: added Grotius and Uyttenbogaert)
PE=[('img/arminius.jpg','雅各·阿米念','Jacobus Arminius，1559/60–1609','莱顿神学教授。主张拣选以预见的信心为条件、恩典可被抗拒。他去世后，跟随者提出《抗辩书》。'),
('img/oldenbarnevelt.jpg','约翰·范·奥尔登巴内费尔特','Johan van Oldenbarnevelt，1547–1619','荷兰省大议长，共和国的政治设计师。支持省权与对抗辩派的宽容，1619年被以叛国罪处决。'),
(None,'弗朗西斯·戈马鲁斯','Franciscus Gomarus，1563–1641','莱顿教授，阿米念的主要论敌，坚定的“堕落前预定论”者；多特大会代表。'),
(None,'莫里斯亲王','Maurits van Oranje，1567–1625','奥兰治的威廉之子，联省执政、军事统帅；1617年后支持反抗辩派，促成全国大会。'),
(None,'约翰内斯·博格曼','Johannes Bogerman，1576–1637','弗里斯兰牧师，多特大会主席；后参与国家译本旧约翻译。'),
(None,'西门·埃皮斯科皮乌斯','Simon Episcopius，1583–1643','抗辩派代表团领袖，《抗辩派信仰告白》（1621）起草者，后任抗辩派神学院首任院长。'),
(None,'胡果·格劳秀斯','Hugo Grotius，1583–1645','鹿特丹首席法律顾问、国际法先驱。支持省权与奥尔登巴内费尔特，1618年被捕判终身监禁，1621年藏身书箱从卢夫斯泰因城堡越狱流亡法国。'),
(None,'约翰内斯·乌滕博加特','Johannes Uyttenbogaert，1557–1644','海牙宫廷牧师、阿米念密友与抗辩派主要组织者，1610年《抗辩书》五条的实际起草人，主张国家对教会拥有最高管辖权。')]
pe=''.join(f'<div class="glass card rv person">{f"<img src=\"{im}\" alt=\"{n}\" loading=\"lazy\" decoding=\"async\" width=\"78\" height=\"98\">" if im else "<div class=\"p-ava\">👤</div>"}<div><b>{n}</b><div class="muted" style="font-size:.8rem">{e}</div><p style="margin:.3em 0 0">{d}</p></div></div>' for im,n,e,d in PE)
b+=sec('people','👥','人物群像（8 位关键人物）',f'<div class="grid g2">{pe}</div>')

b+=sec('gallery','🖼️','历史图像','<div class="grid g3">'+''.join(f'<figure class="glass rv"><img src="{s}" alt="{c}" loading="lazy" decoding="async" width="600" height="420" style="border-radius:12px;width:100%;height:auto"><figcaption>{c}</figcaption></figure>' for s,c in [('img/synod.jpg','多特大会（17世纪版画，公有领域，Wikimedia Commons）'),('img/engraving.jpg','多特大会会场版画（17世纪荷兰，公有领域，Wikimedia Commons）'),('img/grotekerk.jpg','多特雷赫特大教堂 Grote Kerk（Wikimedia Commons，CC BY-SA 3.0 NL）')])+'</div>')
b+='<nav class="pager"><a class="glass" href="index.html"><small>上一页</small>⬅ 总览</a><a class="glass r" href="maps.html"><small>下一页</small>🌍 地图册 ➡</a></nav>'
open('../history.html','w').write(page('history.html','历史·地理·文化',b,map_=True,notes=[
    call('note','历史与传承文献来源','时间线、会场程序之争及 1619–今日传承史料综合参考：W. Robert Godfrey, <i>Saving the Reformation: The Pastoral Theology of the Canons of Dort</i> (2019)；Donald Sinnema et al. (eds.), <i>Acta et Documenta Synodi Nationalis Dordrechtanae (1618–1619)</i>；Aza Goudriaan & Fred van Lieburg (eds.), <i>Revisiting the Synod of Dordt (1618–1619)</i> (Brill, 2011)；以及 Canadian Reformed Churches (canrc.org) 与 ccifellowship.org《敬拜手册》之《多特教会规章》《签署书》。'),
    call('note','图像来源','本页人物与会场图像取自 Wikimedia Commons 公有领域或标注的授权（见图注）。示意图为教学示意，不是测量图。'),
]))
print('history ok')
