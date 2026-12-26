# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS
from memory_maps import icon_memory_map
O=['h1','h2','h34','h5']
b=f'''<div class="hero big rv"><div class="hero-glow"></div><img class="hero-img" src="img/synod.jpg" alt="" width="420" height="300" fetchpriority="low" decoding="async">
<div class="chips"><span class="chip">🇳🇱 多特雷赫特 Dordrecht</span><span class="chip">📅 1618.11.13 – 1619.5.29</span><span class="chip">🏷️ {VERSION} · {DATE}</span></div>
<h1><span class="grad">多特信经</span></h1>
<p class="sub">一场国际改革宗大会，只回答一个问题：<strong class="m-core">救恩从头到尾是谁的工作？</strong><br>答案贯穿全书：<b style="color:var(--h1)">父拣选</b> · <b style="color:var(--h2)">子救赎</b> · <b style="color:var(--h34)">灵重生</b> · <b style="color:var(--h5)">三一神保守</b> —— <mark class="m-key">一切荣耀归神</mark>。</p>
<div class="cta"><a class="btn pri" href="#bigpicture">🔭 从整本圣经开始</a><a class="btn" href="history.html">🗺️ 历史与故事</a><a class="btn" href="maps.html">🌍 地图册</a><a class="btn" href="head1.html">📜 逐条精读</a><a class="btn" href="topics.html">🔎 专题研读</a><a class="btn" href="memory.html">🧠 记忆训练</a></div></div>'''
b+='<div class="grid g5 stats">'+''.join(f'<div class="glass stat-c rv"><div class="stat" data-count="{n}">0</div><div class="muted">{t}</div></div>' for n,t in [(5,'项教义（4 部分）'),(59,'条正面陈述'),(34,'条错谬反驳'),(1610,'《抗辩书》'),(1619,'信经签署')])+'</div>'
# heads cards
cards=''.join(f'''<a class="glass headcard rv" style="--c:{HEADS[k]['color']}" href="{HEADS[k]['slug']}.html"><div class="hc-top"><span class="big">{HEADS[k]['tulip']}</span><span class="tag" style="--c:{HEADS[k]['color']}">{HEADS[k]['no']}</span></div><h3>{HEADS[k]['icon']} {HEADS[k]['short']}</h3><p class="muted">{HEADS[k]['q']}</p><div class="hc-who">🙏 {HEADS[k]['who']} · <b>{HEADS[k]['verb']}</b></div></a>''' for k in O)
b+=sec('heads','🌷','五项教义一览',f'<div class="grid g4">{cards}</div>')

# 5-mode icon memory map for index overview
IDX_CATS=[
    ('frame','🔭','圣经与圣约','#0ea5e9'),
    ('dort','🌷','五项教义','#e11d48'),
    ('hist','🗺️','历史与对比','#d97706'),
    ('tool','🧠','原文与工具','#059669'),
]
IDX_ITEMS=[
    {'n':'01','ico':'📖','lab':'救赎历史主线','kw':'创造→堕落→救赎→成全','cat':'frame','color':'#0ea5e9','href':'#bp-story'},
    {'n':'02','ico':'✨','lab':'三一神救恩之工','kw':'父选·子赎·灵召·神守','cat':'frame','color':'#0ea5e9','href':'#bp-trinity'},
    {'n':'03','ico':'🤝','lab':'三大圣约骨架','kw':'救赎·行为·恩典之约','cat':'frame','color':'#0ea5e9','href':'#covenant'},
    {'n':'04','ico':'👑','lab':'第一项：无条件拣选','kw':'18条+9驳斥·先爱后信','cat':'dort','color':'#e11d48','href':'head1.html'},
    {'n':'05','ico':'✝️','lab':'第二项：特定救赎','kw':'9条+7驳斥·确实拯救','cat':'dort','color':'#d97706','href':'head2.html'},
    {'n':'06','ico':'🕊️','lab':'第三四项：败坏与恩典','kw':'17条+9驳斥·换心重生','cat':'dort','color':'#7c3aed','href':'head34.html'},
    {'n':'07','ico':'🛡️','lab':'第五项：圣徒蒙保守','kw':'15条+9驳斥·神抓紧我','cat':'dort','color':'#059669','href':'head5.html'},
    {'n':'08','ico':'📜','lab':'1610 抗辩书五点','kw':'正反对照·驳斥错谬','cat':'dort','color':'#e11d48','href':'#tulip'},
    {'n':'09','ico':'🗺️','lab':'历史故事与地图册','kw':'1559–今·六幕与传承','cat':'hist','color':'#d97706','href':'history.html'},
    {'n':'10','ico':'⚖️','lab':'三项联合信条对比','kw':'告白·教导·辩正原文对照','cat':'hist','color':'#2563eb','href':'compare.html'},
    {'n':'11','ico':'🔎','lab':'三大专题研读','kw':'普世宣教·圣约儿女·牧养确据','cat':'hist','color':'#7c3aed','href':'topics.html'},
    {'n':'12','ico':'🧠','lab':'记忆训练与测验','kw':'59闪卡·分组测验·四周计划','cat':'tool','color':'#059669','href':'memory.html'},
]
b+=sec('idxmap','🗺️','全站五模式图标记忆图',icon_memory_map('index','多特信经全站知识地图（12 核心模块）','一屏掌握全站结构：可切换图标网格 / 主题分类 / 关键词 / 记忆遮盖 / 逻辑脉络',IDX_ITEMS,IDX_CATS))

