# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS, ART
from memory_maps import icon_memory_map
import json,re

dort=load('dort'); byp={x['path'].split('canons-of-dort')[1]:x for x in dort}
cards=[]
for hk in ['h1','h2','h34','h5']:
    h=HEADS[hk]
    for n,e in ART[hk].items():
        t=byp[f'/{h["sec"]}/{n}']['title']
        cards.append({'h':h['no'],'c':h['color'],'f':t,'b':re.sub(r'(\*\*|==|~~|!!|\^\^|%%)','',e['k']),'m':e['m']})

# Grouped quiz: (group, question, options, correct_idx, explanation)
Q=[
# 条文 (11)
('条文','多特信经的正确教义次序是？',['T-U-L-I-P','U-L-T-I-P','L-U-T-I-P','P-I-L-U-T'],1,'信经次序：拣选(U)—救赎(L)—败坏与恩典(T·I)—持守(P)。'),
('条文','第一项第9条说，拣选不是基于什么？',['神的美意','神预见我们会信','基督','神的定旨'],1,'信心是拣选的果子，不是条件。'),
('条文','第一项第17条安慰哪一类人？',['殉道者','早夭信徒儿女的父母','传道人','初信者'],1,'信徒儿女与父母共同承受恩典之约。'),
('条文','第二项第3条肯定基督之死的价值是？',['有限的','只为荷兰人','无限的，足以补赎全世界的罪','不确定的'],2,'“价值无限、意图特定、果效确实”。'),
('条文','第二项哪一条是“特定救赎”的核心条款？',['第1条','第5条','第8条','第9条'],2,'第8条：基督之死的果效临到所有选民。'),
('条文','第三、四项为什么合并？',['篇幅太短','抗辩派第3、4条密切相关：败坏与恩典是一体两面','印刷错误','荷兰议会要求'],1,'病有多重，药就多强。'),
('条文','第三四项第16条的重点是？',['意志被消灭','意志被强迫','意志被更新而非被强迫','意志不需要恩典'],2,'神不把人当作木头石头。'),
('条文','第三四项第8条说，福音的呼召是？',['虚假的','只对选民','诚挚的','可有可无'],2,'“凡蒙福音所召的人，都是蒙了诚挚的呼召”。'),
('条文','第五项举例说明真信徒也可能犯严重的罪，提到了谁？',['摩西和亚伦','大卫和彼得','保罗和巴拿巴','亚伯拉罕和罗得'],1,'第五项第4条。'),
('条文','第五项第10条，确信的来源不包括？',['神的应许','圣灵的见证','追求清洁的良心','圣经以外的个人启示'],3,'确信不来源于圣经以外的“给个人的启示”。'),
('条文','“救恩的金链”出自哪段经文？',['约3:16','罗8:30','弗2:8','诗23'],1,'预定—呼召—称义—得荣耀。'),
# 错谬反驳 (6)
('错谬反驳','多特信经错谬反驳共多少条？',['27','34','37','59'],1,'9+7+9+9=34。'),
('错谬反驳','第一项错谬二被驳斥的核心原因是，它把拣选拆分成多种，结果如何？',['太学术化','人为扯断了罗8:30的救恩金链','与海德堡第1问重复','忽略了洗礼'],1,'拣选出于同一不变之神的单一永恒定旨，不可拆成可撤销与不可撤销。'),
('错谬反驳','第二项错谬四主张神在新约中以“信心这一行为”代替完全守律法，多特为何驳斥？',['信心不重要','它把信心本身变成了变相的称义功德，偏离因基督功德称义','律法已完全废除','与圣礼冲突'],1,'称义的根基唯独是基督完全的顺服与宝血（罗3:24-25）。'),
('错谬反驳','第三四项错谬七把恩典说成“只是温和的劝告”，多特如何回应？',['同意只需劝告','圣经说重生是神超越一切的大能，把石心换成肉心（结36:26；弗1:19）','恩典只在圣餐中有效','只有旧约需要大能'],1,'死在罪中的人不能单靠外在劝告活过来，必须圣灵大能重生。'),
('错谬反驳','第五项错谬五主张“没有特别启示就不能确信今生持守”，多特认为这会带来什么后果？',['使人更谦卑','剥夺信徒安慰，再次引入教皇派的怀疑主义','促进宣教','加强教会惩戒'],1,'确信建基于神的应许、圣灵的见证与清洁良心的果子，无需额外神秘启示。'),
('错谬反驳','第五项错谬八主张“人可以多次重生、多次失落”，多特引用哪一圣经比喻驳斥？',['芥菜种','“不能坏的种子”（彼前1:23）','无花果树','好撒玛利亚人'],1,'真信徒领受的是神不能坏的种子，跌倒后是神领其再次悔改，而非反复重生。'),
# 历史 (6)
('历史','《抗辩书》是哪一年提出的？',['1561','1603','1610','1619'],2,'1610年1月，46位牧师在豪达签署。'),
('历史','多特大会主席是谁？',['戈马鲁斯','博格曼','埃皮斯科皮乌斯','格劳秀斯'],1,'弗里斯兰牧师 Johannes Bogerman。'),
('历史','1610年《抗辩书》五条的实际起草者是谁？',['阿米念本人','乌滕博加特（Uyttenbogaert）','戈马鲁斯','奥尔登巴内费尔特'],1,'阿米念已于1609年去世，由其密友乌滕博加特起草《抗辩书》。'),
('历史','1619年1月14日，抗辩派代表为何被逐出多特大会会场？',['迟到缺席','拒绝服从大会程序，坚持按自己方式先议弃绝教义','不会说拉丁文','西班牙军队逼近'],1,'大会随后依据其已出版著作与书面意见继续审定。'),
('历史','多特大会决议重译的荷兰语圣经叫什么？何年出版？',['莱顿译本（1620）','国家译本 Statenvertaling（1637）','日内瓦译本（1619）','阿姆斯特丹译本（1648）'],1,'1637年在莱顿出版，深刻塑造荷兰教会与语言。'),
('历史','19世纪荷兰先后发起“分离运动（1834）”与“哀悼复兴（1886）”的核心诉求是什么？',['废除三项联合信条','回归三项联合信条与多特教会规章的严格认信订阅','与罗马天主教合并','改采圣公会制度'],1,'面对自由派神学，德科克与亚伯拉罕·凯波尔等重申认信订阅。'),
# 地理 (6)
('地理','多特大会召开于哪座城市？',['莱顿','多特雷赫特','海牙','阿姆斯特丹'],1,'Dordrecht（多特），位于荷兰省南端河网交汇处。'),
('地理','哪国代表被国王禁止出席多特大会，会场为此留出空席？',['英国','瑞士','法国','普法尔茨'],2,'法国代表被路易十三禁止出席；1620年法国教会在阿莱斯自行采纳。'),
('地理','多特大会“议事在厅，宣告在堂”中的两座建筑分别是？',['市政厅与莱顿大学','射手公会大厅（Kloveniersdoelen）与大教堂（Grote Kerk）','海牙宫廷与阿姆斯特丹教堂','卢夫斯泰因城堡与大教堂'],1,'讨论在射手公会大厅，1619年5月6日在大教堂公开宣读。'),
('地理','格劳秀斯在被判终身监禁后，1621年藏身书箱从何处越狱逃亡？',['海牙监狱','卢夫斯泰因城堡（Loevestein）','多特雷赫特','豪达'],1,'随后流亡法国，写下国际法名著。'),
('地理','多特大会得以在八十年战争期间召开，主要借助了哪一历史窗口？',['明斯特和约','十二年停战（1609–1621）','乌得勒支同盟','埃姆登会议'],1,'与西班牙暂时停战，使联省得以召开全国大会。'),
('地理','1628年与1652年，荷兰改革宗教会与三项联合信条分别传至哪两个海外据点？',['印度与日本','北美新阿姆斯特丹（纽约）与南非开普敦','巴西与澳洲','英格兰与苏格兰'],1,'成为北美与南非欧陆改革宗教会的起点。'),
# 三项对比 (6)
('三项对比','三项联合信条中，哪一份是问答体？',['比利时信条','海德堡要理问答','多特信经','亚他那修信经'],1,'海德堡要理问答，129问。'),
('三项对比','比利时信条第几条明确接受三大普世信经？',['第1条','第9条','第16条','第37条'],1,'第九条 论三位一体论的圣经依据。'),
('三项对比','用三个词概括三项联合信条的三种声音，最贴切的是？',['律法·福音·末世','告白（比利时）·教导（海德堡）·辩正（多特）','旧约·新约·教会','牧师·长老·执事'],1,'三份信条互补而非重复：地图·家书·显微镜。'),
('三项对比','关于“拣选”，比利时信条与海德堡要理问答分别在何处论述？',['BC 第1条与 HC 第129问','BC 第16条与 HC 第54问','BC 第37条与 HC 第80问','两者均未提及'],1,'多特第一项正是在 BC 16 与 HC 54 的根基上作精确界定。'),
('三项对比','多特第一项第17条论“信徒的儿女与恩典之约”，与海德堡哪一问直接呼应？',['第1问','第37问','第74问（婴孩受洗）','第127问'],2,'与比利时信条第34条、海德堡第74问共同立足于恩典之约。'),
('三项对比','多特信经与《威斯敏斯特信仰告白》（1646）的关系是？',['彼此矛盾','恩典教义完全一致，分属欧陆改革宗与长老会改革宗两大姊妹传统','多特抄袭威斯敏斯特','威斯敏斯特拒绝多特'],1,'英国代表曾出席多特，威斯敏斯特在神学上与多特一脉相承。'),
]

