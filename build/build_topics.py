# -*- coding: utf-8 -*-
import html as H
from common import page, sec, call, mk, load, clean_html
from memory_maps import icon_memory_map

dort = load('dort')
bc = load('belgic')
hc = load('heidelberg')

def d_orig(idx, label):
    x = dort[idx]
    return f'<details class="cmp-ex glass"><summary><span class="cmp-ex-t">📜 {label} · {H.escape(x["title"])}</span><span class="tiny muted">展开 CCI 逐字原文</span></summary><div class="orig" style="margin-top:10px">{clean_html(x["html"])}</div></details>'

def hc_orig(i, j, label):
    qa = hc[i]['qa'][j]
    return f'<details class="cmp-ex glass"><summary><span class="cmp-ex-t">📗 {label}</span><span class="tiny muted">展开 CCI 逐字原文</span></summary><div class="orig" style="margin-top:10px"><p><strong>{clean_html(qa["q"])}</strong></p>{clean_html(qa["a"])}</div></details>'

def bc_orig(idx, label):
    x = bc[idx]
    return f'<details class="cmp-ex glass"><summary><span class="cmp-ex-t">📘 {label} · {H.escape(x["title"])}</span><span class="tiny muted">展开 CCI 逐字原文</span></summary><div class="orig" style="margin-top:10px">{clean_html(x["html"])}</div></details>'

b = f'''<section class="hero rv">
  <div class="chips"><span class="chip">🔎 专题研读</span><span class="chip">🌍 普世宣教</span><span class="chip">👶 圣约儿女</span><span class="chip">🛡️ 牧养确据</span></div>
  <h1>多特专题研读</h1>
  <p class="lead">{mk('《多特信经》绝不是冷冰冰的学院推论，而是充满宣教热忱与牧养温度的教会认信。本页聚焦三个最常被追问的实践专题：**普世福音呼召与宣教**、**圣约儿女与婴孩得救**、**牧养确据与防备双重极端**，每项均直引 CCI 逐字原文与圣经根据。')}</p>
  <div class="chips" style="margin-top:14px">
    <a class="chip" href="#mission">📣 普世呼召与宣教</a>
    <a class="chip" href="#covenant-kids">👶 圣约儿女与 I.17</a>
    <a class="chip" href="#pastoral-assurance">🛡️ 确据与双重极端</a>
  </div>
</section>'''

b += icon_memory_map(
    'topics',
    '多特三大专题知识地图（9 大核心锚点）',
    '从宣教热忱、圣约安慰到牧养平衡，一屏把握多特信经的实践脉络',
    [
        {'n':'01','ico':'📣','lab':'普世诚恳的福音宣告','kw':'II.5 不分民族，向万民宣告悔改与信靠','href':'#m-call','cat':'mis'},
        {'n':'02','ico':'🔥','lab':'预定论是宣教的保障','kw':'徒18:9-10 这城里我有许多百姓','href':'#m-engine','cat':'mis'},
        {'n':'03','ico':'⚓','lab':'改革宗宣教历史见证','kw':'荷兰东印度宣教、多特神学院、爱德华兹、克里','href':'#m-hist','cat':'mis'},
        {'n':'04','ico':'👶','lab':'信徒夭折婴孩的安慰','kw':'I.17 敬虔父母不必怀疑其蒙拣选与得救','href':'#ck-dort','cat':'cov'},
        {'n':'05','ico':'🤝','lab':'恩典之约的圣经根基','kw':'创17:7 徒2:39 林前7:14 应许给你们和儿女','href':'#ck-bib','cat':'cov'},
        {'n':'06','ico':'🧭','lab':'圣约儿女的牧养边界','kw':'不陷绝望，也不混淆为洗礼自动重生','href':'#ck-bound','cat':'cov'},
        {'n':'07','ico':'✨','lab':'确据的三重稳固根基','kw':'V.10 圣经应许 + 圣灵同证 + 敬虔果子','href':'#pa-roots','cat':'ass'},
        {'n':'08','ico':'⚖️','lab':'防备傲慢与绝望两极','kw':'V.12-13 既防反律放纵，也防焦虑绝望','href':'#pa-poles','cat':'ass'},
        {'n':'09','ico':'🌱','lab':'蒙恩之道保守圣徒','kw':'V.14 圣道、圣礼、劝勉与警戒是神的管道','href':'#pa-means','cat':'ass'},
    ],
    [
        ('mis','📣','普世宣教','#2563eb'),
        ('cov','👶','圣约儿女','#059669'),
        ('ass','🛡️','牧养确据','#7c3aed'),
    ]
)