# big picture: story rail
rail=[('🌅','创造','神按自己形像造人，完全圣洁','III/IV.1','#0ea5e9'),('🍂','堕落','亚当里全人类当受永死','I.1 · III/IV.1-3','#64748b'),('👑','永恒拣选','创世以前在基督里拣选','第一项','#e11d48'),('✝️','十字架','好牧人为羊舍命，坚立新约','第二项','#d97706'),('🕊️','重生','圣灵藉道叫死人复活','第三四项','#7c3aed'),('🛡️','保守','神必成全他的善工','第五项','#059669'),('🌈','成全','新天新地，羔羊的新妇','II.9 · V.15','#f59e0b')]
rl=''.join(f'<div class="st rv" style="--c:{c}"><span class="sti">{i}</span><b>{t}</b><small>{d}</small><em>{r}</em></div>' for i,t,d,r,c in rail)
bp=f'''<div class="glass rv"><h3 class="h3c" id="bp-story" data-toc="救赎历史主线">📖 救赎历史主线：创造 → 堕落 → 救赎 → 成全</h3><div class="rail">{rl}</div>
{call('bib','一节经文串起全书','“预先所定下的人又召他们来；所召来的人又称他们为义；所称为义的人又叫他们得荣耀。”（罗8:30）——这就是**救恩的金链**：每一环都由神完成，没有一环由人“补上”。')}</div>
<div class="grid g2" style="margin-top:16px"><div class="glass rv"><h3 class="h3c" id="bp-trinity" data-toc="三一神的救恩之工">✨ 三一神的救恩之工</h3>
{mm('flowchart LR\n  F["🙏 圣父<br/>拣选 · 定旨"] -->|"赐给子"| S["✝️ 圣子<br/>救赎 · 代求"]\n  S -->|"差遣"| H["🕊️ 圣灵<br/>重生 · 印记"]\n  H -->|"保守到底"| G["👑 荣耀归神"]\n  F -.-> G\n  style F fill:#e11d48,color:#fff,stroke:#e11d48\n  style S fill:#d97706,color:#fff,stroke:#d97706\n  style H fill:#7c3aed,color:#fff,stroke:#7c3aed\n  style G fill:#059669,color:#fff,stroke:#059669')}
<p>父所拣选的（I），正是子所救赎的（II），也正是圣灵所重生的（III/IV），并且三一神保守他们到底（V）。<mark class="m-key">拆掉任何一环，金链就断了。</mark></p></div>
<div class="glass rv"><h3 class="h3c" id="chain" data-toc="救恩的金链">⛓️ 救恩的金链（罗8:29-30）</h3><div class="chain"><span class="ring">预知</span><span class="arr">➜</span><span class="ring">预定</span><span class="arr">➜</span><span class="ring">呼召</span><span class="arr">➜</span><span class="ring">称义</span><span class="arr">➜</span><span class="ring">得荣耀</span></div>
{call('err','易错','“预知”在罗8:29是**“预先所知道的人”**——神预先认识、爱的是**人**，不是预见人的信心（参 I.9）。')}{call('hard','难点','第一项错谬二：把拣选分成多种，会使救恩的金链被人为扯断。')}</div></div>'''
b+=sec('bigpicture','🔭','先从整本圣经看：看见全局',bp)
# covenant
cov=f'''<div class="grid g3">
<div class="glass rv">{call('cov','救赎之约（永恒）','父、子、圣灵之间关于救赎的永恒定旨：父将选民赐给子（约6:37-39；17:2,6），子甘愿作中保。→ **I.7**：神“指派基督作所有选民的中保与元首”。')}</div>
<div class="glass rv">{call('hard','行为之约（伊甸园）','亚当作为人类的盟约元首，因不顺服而堕落，全人类在他里面犯罪（罗5:12-19）。→ **I.1；III/IV.1-3**：败坏传给后裔。')}</div>
<div class="glass rv">{call('app','恩典之约（历史）','从“女人的后裔”（创3:15），经挪亚、亚伯拉罕、摩西、大卫，到新约在基督的血里成全（耶31:31-34；路22:20）。→ **II.8**“坚立新约”；**I.17** 信徒儿女。')}</div></div>
{mm('flowchart LR\n  P["救赎之约<br/>永恒"] --> W["行为之约<br/>亚当失败"]\n  W --> G1["恩典之约应许<br/>创3:15"]\n  G1 --> N["挪亚之约<br/>保存"]\n  N --> A["亚伯拉罕之约<br/>你和你后裔的神"]\n  A --> M["摩西之约<br/>律法显明罪"]\n  M --> D["大卫之约<br/>永远的王"]\n  D --> X["新约<br/>基督的血"]\n  X --> C["新天新地<br/>启21:3"]\n  style P fill:#0ea5e9,color:#fff,stroke:#0ea5e9\n  style W fill:#475569,color:#fff,stroke:#475569\n  style X fill:#d97706,color:#fff,stroke:#d97706\n  style C fill:#059669,color:#fff,stroke:#059669','圣约的历史展开：一个恩典之约，多次施行')}
{call('core','圣约视角的关键洞见','抗辩派把恩典之约变成“新的条件之约”：神降低标准，以==“信心”这一行为==代替完全的顺服（II 错谬四）。多特坚持：恩典之约的一切条件——**包括信心本身**——都是神在基督里白白赐下、由圣灵确实施行的。约的确定性在于==神的信实==，而不在人的表现。')}'''
b+=sec('covenant','🤝','圣约神学：五项教义骨架',cov)
# distribution chart
dist=bars([('👑 第一项',18,'#e11d48','+ 9 驳斥'),('✝️ 第二项',9,'#d97706','+ 7 驳斥'),('🕊️ 第三四项',17,'#7c3aed','+ 9 驳斥'),('🛡️ 第五项',15,'#059669','+ 9 驳斥')],unit=' 条')
b+=sec('dist','📊','篇幅分布：力气花在哪里',f'<div class="grid g2"><div class="glass rv">{dist}</div><div class="glass rv">{call("key","读图","第一项与第三四项最长：争论的焦点是==拣选的根据==与==恩典的能力==。第二项最短，却有全书最长的单条（II.8）。")}{call("hook","数字诀","^^18 · 9 · 17 · 15 = 59^^；驳斥 ^^9 · 7 · 9 · 9 = 34^^")}</div></div>')
# spectrum
SP=[['人的状态','未受损，可自行行善','受伤，需恩典辅助','原罪，人需恩典','有“先行恩典”恢复自由意志','<b>属灵上死了</b>，不能也不愿（III/IV.3）'],
['拣选的根据','无需拣选','预见人的努力/功德','无条件拣选得救；但不教导弃绝定旨','预见的信心与持守','<b>神的美意</b>（I.7,9,10）'],
['基督之死','榜样','为众人，靠圣礼施行','为所有人','为所有人，使救恩成为可能','<b>价值无限，果效特定</b>（II.3,8）'],
['恩典与意志','意志自足','合作（神人协同）','恩典可被抗拒','恩典可被抗拒','<b>有效恩典</b>更新意志（III/IV.11,16）'],
['能否失落','—','可失落，可藉补赎恢复','真信徒可能失落','真信徒可能失落','<b>三一神保守</b>（V.8）']]
b+=sec('spectrum','🌈','多角度：救恩论光谱对照',table(['问题','伯拉纠（5世纪）','半伯拉纠 / 中世纪主流','路德宗（协同信条1577）','抗辩派（1610）','✅ 多特信经（1619）'],SP,cls='spec'))