b='''<div class="hero rv"><div class="hero-glow"></div><h1>🧠 记忆训练营</h1><p class="sub">五模式记忆图 · 口诀 · 59 张闪卡 · 35 题分组测验与错题回顾 · 七天与四周研读计划。</p></div>'''

# 5-mode icon memory map for memory page
M_CATS=[
    ('mn','💡','核心口诀','#e11d48'),
    ('hd','🌷','五项钩子','#d97706'),
    ('dr','🃏','训练工具','#7c3aed'),
    ('pl','🗓️','研读计划','#059669'),
]
M_ITEMS=[
    {'n':'01','ico':'🔤','lab':'中文五字诀','kw':'选 · 赎 · 败 · 召 · 守','cat':'mn','color':'#e11d48','href':'#mnemonic'},
    {'n':'02','ico':'✨','lab':'三一口诀','kw':'父选 · 子赎 · 灵召 · 神守','cat':'mn','color':'#e11d48','href':'#mnemonic'},
    {'n':'03','ico':'🔢','lab':'数字诀','kw':'18·9·17·15=59 / 9·7·9·9=34','cat':'mn','color':'#e11d48','href':'#mnemonic'},
    {'n':'04','ico':'📅','lab':'年份诀','kw':'1610抗辩→1618开→1619签','cat':'mn','color':'#e11d48','href':'#mnemonic'},
    {'n':'05','ico':'👑','lab':'第一项记忆钩','kw':'先爱后信，信是果非因','cat':'hd','color':'#e11d48','href':'head1.html'},
    {'n':'06','ico':'✝️','lab':'第二项记忆钩','kw':'价值无限·意图特定·果效确实','cat':'hd','color':'#d97706','href':'head2.html'},
    {'n':'07','ico':'🕊️','lab':'第三四项记忆钩','kw':'病有多重，药就多强','cat':'hd','color':'#7c3aed','href':'head34.html'},
    {'n':'08','ico':'🛡️','lab':'第五项记忆钩','kw':'不是我抓紧神，是神抓紧我','cat':'hd','color':'#059669','href':'head5.html'},
    {'n':'09','ico':'🃏','lab':'59 张条文闪卡','kw':'标题→核心→记忆钩翻面自测','cat':'dr','color':'#7c3aed','href':'#flash'},
    {'n':'10','ico':'✅','lab':'35 题分组测验','kw':'5大模块 + 错题回顾模式','cat':'dr','color':'#7c3aed','href':'#quiz'},
    {'n':'11','ico':'📖','lab':'钥匙经文背诵卡','kw':'24 处核心经文点击即看','cat':'dr','color':'#0ea5e9','href':'#verses'},
    {'n':'12','ico':'🗓️','lab':'七天/四周与小组提纲','kw':'个人背诵 + 主日学带领','cat':'pl','color':'#059669','href':'#plan'},
]
b+=sec('memmap','🗺️','记忆训练五模式图标记忆图',icon_memory_map('memory','记忆训练营 12 模块导航地图','一屏掌握所有口诀、练习与研读计划；点「记忆遮盖」可直接遮住口诀自测',M_ITEMS,M_CATS))