# ================= Topic 1: Universal Gospel Call & Missions =================
b += sec('mission', '📣', '福音的普世呼召与宣教热忱', f'''
<p>{mk('最常见也最顽固的误解是：“如果神已经拣选了得救的人，传福音岂不多余？”多特大会在 **II.5**、**III/IV.8-9** 与 **V.14** 正面粉碎了这种宿命论——**神的隐秘定旨绝不削弱祂显明的宣教吩咐，反而是宣教必然结出果子的唯一保障**（申29:29；徒13:48；提后2:10）。')}</p>

<div class="grid g2" id="m-call">
  <div class="glass rv">
    <h3>普世且诚恳的福音宣告</h3>
    <p>{mk('福音的应许必须**毫无区别、不分民族、满怀热忱**地向万民宣讲（太28:18-20；可16:15）。神藉着福音发出的是完全诚恳的呼召：凡悔改信靠被钉十字架之基督的人，绝不致灭亡，反得永生（约3:16；罗10:14-17）。')}</p>
  </div>
  <div class="glass rv" id="m-engine">
    <h3>为什么预定论点燃而非熄灭宣教</h3>
    <p>{mk('如果救恩取决于死在罪中的人自己“决定回转”，面对铁石心肠的世代，宣教士只能陷入绝望或诉诸操纵。正因为神主权拣选并藉圣灵重生选民，主才对哥林多城里惧怕的保罗说：“不要怕，只管讲……因为在这城里我有许多的百姓”（徒18:9-10）。')}</p>
  </div>
</div>

<div class="tbl-wrap" style="margin-top:14px"><table>
  <thead><tr><th>维度</th><th>宿命论误解</th><th>多特信经的圣经立场</th></tr></thead>
  <tbody>
    <tr><td><b>行动准则</b></td><td>企图先查明谁是选民再传福音</td><td>{mk('按神显明的命令向**一切人**传扬（申29:29；II.5）')}</td></tr>
    <tr><td><b>呼召诚意</b></td><td>认为神对外在呼召并不诚恳</td><td>{mk('神藉福音**诚恳地**呼召凡听见的人（III/IV.8）')}</td></tr>
    <tr><td><b>不信归责</b></td><td>把人不信归咎于神未拣选</td><td>{mk('拒绝福音的罪责完全在人自己（III/IV.9）')}</td></tr>
    <tr><td><b>神所用的方法</b></td><td>以为神绕过传道直接拯救</td><td>{mk('神定意藉着**听道、宣讲、劝勉**施行重生与保守（罗10:17；III/IV.17；V.14）')}</td></tr>
  </tbody>
</table></div>

<div class="glass rv" id="m-hist" style="margin-top:14px">
  <h3>历史见证：多特传统与普世宣教</h3>
  <p>{mk('多特大会本身就在第 18 届会议专门讨论东印度群岛（今印尼与台湾）的跨文化宣教与本土洗礼牧养；随后莱顿设立宣教神学院（Seminarium Indicum, 1622），差派牧师将福音与《海德堡要理问答》带到亚洲。此后持守多特恩典教义的**约拿单·爱德华兹**、**大卫·布雷纳德**与近代宣教之父**威廉·克里**，正是以神主权必成其工的信心踏上宣教禾场。')}</p>
</div>

<div style="margin-top:12px">
  {d_orig(26, '多特信经 第二项 第五条')}
  {d_orig(40, '多特信经 第三四项 第八条')}
  {d_orig(41, '多特信经 第三四项 第九条')}
</div>
''')