# 1610 Remonstrance collapsible full text (explicitly labeled non-CCI, Philip Schaff Vol III)
REM_FULL='''<details class="glass rv rem-box" id="rem1610"><summary>📜 展开阅读：1610 年《抗辩书》（Remonstrance）五条全文编译</summary>
<div class="rem-body">
<p class="tiny muted">译文来源：GROKstudy 依据 Philip Schaff《基督教信经汇编》（<i>Creeds of Christendom</i>, Vol. III, pp. 545–549）所录 1610 年豪达《抗辩书》英译本编译为简体中文，供历史对照研读；<b>非</b> ccifellowship.org《敬拜手册》信条原文。</p>
<ol class="rem-list">
<li><b>第一条（有条件的拣选）：</b>神在创立世界以前，按着他在基督耶稣里永恒不变的旨意，决定在基督里、因着基督并藉着基督，从堕落有罪的人类中拯救那些藉着圣灵的恩典相信他儿子耶稣、并且藉着同一恩典在这信心与顺服中持守到底的人；反之，将不信与不悔改的人留在罪与忿怒之下，定他们为与基督无分的罪人（参约3:36）。 <a class="pos-lk" href="head1.html#h1-a7">对照 I.7,9</a> <a class="pos-lk" href="head1.html#rejection">第一项驳斥</a></li>
<li><b>第二条（普遍救赎）：</b>因此，世人的救主耶稣基督为所有的人、为每一个人死了，藉着十字架的死为众人赢得了和好与罪得赦免；然而，除信徒以外，没有任何人实际享有这赦罪之恩（参约3:16；约壹2:2）。 <a class="pos-lk" href="head2.html#h2-a3">对照 II.3,8</a> <a class="pos-lk" href="head2.html#rejection">第二项驳斥</a></li>
<li><b>第三条（人需要恩典）：</b>人自身并不具备得救的信心，也不能凭自由意志的力量成就之；因为人在背道与罪的状态中，无法靠自己思想、立志或行出任何真正良善的事（尤其是得救的信心）。人必须藉着神在基督里赐下的圣灵重生，在悟性、情感、意志与一切能力上得着更新，才能正确地思想、立志并行出真善（参约15:5）。 <a class="pos-lk" href="head34.html#h34-a3">对照 III/IV.1–3</a></li>
<li><b>第四条（恩典可被抗拒）：</b>神的这恩典是一切善的开端、进展与成全；离了这先行、辅助、唤醒、随行并合作的恩典，即使已重生的人也不能思想、立志或行出任何善事，也不能抵挡任何恶的试探；因此人所能思想的一切善行都须归功于神在基督里的恩典。但就这恩典运行的方式而言，它<b>并非不可抗拒</b>；因为圣经提到有许多人抗拒圣灵（参徒7:51等处）。 <a class="pos-lk" href="head34.html#h34-a11">对照 III/IV.11–16</a> <a class="pos-lk" href="head34.html#rejection">第三四项驳斥</a></li>
<li><b>第五条（持守待考／后主张可能失落）：</b>凡藉着真信心与基督联合、从而领受他赐生命之灵的人，都得着充足的力量与撒但、罪、世界及自己的肉体争战并得胜——当然始终藉着圣灵的帮助，基督在一切试探中扶助他们，只要他们准备好争战、渴慕他的帮助且不懒惰，就保守他们不至跌倒。至于这些人是否可能因疏忽离弃在基督里起初的生命、重回现今的邪恶世界、背离所交付他们的圣洁教训、丧失无亏的良心、轻忽恩典，这需要先从圣经作更仔细的查考，我们才能满有确据地教导。（注：1618 年多特大会召开时，抗辩派已明确主张真信徒可能完全并最终失落救恩。） <a class="pos-lk" href="head5.html#h5-a6">对照 V.6–8</a> <a class="pos-lk" href="head5.html#rejection">第五项驳斥</a></li>
</ol></div></details>'''