prog='<div class="grid g4">'+''.join(f'<div class="glass rv prog" data-head="{k}" data-total="{len(ART[k])}" style="--c:{HEADS[k]["color"]}"><div class="ring-p"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.9" class="rb"/><circle cx="18" cy="18" r="15.9" class="rf"/></svg><b>0%</b></div><div><b>{HEADS[k]["icon"]} {HEADS[k]["short"]}</b><div class="muted tiny"><span class="pc">0</span> / {len(ART[k])} 条已背</div><a class="tiny" href="{HEADS[k]["slug"]}.html#articles">去背诵 ➜</a></div></div>' for k in ['h1','h2','h34','h5'])+'</div>'
b+=sec('progress','📈','我的背诵进度',prog+'<p class="center" style="margin-top:12px"><button class="btn" id="memReset">🗑️ 清空进度</button></p>')

mn=f'''<div class="grid g4">
<div class="glass card rv" style="border-top:4px solid var(--h1)"><h3>🔤 中文五字诀</h3><p style="font-size:1.6rem;font-family:var(--serif);text-align:center;letter-spacing:.3em"><span style="color:var(--h1)">选</span><span style="color:var(--h2)">赎</span><span style="color:var(--h34)">败</span><span style="color:var(--h34)">召</span><span style="color:var(--h5)">守</span></p><p>选（拣选）· 赎（救赎）· 败（败坏）· 召（有效呼召）· 守（保守）—— 正是信经本身的次序。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h2)"><h3>✨ 三一口诀</h3><p style="font-size:1.25rem;text-align:center;font-family:var(--serif)">父<b style="color:var(--h1)">选</b>、子<b style="color:var(--h2)">赎</b>、灵<b style="color:var(--h34)">召</b>、神<b style="color:var(--h5)">守</b></p><p>三一神的工作次序，对应四个部分。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h34)"><h3>🔢 数字诀</h3><p style="font-size:1.25rem;text-align:center"><b>18 · 9 · 17 · 15</b> ＝ 59条<br><b>9 · 7 · 9 · 9</b> ＝ 34条驳斥</p><p>“一八、九、一七、一五”；驳斥“九七九九”。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h5)"><h3>📅 年份诀</h3><p style="text-align:center;font-size:1.1rem"><b>1610</b> 抗辩书 → <b>1618</b> 开幕 → <b>1619</b> 签署</p><p>“十年争、八年开、九年成”。</p></div></div>
<div class="grid g4" style="margin-top:16px">{''.join(f'<div class="glass card rv" style="border-left:6px solid {HEADS[k]["color"]}"><span class="tag" style="--c:{HEADS[k]["color"]}">{HEADS[k]["no"]}</span><h3>{HEADS[k]["icon"]} {HEADS[k]["short"]}</h3><p>{mk(HEADS[k]["hook"])}</p></div>' for k in ['h1','h2','h34','h5'])}</div>'''
b+=sec('mnemonic','💡','口诀与记忆钩子',mn)
b+=sec('colors','🏷️','标记图例 · 颜色编码',f'<div class="glass rv">{legend_html()}</div>')
b+=sec('flash','🃏',f'闪卡（{len(cards)} 张）','''<div class="glass rv"><div class="sticky-tools" style="position:static"><select id="fcSel" class="btn"><option value="">全部教义</option><option>第一项教义</option><option>第二项教义</option><option>第三、四项教义</option><option>第五项教义</option></select><button class="btn" id="fcPrev">⬅ 上一张</button><button class="btn" id="fcFlip">🔄 翻面</button><button class="btn" id="fcNext">下一张 ➡</button><button class="btn" id="fcShuf">🔀 洗牌</button><span class="chip" id="fcPos"></span></div>
<div class="fc-wrap"><div class="fc" id="fc"><div class="front"><span class="tag" id="fcH"></span><b id="fcF"></b><p class="muted">点击卡片翻面</p></div><div class="back"><b id="fcB" style="font-size:1.15rem;font-family:var(--serif)"></b><p class="m-hook" id="fcM"></p></div></div></div></div>''')