# ================= Topic 2: Covenant Children & Infant Salvation (I.17) =================
b += sec('covenant-kids', '👶', '圣约儿女与婴孩得救（I.17）', f'''
<p>{mk('17 世纪婴幼儿夭折率极高，抗辩派常指控改革宗的拣选论“冷酷无情、让丧子父母陷入绝望”。多特大会在第一项压轴处专门写下 **I.17**，以圣约神学的温暖回应每一位流泪的敬虔父母。')}</p>

<div class="grid g3" id="ck-dort">
  <div class="glass rv">
    <h3>核心安慰</h3>
    <p>{mk('既然我们当照神的话语判断神的旨意，而圣经明证信徒的儿女乃**因恩典之约而成为圣洁**（林前7:14），敬虔的父母就不应当怀疑他们那在婴幼期便被神召回的儿女的蒙拣选与得救（I.17）。')}</p>
  </div>
  <div class="glass rv" id="ck-bib">
    <h3>圣约圣经根基</h3>
    <p>{mk('神向亚伯拉罕立约说：“我要与你并你世世代代的后裔坚立我的约，作永远的约，是要作你和你后裔的上帝”（创17:7）。五旬节彼得重申：“这应许是给你们和你们的儿女”（徒2:39；参诗103:17-18；路18:15-16）。')}</p>
  </div>
  <div class="glass rv" id="ck-bound">
    <h3>精确的牧养边界</h3>
    <p>{mk('I.17 既带来真实安慰，也保持圣经的节制：**① 依据是神的恩典之约与基督宝血**，而非婴孩“无原罪”；**② 明确针对“敬虔父母在婴幼期夭折的儿女”**，不越过圣经对圣约之外的隐秘之事作武断宣告；**③ 不等于洗礼自动重生**。')}</p>
  </div>
</div>

{call('note','三项联合信条的彼此呼应', mk('**比利时信条第 34 条**阐明基督的宝血洁净信徒儿女犹如洁净成人；**海德堡要理问答第 74 问**宣告婴孩与父母同属神的圣约与教会；**多特信经 I.17** 则将这一圣约应许化为丧子父母最切实的牧养安慰。'))}

<div style="margin-top:12px">
  {d_orig(18, '多特信经 第一项 第十七条')}
  {bc_orig(34, '比利时信条 第三十四条')}
  {hc_orig(34, 2, '海德堡要理问答 第 74 问')}
</div>
''')