# TULIP
b+=sec('tulip','🌷','TULIP 与抗辩派五点对照',
'<div class="tulip-row rv">'+''.join(f'<div class="petal" style="--c:{c}"><div class="L">{l}</div><b>{zh}</b><small>{en}</small><em>{w}</em></div>' for l,zh,en,c,w in [('T','全然败坏','Total Depravity','#7c3aed','III/IV'),('U','无条件拣选','Unconditional Election','#e11d48','I'),('L','特定救赎','Limited/Definite Atonement','#d97706','II'),('I','有效恩典','Irresistible/Efficacious Grace','#a855f7','III/IV'),('P','圣徒蒙保守','Perseverance','#059669','V')])+'</div>'+
call('err','TULIP 不是多特的原名','TULIP 是很晚才在英语世界流行的记忆法；信经次序是 ==U-L-T-I-P==。“Limited / Irresistible”易生误解，改革宗学者多用**特定的/确定的救赎**（definite atonement）、**有效的恩典**（efficacious grace）、**圣徒蒙保守**（preservation）。')+
table(['信经次序','抗辩派《抗辩书》（1610）','多特信经（1619）与正反直达','钥匙经文','一句话'],[
['第一项',HEADS['h1']['rem'],'**无条件拣选**：拣选出于神的美意，信心是拣选的果子<div class="tiny"><a class="pos-lk" href="head1.html#h1-a7">正面 I.7,9,10</a> <a class="pos-lk" href="head1.html#rejection">9条驳斥</a></div>','弗1:4-6；罗9:11-16','^^“使我们信”非“因我们信”^^'],
['第二项',HEADS['h2']['rem'],'**特定救赎**：价值无限、意图特定、果效确实<div class="tiny"><a class="pos-lk" href="head2.html#h2-a3">正面 II.3,8</a> <a class="pos-lk" href="head2.html#rejection">7条驳斥</a></div>','约10:11,15；弗5:25','^^十字架确实拯救^^'],
['第三、四项',HEADS['h34']['rem'],'**全然败坏 + 有效恩典**：人不能也不愿，神更新意志<div class="tiny"><a class="pos-lk" href="head34.html#h34-a3">正面 III/IV.3,11,16</a> <a class="pos-lk" href="head34.html#rejection">9条驳斥</a></div>','弗2:1-5；结36:26','^^病有多重，药就多强^^'],
['第五项',HEADS['h5']['rem'],'**圣徒蒙保守**：三一神保守真信徒到底<div class="tiny"><a class="pos-lk" href="head5.html#h5-a8">正面 V.6–10</a> <a class="pos-lk" href="head5.html#rejection">9条驳斥</a></div>','约10:28；腓1:6','^^神抓紧我^^']])+REM_FULL)