quiz_tabs = '''<div class="quiz-tabs" id="quizTabs">
<button type="button" class="btn on" data-qg="">全部（35）</button>
<button type="button" class="btn" data-qg="条文">📜 条文（11）</button>
<button type="button" class="btn" data-qg="错谬反驳">🛡️ 错谬反驳（6）</button>
<button type="button" class="btn" data-qg="历史">🏛️ 历史（6）</button>
<button type="button" class="btn" data-qg="地理">🗺️ 地理（6）</button>
<button type="button" class="btn" data-qg="三项对比">⚖️ 三项对比（6）</button>
<button type="button" class="btn" data-qg="__wrong" id="wrongTab">🎯 错题回顾（0）</button>
</div>'''
b+=sec('quiz','✅',f'分组自我测验（{len(Q)} 题）',quiz_tabs+'<div class="glass rv qz" id="quizBox"></div><p class="center"><button class="btn on" id="quizReset">🔁 重新测验</button> <button class="btn" id="wrongClear">🧹 清空错题本</button> <span class="chip" id="quizScore"></span></p>')

b+=sec('verses','📖','钥匙经文背诵卡','<div class="grid g4">'+''.join(f'<div class="glass card rv" style="border-top:4px solid {HEADS[k]["color"]}"><h3 style="margin-top:0">{HEADS[k]["icon"]} {HEADS[k]["short"]}</h3><p>'+'　'.join(f'<span class="m-bib">{v}</span>' for v in HEADS[k]['verses'])+'</p></div>' for k in ['h1','h2','h34','h5'])+'</div>')

