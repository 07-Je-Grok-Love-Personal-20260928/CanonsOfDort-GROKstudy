# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS
O=['h1','h2','h34','h5']
b=f'''<div class="hero rv"><img class="hero-img" src="img/synod.jpg" alt="">
<div class="chips"><span class="chip">🇳🇱 多特雷赫特 Dordrecht</span><span class="chip">📅 1618.11.13 – 1619.5.29</span><span class="chip">🏷️ {VERSION} · {DATE}</span></div>
<h1>多特信经<br><span style="font-size:.5em;opacity:.9">Canons of Dort · 反对抗辩派的五大点</span></h1>
<p class="sub">一场国际改革宗大会，回应一个问题：<b class="em-gold">救恩从头到尾是谁的工作？</b> —— 答案贯穿五项教义：<b>父拣选、子救赎、圣灵重生、三一神保守</b>，一切荣耀归神。</p>
<div class="chips"><a class="btn on" href="#bigpicture">🔭 从整本圣经开始</a><a class="btn" href="history.html">🗺️ 历史与地图</a><a class="btn" href="head1.html">📜 逐条精读</a><a class="btn" href="memory.html">🧠 记忆训练</a></div></div>'''
# stats
b+='<div class="grid g5" style="margin-top:18px">'+''.join(f'<div class="glass card rv center"><div class="stat" data-count="{n}">0</div><div class="muted">{t}</div></div>' for n,t in [(5,'项教义（4部分）'),(59,'条正面陈述'),(34,'条错谬反驳'),(154,'场正式会议（约）'),(27,'位外国代表')])+'</div>'
b+=call('note','🧭 本站结构','《多特信经》按<b>五项教义</b>编排：第一项（拣选与弃绝）18条、第二项（基督的死与救赎）9条、第三四项（人的败坏与归正）17条、第五项（圣徒的持守）15条；每项之后附“错谬反驳”。本站先从<b>整本圣经与圣约神学</b>看全局，再看<b>历史、地理与文化</b>，然后<b>逐条精读</b>，最后做<b>三项联合信条对比</b>与<b>背诵训练</b>。')
# five heads cards
cards=''.join(f'''<a class="glass card headcard rv" style="--c:{HEADS[k]['color']}" href="{HEADS[k]['slug']}.html"><div class="big" style="color:{HEADS[k]['color']}">{HEADS[k]['tulip']}</div><div><span class="tag" style="--c:{HEADS[k]['color']}">{HEADS[k]['no']}</span></div><h3 style="margin:.4em 0">{HEADS[k]['icon']} {HEADS[k]['short']}</h3><p class="muted" style="margin:0">{HEADS[k]['q']}</p></a>''' for k in O)
b+=sec('heads','🌷','五项教义一览',f'<div class="grid g4">{cards}</div>')
# big picture
bp=f'''<div class="grid g2">
<div class="glass rv"><h3 id="bp-story" data-toc="救赎历史主线">📖 救赎历史主线：创造—堕落—救赎—成全</h3>
<p>多特信经不是一套抽象的“命运论”，而是把整本圣经的救赎故事浓缩为五个问题：</p>
<ul class="tight"><li><b class="em-red">永恒中</b>：神在创立世界以前，在基督里拣选（弗1:4）→ <b>第一项</b></li>
<li><b class="em-gold">历史中心</b>：基督在十字架上为他的羊舍命，坚立新约（约10:11；路22:20）→ <b>第二项</b></li>
<li><b class="em-vio">人心中</b>：亚当里的死人，被圣灵藉道重生（弗2:1-5；结36:26）→ <b>第三、四项</b></li>
<li><b class="em-green">一生到永远</b>：神必成全他所开始的善工（腓1:6）→ <b>第五项</b></li></ul>
{call('bib','📖 一节经文串起全书','“预先所定下的人又召他们来；所召来的人又称他们为义；所称为义的人又叫他们得荣耀。”（罗8:30）—— 这就是信经所说的“救恩的金链”。')}</div>
<div class="glass rv"><h3 id="bp-trinity" data-toc="三一神的救恩之工">✨ 三一神的救恩之工</h3>
{mm('flowchart LR\n  F["🙏 圣父<br/>拣选 · 定旨"] -->|"赐给子"| S["✝️ 圣子<br/>救赎 · 代求"]\n  S -->|"差遣"| H["🕊️ 圣灵<br/>重生 · 印记"]\n  H -->|"保守到底"| G["👑 荣耀归神"]\n  F -.-> G\n  style F fill:#e11d48,color:#fff\n  style S fill:#f59e0b,color:#111\n  style H fill:#7c3aed,color:#fff\n  style G fill:#059669,color:#fff')}
<p>五项教义是一个整体：父所拣选的（I），正是子所救赎的（II），也正是圣灵所重生的（III/IV），并且三一神保守他们到底（V）。拆掉其中任何一环，金链就断了。</p></div></div>'''
b+=sec('bigpicture','🔭','先从整本圣经看：跳出框架，看见全局',bp)
# chain animation
b+='<div class="glass rv" style="margin:16px 0"><h3 id="chain" data-toc="救恩金链（动画）" class="center">⛓️ 救恩的金链（罗马书8:29-30）</h3><div class="chain"><span class="ring">预知</span><span class="arr">➜</span><span class="ring">预定</span><span class="arr">➜</span><span class="ring">呼召</span><span class="arr">➜</span><span class="ring">称义</span><span class="arr">➜</span><span class="ring">得荣耀</span></div><p class="center muted">每一环都由神完成，没有一环由人“补上”—— 第一项错谬反驳第2条：错谬“使救恩的金链被人为扯断”。</p></div>'
# covenant theology
cov=f'''<div class="grid g3">
<div class="glass card rv">{call('cov','🕰️ 救赎之约（永恒）','父、子、圣灵之间关于救赎的永恒定旨：父将选民赐给子（约6:37-39；17:2,6），子甘愿作中保。对应<b>第一项第7条</b>：神“指派基督作所有选民的中保与元首”。')}</div>
<div class="glass card rv">{call('hard','🌳 行为之约（伊甸园）','亚当作为人类的盟约元首，因不顺服而堕落，全人类在他里面犯罪（罗5:12-19）。对应<b>第一项第1条</b>与<b>第三四项第1-3条</b>：败坏传给后裔。')}</div>
<div class="glass card rv">{call('app','🩸 恩典之约（历史）','从创3:15“女人的后裔”，经挪亚、亚伯拉罕、摩西、大卫，到新约在基督的血里成全（耶31:31-34；路22:20）。对应<b>第二项第8条</b>“坚立新约”、<b>第一项第17条</b>信徒儿女与父母共同承受恩典之约。')}</div></div>
{mm('flowchart LR\n  P["救赎之约<br/>永恒"] --> W["行为之约<br/>亚当失败"]\n  W --> G1["恩典之约应许<br/>创3:15"]\n  G1 --> N["挪亚之约<br/>保存"]\n  N --> A["亚伯拉罕之约<br/>作你和你后裔的神"]\n  A --> M["摩西之约<br/>律法显明罪"]\n  M --> D["大卫之约<br/>永远的王"]\n  D --> X["新约<br/>基督的血"]\n  X --> C["新天新地<br/>启21:3"]\n  style P fill:#0ea5e9,color:#fff\n  style W fill:#475569,color:#fff\n  style X fill:#f59e0b,color:#111\n  style C fill:#059669,color:#fff')}
{call('key','🎯 圣约视角的关键洞见','抗辩派把恩典之约变成“新的条件之约”：神降低标准，以“信心这一行为”代替完全的顺服（见第二项错谬反驳第4条）。多特会议坚持：恩典之约的一切条件——包括信心本身——都是神在基督里白白赐下、并由圣灵确实施行的。约的确定性在于<b>神的信实</b>，而不是人的表现。')}'''
b+=sec('covenant','🤝','圣约神学：五项教义的骨架',cov)
# TULIP vs Remonstrance
b+=sec('tulip','🌷','TULIP 与抗辩派五点对照',
'<div class="tulip-row rv">'+''.join(f'<div class="petal" style="--c:{c}"><div class="L">{l}</div><b>{zh}</b><div class="muted" style="font-size:.8rem">{en}</div></div>' for l,zh,en,c in [('T','全然败坏','Total Depravity','#7c3aed'),('U','无条件拣选','Unconditional Election','#e11d48'),('L','特定救赎','Limited Atonement','#f59e0b'),('I','不可抗拒的恩典','Irresistible Grace','#a78bfa'),('P','圣徒蒙保守','Perseverance','#059669')])+'</div>'+
call('hard','⚠️ 难点提醒','TULIP 这个英文缩写不是多特会议所用的，而是很晚才在英语世界流行的记忆法；顺序也与信经不同（信经次序是 U-L-T-I-P）。“Limited / Irresistible” 容易引起误解，改革宗学者多用“特定的/确定的救赎”（particular/definite atonement）、“有效的恩典”（efficacious grace）、“圣徒蒙保守”（preservation）。')+
table(['信经次序','抗辩派《抗辩书》（1610）','多特信经（1619）','关键经文','一句话'],[
['第一项',HEADS['h1']['rem'],'<b class="em-red">无条件拣选</b>：拣选出于神的美意，信心是拣选的果子','弗1:4-6；罗9:11-16','“使我们信”非“因我们信”'],
['第二项',HEADS['h2']['rem'],'<b class="em-gold">特定救赎</b>：价值无限、意图特定、果效确实','约10:11,15；弗5:25','十字架确实拯救'],
['第三、四项',HEADS['h34']['rem'],'<b class="em-vio">全然败坏 + 有效恩典</b>：人不能也不愿，神更新意志','弗2:1-5；结36:26','病有多重，药就多强'],
['第五项',HEADS['h5']['rem'],'<b class="em-green">圣徒蒙保守</b>：三一神保守真信徒到底','约10:28；腓1:6','神抓紧我']]))
# mind map
b+=sec('mindmap','🧠','思维导图：一张图记住多特信经',mm('''mindmap
  root((多特信经 1619))
    第一项 拣选
      全人类当受永死
      在基督里拣选
      不因预见的信心
      确信蒙拣选
      弃绝与赞美
    第二项 基督的死
      神的公义要求补赎
      价值无限
      福音普世宣告
      果效临到选民
      坚立新约
    第三四项 败坏与归正
      全然败坏 不能也不愿
      余光与律法不足
      福音诚挚呼召
      圣灵有效重生
      意志被更新
      神使用方法
    第五项 持守
      仍有罪性
      可能大跌倒
      神必使之悔改
      三一神保守
      确据促进敬虔
    错谬反驳
      9 + 7 + 9 + 9 = 34条'''))