# ================= Topic 3: Pastoral Assurance & Steering Between Two Extremes =================
b += sec('pastoral-assurance', '🛡️', '牧养确据、灵命争战与防备双重极端', f'''
<p>{mk('第五项教义（圣徒蒙保守）常被误读为“一次得救、随便犯罪”的放纵执照，或被反面推向“时刻恐惧失落救恩”的焦灼。多特大会在 **V.9-15** 展现出极高的牧养智慧：**真确据不是骄傲的温床，而是谦卑、警醒与喜乐顺服的泉源**（罗8:15-16；腓2:12-13；彼后1:10；犹24-25）。')}</p>

<div class="glass rv" id="pa-roots">
  <h3>救恩确据的三重稳固根基（V.10）</h3>
  <div class="grid g3" style="margin-top:10px">
    <div class="call note"><b>① 客观根基：神的应许</b><br>{mk('源于对基督里丰富应许的信心——神在圣经中为我们的安慰启示了永不改变的恩约（罗8:38-39；来6:17-18）。')}</div>
    <div class="call note"><b>② 内在见证：圣灵同证</b><br>{mk('圣灵与我们的心同证我们是神的儿女，是基业的凭据（罗8:16；弗1:13-14）。')}</div>
    <div class="call note"><b>③ 生活印证：敬虔果子</b><br>{mk('源于对无亏的良心与善行的认真圣洁的渴慕（约一3:19-24；彼后1:5-10）。')}</div>
  </div>
</div>

<div class="tbl-wrap" id="pa-poles" style="margin-top:14px"><table>
  <thead><tr><th>维度</th><th>极端一：傲慢放纵（反律主义）</th><th>多特牧养正道（V.9-15）</th><th>极端二：焦虑绝望（阿米念/病态内省）</th></tr></thead>
  <tbody>
    <tr><td><b>如何看待保守</b></td><td>把保守当作犯罪不受管教的借口</td><td>{mk('确据生发**谦卑、敬畏、感恩与恒切祷告**（V.12-13）')}</td><td>认为救恩随时会因软弱而彻底失落</td></tr>
    <tr><td><b>面对试探跌倒</b></td><td>轻看罪恶，不痛悔也不回转</td><td>{mk('真信徒可能严重跌倒、良心受伤，但神必藉圣道与管教**再赐悔改**（V.4-7）')}</td><td>一跌倒就认定自己从未重生或已遭弃绝</td></tr>
    <tr><td><b>如何看待蒙恩之道</b></td><td>轻忽讲道、圣礼与教会劝戒</td><td>{mk('神正是藉**圣道宣讲、圣礼、劝勉、应许与警戒**保守圣徒（V.14）')}</td><td>把蒙恩之道当成靠行为赚取或保住救恩的功德</td></tr>
    <tr><td><b>灵命争战中的眼光</b></td><td>只看口头认信，不看圣洁果子</td><td>{mk('在软弱与疑惑中**再次仰望基督与应许**，不陷于无止境的自我挖掘（V.11）')}</td><td>只盯住自己残余的败坏，看不到基督完全的救赎</td></tr>
  </tbody>
</table></div>

<div class="glass rv" id="pa-means" style="margin-top:14px">
  <h3>蒙恩之道：神保守圣徒的真实管道（V.14）</h3>
  <p>{mk('多特信经用一句话化解了“神主权保守”与“人当警醒持守”之间的张力：神既定意**藉着听福音**开始在我们里面的恩工，也同样定意**藉着听道、读经、默想、劝勉、警戒、应许以及圣礼的施行**来保守、继续并成全这工。圣经里的警戒（如来6:4-6；林前10:12）不是用来推翻应许的，而是天父用来唤醒儿女、使他们紧紧抓住基督的真实工具。')}</p>
</div>

<div style="margin-top:12px">
  {d_orig(60, '多特信经 第五项 第九条')}
  {d_orig(63, '多特信经 第五项 第十二条')}
  {d_orig(64, '多特信经 第五项 第十三条')}
  {d_orig(65, '多特信经 第五项 第十四条')}
</div>
''')

b += '<nav class="pager"><a class="glass" href="head5.html"><small>上一页</small>⬅ 🛡️ 第五项 · 圣徒蒙保守</a><a class="glass r" href="compare.html"><small>下一页</small>⚖️ 三项联合信条对比 ➡</a></nav>'

notes = [
    '<p>本页所有《多特信经》《比利时信条》《海德堡要理问答》原文区块均直接提取自 ccifellowship.org《敬拜手册》逐字原文。</p>',
    '<p>历史宣教史实参考：多特大会第 18 届会议记录（Acta Synodi Nationalis, 1618）与莱顿印地神学院（Seminarium Indicum, 1622–1632）档案研究。</p>',
]
open('../topics.html', 'w', encoding='utf-8').write(
    page('topics.html', '多特专题研读', b, desc='多特信经三大专题：普世福音呼召与宣教、圣约儿女与婴孩得救 I.17、牧养确据与防备双重极端', notes=notes)
)
print('topics ok')