# Study plans: 7-day (Chinese 第1天-第7天) + 4-week + small-group leader outline
plan7 = table(['天数','内容','方法'],[
    ['第 1 天','总览 + 历史故事线','讲给别人听：六幕剧与 1610 抗辩书'],
    ['第 2 天','第一项 1–9 条','五模式记忆图 + 遮盖背诵第 7 条'],
    ['第 3 天','第一项 10–18 条 + 9 条驳斥','背诵罗11:33-36，对照正反逻辑'],
    ['第 4 天','第二项全部（9 条 + 7 条驳斥）','“价值无限、意图特定、果效确实”'],
    ['第 5 天','第三四项 1–9 条','流程图默画 + 本性余光与诚挚呼召'],
    ['第 6 天','第三四项 10–17 条 + 9 条驳斥','填空背诵第 11、16 条'],
    ['第 7 天','第五项 + 三项对比 + 术语表','完成 35 题测验并清空错题本'],
])
plan4w = table(['周次','核心模块','阅读与练习安排','周末检验'],[
    ['第 1 周','历史背景与总览','读完「历史·地理」「地图册」与「总览」的救赎历史、圣约神学、1610 抗辩书全文','完成「历史」「地理」分组测验（12 题）'],
    ['第 2 周','第一项 + 第二项','精读第一项（18 条+9 驳斥）与第二项（9 条+7 驳斥），每日背 4 条并点 ☆ 记录','用五模式记忆图「记忆遮盖」模式复述两项主线'],
    ['第 3 周','第三四项 + 第五项','精读第三四项（17 条+9 驳斥）与第五项（15 条+9 驳斥），熟记钥匙经文','完成「条文」「错谬反驳」分组测验（17 题）'],
    ['第 4 周','三项对比 + 原文通读','精读「三项对比」六大主题 CCI 原文并排对照、查考「术语表」，通读多特干净版','完成全部 35 题测验与错题回顾'],
])
leader = '''<details class="glass rv rem-box" id="leader-guide"><summary>👥 展开查看：小组 / 主日学带领提纲（6 课完整方案）</summary>
<div class="rem-body">
<p class="tiny muted">适用对象：教会查经小组、成人主日学、门徒装备班（每课 60–75 分钟，可按 6 周或 12 周展开）。</p>
<ol class="rem-list">
<li><b>第 1 课 · 为什么会有《多特信经》？（历史与全局）</b><br>经文：罗8:28-30；弗1:3-14｜核心问题：1610 抗辩书与多特大会究竟在争什么？救恩从头到尾是谁的工作？｜讨论：为何“恩典的主权”不是冷冰冰的学术辩论，而是关乎敬拜与安慰的福音根基？｜祷告：为教会在当代处境中持守纯正福音感恩祷告。</li>
<li><b>第 2 课 · 第一项教义：无条件拣选与牧养安慰（I.1–18）</b><br>经文：弗1:4-6；罗9:11-16｜核心问题：信心是拣选的条件，还是拣选的果子？｜讨论：读 I.12–17，多特如何安慰害怕自己未被拣选的人以及丧子父母？｜祷告：求主赐谦卑与感恩，不窥探隐秘，而在基督里得确据。</li>
<li><b>第 3 课 · 第二项教义：价值无限、果效特定的十字架（II.1–9）</b><br>经文：约10:11-15；弗5:25-27｜核心问题：基督的死只是“使救恩成为可能”，还是“确实拯救父所赐的人”？｜讨论：如何把“福音向万民诚挚宣告（II.5）”与“基督为选民确实成就救赎（II.8）”结合起来，激发宣教热忱？｜祷告：仰望十字架完全的救赎，为身边的未信亲友代祷。</li>
<li><b>第 4 课 · 第三四项教义：全然败坏与圣灵有效的重生（III/IV.1–17）</b><br>经文：弗2:1-10；结36:25-27｜核心问题：死在罪中的人为何不能靠余光或劝说回转？圣灵如何更新而非强暴意志（III/IV.16）？｜讨论：承认人的全然无能，会怎样改变我们传福音、教养儿女与教会牧养的方式（III/IV.17）？｜祷告：恳求圣灵藉圣道动工，将石心换成肉心。</li>
<li><b>第 5 课 · 第五项教义：跌倒、悔改与三一神的保守（V.1–15）</b><br>经文：约10:27-30；腓1:6；彼前1:3-5｜核心问题：真信徒大跌倒后为何不至最终失落？确据会不会使人放纵？｜讨论：对照 V.9–14，如何在个人软弱时回到神应许与蒙恩之道（听道、圣礼、团契）中重拾确据？｜祷告：感谢父、子、圣灵信实保守到底。</li>
<li><b>第 6 课 · 三项联合信条的合一与今日教会生活</b><br>经文：提后1:13-14；犹3｜核心问题：《比利时信条》（告白）、《海德堡要理问答》（安慰）与《多特信经》（辩正）如何在教会中分工互补？｜讨论：从「三项对比」的六大主题原文对照中，哪一处最让你看见改革宗信仰的牧养温度？｜祷告：求主坚固教会，持守合一的认信传统，将一切荣耀归给三一真神。</li>
</ol></div></details>'''