b+=sec('mindmap','🧠','思维导图：一张图记住多特',mm('''mindmap
  root((多特信经 1619))
    第一项 拣选
      全人类当受永死
      在基督里拣选
      不因预见的信心
      确信蒙拣选
      弃绝与赞美
    第二项 基督的死
      公义要求补赎
      价值无限
      福音普世宣告
      果效临到选民
      坚立新约
    第三四项 败坏与归正
      不能也不愿
      余光与律法不足
      诚挚的呼召
      圣灵有效重生
      意志被更新
      神使用方法
    第五项 持守
      仍有罪性
      可能大跌倒
      神使之再悔改
      三一神保守
      确据促进敬虔
    错谬反驳
      9+7+9+9=34''','点击图表可放大查看每个分支细节'))
per=[('🏛️','历史政治','联省共和国在“十二年停战”期间的宗教—政治危机：教会自主 vs 省议会主导；联省团结 vs 各省主权。'),
('📚','教义神学','核心是==恩典的主权==：救恩的决定性原因在神还是在人？承接奥古斯丁—加尔文—比利时信条，反对半伯拉纠主义的复兴。'),
('🤝','圣约神学','救赎之约（永恒）→ 恩典之约（历史）→ 新约在基督里成全；约的确定性在于==神的信实==。'),
('💒','教会牧养','大量牧养条款：如何教导拣选（I.14）、安慰怕被弃绝的人（I.16）、丧子父母（I.17）、跌倒的信徒（V.7）、确据（V.9-13）。'),
('🌍','宣教','福音必须向万民诚挚宣告（II.5；III/IV.8）。拣选是宣教==必有果效的保证==，不是拦阻。'),
('🇨🇳','中国教会处境','“福音临到某民族出于神的美意”（III/IV.7）：叫人谦卑感恩，也拒绝成功神学与决志主义，回到讲道、圣礼与教会生活。')]
b+=sec('angles','🎭','多角度解读','<div class="grid g3">'+''.join(f'<div class="glass card rv"><h3 class="h3c">{i} {t}</h3><p>{mk(d)}</p></div>' for i,t,d in per)+'</div>')
mis=[('预定论使人宿命、消极','确信蒙拣选使人更谦卑、更爱神、更圣洁（I.13）；神使用方法（III/IV.17；V.14）。'),
('特定救赎就不能向所有人传福音','福音应向万民不加分别地宣告（II.5），基督之死足以拯救全世界（II.3）。'),
('不可抗拒的恩典把人变成机器','神不把人当木头石头，而是更新意志，真正的自由由此开始（III/IV.16）。'),
('圣徒蒙保守，就可以随便犯罪','真信徒也可能大跌倒并付上沉重代价（V.4-5），确据反而是敬虔的动力（V.12-13）。'),
('神是罪的创始者','信经明确否认：不信的原因与罪责在人（I.5,15；II.6；III/IV.9）。')]
b+=sec('myths','🚫','常见误解与澄清',table(['❌ 常见误解','✅ 信经的回答'],[(f'<span class="m-err">{a}</span>',c) for a,c in mis]))
b+=sec('legend','🏷️','怎样读本站：标记系统',f'<div class="glass rv">{legend_html()}</div>')
b+='<nav class="pager"><a class="glass" href="history.html"><small>下一步</small>🗺️ 历史 · 故事线 · 地图 ➡</a><a class="glass r" href="head1.html"><small>或直接</small>📜 开始逐条精读 ➡</a></nav>'
open('../index.html','w').write(page('index.html','多特信经',b,notes=[
    call('note','全站颜色编码','<b style="color:var(--h1)">■ 第一项（无条件拣选）</b> · <b style="color:var(--h2)">■ 第二项（特定救赎）</b> · <b style="color:var(--h34)">■ 第三四项（败坏与恩典）</b> · <b style="color:var(--h5)">■ 第五项（圣徒蒙保守）</b>。'),
    call('note','光谱说明','此表为教学用的简化概括，各传统内部仍有细微差别；用来看清多特在“恩典的主权”这一点上站在哪里。'),
    call('note','1610《抗辩书》编译说明','本页折叠栏中的《抗辩书》五条译文系 GROKstudy 据 Philip Schaff, <i>The Creeds of Christendom</i>, Vol. III (pp. 545–549) 编译，供历史对照，非 ccifellowship.org 原文。'),
    call('note','关于“结语”','多特信经拉丁文/英文版在第五项之后有一段“结语”（Conclusion），驳斥对改革宗教导的种种诬告，并劝勉以敬虔谦卑的方式谈论这些教义。ccifellowship.org 与《敬拜手册》中文版**未收录**该段，本站因此不引用其“原文”，只作此概要说明。'),
]))
print('index ok')