# perspectives
per=[('🏛️','历史政治视角','多特会议是联省共和国在“十二年停战”期间的一次国家级宗教与政治危机的解决：教会自主 vs 国家（省议会）主导教会；联省团结 vs 各省主权。'),
('📚','教义神学视角','核心是“恩典的主权”：救恩的决定性原因在神还是在人？多特延续奥古斯丁—加尔文—比利时信条的传统，反对半伯拉纠主义的复兴。'),
('🤝','圣约神学视角','把救恩放在三一神的约中：救赎之约（永恒）→ 恩典之约（历史）→ 新约在基督里成全；约的确定性在于神的信实。'),
('💒','教会牧养视角','信经大量牧养条款：如何教导拣选（I.14）、安慰怕被弃绝的人（I.16）、丧子父母（I.17）、跌倒的信徒（V.7）、确据（V.9-13）。'),
('🌍','宣教视角','福音必须向万民诚恳宣告（II.5；III/IV.8）。拣选是宣教必有果效的保证，而不是宣教的拦阻。'),
('🇨🇳','中国教会处境','“福音临到某民族是出于神的美意”（III/IV.7）——这让中国信徒谦卑感恩，也拒绝“成功神学”和“决志主义”，回到讲道、圣礼与教会生活这些蒙恩之道。')]
b+=sec('angles','🎭','多角度解读','<div class="grid g3">'+''.join(f'<div class="glass card rv"><h3 style="margin-top:0">{i} {t}</h3><p>{d}</p></div>' for i,t,d in per)+'</div>')
# misconceptions
mis=[('“预定论使人宿命、消极。”','信经说：确信蒙拣选使人更谦卑、更爱神、更圣洁（I.13）；神使用方法（III/IV.17；V.14）。'),
('“特定救赎就不能向所有人传福音。”','信经明说福音应向万民无分别地宣告（II.5），基督之死足以拯救全世界（II.3）。'),
('“不可抗拒的恩典把人变成机器人。”','神不把人当木头石头，而是更新意志，真正的自由由此开始（III/IV.16）。'),
('“圣徒蒙保守，就可以随便犯罪。”','真信徒也可能大跌倒，并会付出沉重代价（V.4-5），确据反而是敬虔的动力（V.12-13）。'),
('“神是罪的创始者。”','信经明确否认：不信的原因与罪责在人（I.5；II.6；III/IV.9），会议结语也特别驳斥此种诬告。')]
b+=sec('myths','🚫','常见误解与澄清（难点突破）',table(['常见误解','信经的回答'],[(f'<span class="em-red">✗ {a}</span>',f'<span class="em-green">✓</span> {c}') for a,c in mis]))
b+=call('note','📎 关于“结语”','多特信经英文/拉丁文版在第五项之后还有一段“结语”（Conclusion），驳斥了对改革宗教导的种种诬告，并劝勉信徒以敬虔、谦卑的方式谈论这些教义。ccifellowship.org 与《敬拜手册》中文版未收录该段，因此本站不引用其“原文”，只在此作概要说明。')
b+='<div class="pager"><a class="glass card" href="history.html">🗺️ 下一步：历史 · 故事线 · 地图 ➡</a><a class="glass card" style="text-align:right" href="head1.html">📜 直接开始逐条精读 ➡</a></div>'
open('../index.html','w').write(page('index.html','总览',b,mermaid=True))
print('index ok')