b+=sec('plan','🗓️','研读计划与小组提纲',
       '<h3 class="h3c" id="plan7" data-toc="七天背诵计划">⚡ 七天速成背诵计划</h3>'+plan7+
       '<h3 class="h3c" id="plan4w" data-toc="四周系统研读计划" style="margin-top:18px">📅 四周系统研读计划</h3>'+plan4w+
       '<div style="margin-top:14px">'+leader+'</div>')

js='<script>(function(){var C='+json.dumps(cards,ensure_ascii=False)+',Q='+json.dumps(Q,ensure_ascii=False)+''';
var list=C.slice(),i=0,fc=document.getElementById('fc');function show(){if(!list.length)return;var c=list[i];fc.classList.remove('flip');var t=document.getElementById('fcH');t.textContent=c.h;t.style.setProperty('--c',c.c);document.getElementById('fcF').textContent=c.f;document.getElementById('fcB').textContent=c.b;document.getElementById('fcM').textContent='🪝 '+c.m;document.getElementById('fcPos').textContent=(i+1)+' / '+list.length}
fc.onclick=function(){fc.classList.toggle('flip')};document.getElementById('fcFlip').onclick=function(){fc.classList.toggle('flip')};
document.getElementById('fcNext').onclick=function(){i=(i+1)%list.length;show()};document.getElementById('fcPrev').onclick=function(){i=(i-1+list.length)%list.length;show()};
document.getElementById('fcShuf').onclick=function(){for(var k=list.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1));var t=list[k];list[k]=list[j];list[j]=t}i=0;show()};
document.getElementById('fcSel').onchange=function(e){var v=e.target.value;list=C.filter(function(c){return !v||c.h===v});i=0;show()};show();
var box=document.getElementById('quizBox'),curG='',score=0,done=0,curIdxs=[];
function getWrong(){try{return JSON.parse(localStorage.getItem('gs-wrong-q')||'[]')}catch(e){return []}}
function setWrong(a){try{localStorage.setItem('gs-wrong-q',JSON.stringify(a))}catch(e){};updWrongTab()}
function updWrongTab(){var wt=document.getElementById('wrongTab');if(wt)wt.textContent='🎯 错题回顾（'+getWrong().length+'）'}
function quiz(){
  score=0;done=0;
  var w=getWrong();
  curIdxs=[];
  for(var idx=0;idx<Q.length;idx++){
    if(curG==='__wrong'){if(w.indexOf(idx)>=0)curIdxs.push(idx)}
    else if(!curG||Q[idx][0]===curG){curIdxs.push(idx)}
  }
  if(!curIdxs.length){
    box.innerHTML='<p class="center muted" style="padding:20px 0">'+(curG==='__wrong'?'🎉 错题本为空，继续保持！':'暂无题目')+'</p>';
    upd();return;
  }
  box.innerHTML=curIdxs.map(function(qi,pos){
    var q=Q[qi];
    return '<div class="qz-item" data-qi="'+qi+'" style="margin:0 0 18px"><span class="tag" style="--c:var(--a2);margin-right:6px">'+q[0]+'</span><b>'+(pos+1)+'. '+q[1]+'</b>'+q[2].map(function(o,k){return '<button class="opt" data-qi="'+qi+'" data-k="'+k+'">'+String.fromCharCode(65+k)+'. '+o+'</button>'}).join('')+'<div class="muted exp" style="display:none">💡 '+q[4]+'</div></div>';
  }).join('');
  upd();
}
function upd(){document.getElementById('quizScore').textContent='本组得分 '+score+' / '+curIdxs.length+'（已答 '+done+'）'}
box.onclick=function(e){
  var b=e.target.closest('.opt');if(!b)return;
  var qi=+b.dataset.qi,k=+b.dataset.k,p=b.parentNode;if(p.dataset.done)return;p.dataset.done=1;done++;
  var ok=Q[qi][3];p.querySelectorAll('.opt')[ok].classList.add('ok');
  var w=getWrong();
  if(k===ok){score++;var wi=w.indexOf(qi);if(wi>=0){w.splice(wi,1);setWrong(w)}}
  else{b.classList.add('no');if(w.indexOf(qi)<0){w.push(qi);setWrong(w)}}
  p.querySelector('.exp').style.display='block';upd();
};
document.querySelectorAll('#quizTabs [data-qg]').forEach(function(btn){
  btn.onclick=function(){
    curG=btn.dataset.qg||'';
    document.querySelectorAll('#quizTabs [data-qg]').forEach(function(x){x.classList.toggle('on',x===btn)});
    quiz();
  };
});
document.getElementById('quizReset').onclick=quiz;
document.getElementById('wrongClear').onclick=function(){setWrong([]);if(curG==='__wrong')quiz()};
updWrongTab();quiz();})();</script>'''

open('../memory.html','w').write(page('memory.html','记忆训练',b,extra_js=js,notes=[
    call('note','怎么记录背诵进度','在各教义页每条的右上角点 ☆ 已背，进度保存在本机浏览器（localStorage），本页自动汇总；错题回顾同样保存在本机浏览器。')
]))

# ---------- sources ----------
S=[('📚 主要原文来源','https://ccifellowship.org','基督教华人网络团契 · 敬拜手册：普世信经、三项联合信条（本站全部信经/信条原文的唯一来源）'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort','多特信经（第一项、第二项、第三四项、第五项）'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/creeds','三大普世信经'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/confessions/the-belgic-confession','比利时信条'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism','海德堡要理问答'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/church-order','多特教会规章（延伸阅读）'),
('🇨🇳','https://ccifellowship.org/books/book-of-praise/forms','签署书（延伸阅读）'),
('🇨🇳','https://ccifellowship.org/sermons/heidelberg-catechism','海德堡要理问答讲道（延伸阅读）'),
('⛪ 中文改革宗','https://www.ccreformed.org','洛杉矶改革宗·恩约教会'),
('⛪ 中文改革宗','https://www.reformedbeginner.net','改革宗初学者'),
('🇳🇱 欧陆改革宗','https://canrc.org','Canadian Reformed Churches'),
('🇳🇱 欧陆改革宗','https://www.urcna.org','United Reformed Churches in North America'),
('🇳🇱 欧陆改革宗','https://heritagereformed.com','Heritage Reformed Congregations'),
('🇳🇱 欧陆改革宗','https://www.prca.org','Protestant Reformed Churches in America'),
('📙 长老会改革宗','https://opc.org','Orthodox Presbyterian Church（威斯敏斯特准则）'),
('🎓 神学院','https://canadianreformedseminary.ca','Canadian Reformed Theological Seminary'),
('🎓 神学院','https://www.wts.edu','Westminster Theological Seminary'),
('🎓 神学院','https://crts.edu','Canadian Reformed Theological Seminary (crts.edu)')]
b='<div class="hero rv"><div class="hero-glow"></div><h1>🔗 资料来源 · 版本说明</h1><p class="sub">原文出处、参考网站、图像版权与版本记录。</p></div>'
b+=sec('src','📚','参考网站',table(['类别','网址','说明'],[(a,f'<a href="{u}" target="_blank" rel="noopener">{u}</a>',d) for a,u,d in S]))
b+=sec('policy','📌','引用原则',call('key','原文一字不差','本站所有标注“原文 · ccifellowship.org”的区块，以及“干净阅读版”各页与三项对比六大主题原文对照，均为程序从 ccifellowship.org 逐页抓取的原始文字（2026-10-23），未作改写；上标数字与经文出处列表亦来自原站。高亮、着色、填空、遮盖只改变显示效果。')+call('core','讲解与编译界限','“一句话核心”“深度解析”“应用”、34 条错谬反驳逻辑、历史叙述、术语表及 1610《抗辩书》五条中文编译（据 Philip Schaff <i>Creeds of Christendom</i> Vol. III）为 GROKstudy 原创研读笔记，立场为欧陆改革宗（三项联合信条）正统神学，与 CCI 原文明确区分。'))
b+=sec('img','🖼️','图像来源',table(['图像','来源','授权'],[['多特大会版画','Wikimedia Commons: Synode van Dordrecht.jpg','公有领域'],['多特大会会场版画','Wikimedia Commons: The-Synod-of-Dort-in-a-seventeenth-century-Dutch-engraving.jpg','公有领域'],['阿米念肖像','Wikimedia Commons: Jacobus Arminius.jpg','公有领域'],['奥尔登巴内费尔特肖像','Wikimedia Commons: Johan van Oldenbarnevelt.jpg','公有领域'],['多特雷赫特大教堂','Wikimedia Commons: Grote Kerk Dordrecht.jpg','CC BY-SA 3.0 NL'],['地图底图','OpenStreetMap / Esri','ODbL / Esri']]))
REPO='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/'
b+=sec('ver','🏷️','版本记录',table(['版本','日期（UTC+8）','链接','说明'],[
['v5.1.0',DATE,f'<a href="https://canonsofdort-20261225-v5-1-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261225-v5-1-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v5.1.0" target="_blank" rel="noopener">Release</a>','全面深化版：8 大模块新增可切换五模式图标记忆图；新增全站搜索与独立术语表（25 词条）；新增 1610《抗辩书》全文编译与抗辩派会场/会后回应、1619–今日后世传承时间线、34 条错谬反驳逐条逻辑与正面链接、三项对比六大主题 CCI 原文并排对照、格劳秀斯与乌滕博加特人物卡、35 题分组测验与错题回顾、四周研读计划与小组带领提纲；修复目录截字“三”、海德堡手机 Q 徽章换行、手机宽图滑动放大与历史示意图缩略图、第五项横向分组流程图、顶栏横滑提示与手机留白 ≤12px。'],
['v5.0.1','2026-12-05',f'<a href="https://canonsofdort-20261205-v5-0-1-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261205-v5-0-1-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v5.0.1" target="_blank" rel="noopener">Release</a>','性能补丁：目录置顶不再引起布局位移（CLS 0），空闲机复测滚动/展开/经文弹窗均约 58–60 fps；无经文引用的页面不再预载经文库。'],
['v5.0.0','2026-11-29',f'<a href="https://canonsofdort-20261129-v5-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261129-v5-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v5.0.0" target="_blank" rel="noopener">Release</a>','说明与来源移至页底；经文引用可点击查看和合本修订版（2010）；目录与主题启动器调整。'],
['v4.1.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v4-1-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v4-1-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v4.1.0" target="_blank" rel="noopener">Release</a>','滚动补完：去掉长列表滚动中的渐显绘制、列表卡片阴影与 mark 的 box-decoration-break，原文章卡片加 contain。'],
['v4.0.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v4.0.0" target="_blank" rel="noopener">Release</a>','三级可折叠目录（一/二/三编号）、目录可拖动改宽并记住宽度；历史与地图册增补代表团/会场节奏表。'],
['v3.1.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v3.1.0" target="_blank" rel="noopener">Release</a>','滚动性能专版：默认原生滚动（丝滑滚动改为可选）、示意与流程图改为视口内再挂载的 WebP、去掉顶栏 backdrop-filter 与大面积 will-change。'],
['v3.0.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v3.0.0" target="_blank" rel="noopener">Release</a>','六幅离线示意图（七省、会场、代表路线、两派、战争、世界传播）+ 多源交互地图（Esri / OSM 镜像 / 高德等，自动探测与回退；官方 OSM 占位图可识别）。标记与字体再细化。'],
['v2.0.0','2026-10-23',f'<a href="https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v2.0.0" target="_blank" rel="noopener">Release</a>','性能重构（去掉大面积模糊与 backdrop-filter、流程图预渲染为 SVG、IntersectionObserver、content-visibility、可选丝滑滚动）；5 套主题配色；统一标记系统与图例；内容精炼（三句话核心、条文地图、易错汇总、记忆钩）；新增图表（维恩图、热力表、时代刻度、救恩论光谱、篇幅分布）；背诵进度。'],
['v1.0.0','2026-10-23',f'<a href="https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{REPO}v1.0.0" target="_blank" rel="noopener">Release</a>','首个发布版：总览/圣经与圣约神学、历史时间线·故事线·地图·文化、五项教义逐条精读（59条+34条驳斥）、三项联合信条深度对比、四个原文干净阅读页、背诵模式、闪卡与测验。']]))
open('../sources.html','w').write(page('sources.html','资料来源',b,src_open=True,notes=[
    call('note','对照校验','原文另与《中国改革宗教会敬拜手册》（2015）PDF 作了抽样对照，两者为同一译本。该中文译本未收录多特信经“结语”（Conclusion）。'),
    call('note','引用原则','信经/信条原文只来自 ccifellowship.org，逐字保留；讲解为 GROKstudy 原创。经文弹窗使用和合本修订版 2010，仅收录本站引用的经节。'),
]))
print('memory+sources ok')
