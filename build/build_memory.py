# -*- coding: utf-8 -*-
from common import *
from content_heads import HEADS, ART
import json,re
dort=load('dort'); byp={x['path'].split('canons-of-dort')[1]:x for x in dort}
cards=[]
for hk in ['h1','h2','h34','h5']:
    h=HEADS[hk]
    for n,e in ART[hk].items():
        t=byp[f'/{h["sec"]}/{n}']['title']
        cards.append({'h':h['no'],'c':h['color'],'f':t,'b':re.sub(r'(\*\*|==|~~|!!|\^\^|%%)','',e['k']),'m':e['m']})
Q=[('多特大会召开于哪座城市？',['莱顿','多特雷赫特','海牙','阿姆斯特丹'],1,'Dordrecht（多特），会期1618.11.13–1619.5.29。'),
('《抗辩书》是哪一年提出的？',['1561','1603','1610','1619'],2,'1610年，46位牧师在豪达签署。'),
('多特信经的正确教义次序是？',['T-U-L-I-P','U-L-T-I-P','L-U-T-I-P','P-I-L-U-T'],1,'信经次序：拣选(U)—救赎(L)—败坏与恩典(T·I)—持守(P)。'),
('第一项第9条说，拣选不是基于什么？',['神的美意','神预见我们会信','基督','神的定旨'],1,'信心是拣选的果子，不是条件。'),
('第一项第17条安慰哪一类人？',['殉道者','早夭信徒儿女的父母','传道人','初信者'],1,'信徒儿女与父母共同承受恩典之约。'),
('第二项第3条肯定基督之死的价值是？',['有限的','只为荷兰人','无限的，足以补赎全世界的罪','不确定的'],2,'“价值无限、意图特定、果效确实”。'),
('第二项哪一条是“特定救赎”的核心条款？',['第1条','第5条','第8条','第9条'],2,'第8条：基督之死的果效临到所有选民。'),
('第三、四项为什么合并？',['篇幅太短','抗辩派第3、4条密切相关：败坏与恩典是一体两面','印刷错误','荷兰议会要求'],1,'病有多重，药就多强。'),
('第三四项第16条的重点是？',['意志被消灭','意志被强迫','意志被更新而非被强迫','意志不需要恩典'],2,'神不把人当作木头石头。'),
('第三四项第8条说，福音的呼召是？',['虚假的','只对选民','诚挚的','可有可无'],2,'“凡蒙福音所召的人，都是蒙了诚挚的呼召”。'),
('第五项举例说明真信徒也可能犯严重的罪，提到了谁？',['摩西和亚伦','大卫和彼得','保罗和巴拿巴','亚伯拉罕和罗得'],1,'第五项第4条。'),
('第五项第10条，确信的来源不包括？',['神的应许','圣灵的见证','追求清洁的良心','圣经以外的个人启示'],3,'确信不来源于圣经以外的“给个人的启示”。'),
('多特大会主席是谁？',['戈马鲁斯','博格曼','埃皮斯科皮乌斯','格劳秀斯'],1,'Johannes Bogerman。'),
('哪国代表被国王禁止出席？',['英国','瑞士','法国','普法尔茨'],2,'法国代表被路易十三禁止。'),
('三项联合信条中，哪一份是问答体？',['比利时信条','海德堡要理问答','多特信经','亚他那修信经'],1,'海德堡要理问答，129问。'),
('比利时信条第几条明确接受三大普世信经？',['第1条','第9条','第16条','第37条'],1,'第九条 三位一体论的圣经依据。'),
('多特信经错谬反驳共多少条？',['27','34','37','59'],1,'9+7+9+9=34。'),
('“救恩的金链”出自哪段经文？',['约3:16','罗8:30','弗2:8','诗23'],1,'预定—呼召—称义—得荣耀。')]
b='''<div class="hero rv"><div class="hero-glow"></div><h1>🧠 记忆训练营</h1><p class="sub">口诀 · 颜色 · 数字 · 闪卡 · 测验 —— 让五项教义刻在心版上。</p></div>'''
prog='<div class="grid g4">'+''.join(f'<div class="glass rv prog" data-head="{k}" data-total="{len(ART[k])}" style="--c:{HEADS[k]["color"]}"><div class="ring-p"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.9" class="rb"/><circle cx="18" cy="18" r="15.9" class="rf"/></svg><b>0%</b></div><div><b>{HEADS[k]["icon"]} {HEADS[k]["short"]}</b><div class="muted tiny"><span class="pc">0</span> / {len(ART[k])} 条已背</div><a class="tiny" href="{HEADS[k]["slug"]}.html#articles">去背诵 ➜</a></div></div>' for k in ['h1','h2','h34','h5'])+'</div>'
b+=sec('progress','📈','我的背诵进度',prog+call('note','怎么记录','在各教义页每条的右上角点 ☆ 已背，进度保存在本机浏览器（localStorage），这里自动汇总。')+'<p class="center"><button class="btn" id="memReset">🗑️ 清空进度</button></p>')
mn=f'''<div class="grid g4">
<div class="glass card rv" style="border-top:4px solid var(--h1)"><h3>🔤 中文五字诀</h3><p style="font-size:1.6rem;font-family:var(--serif);text-align:center;letter-spacing:.3em"><span style="color:var(--h1)">选</span><span style="color:var(--h2)">赎</span><span style="color:var(--h34)">败</span><span style="color:var(--h34)">召</span><span style="color:var(--h5)">守</span></p><p>选（拣选）· 赎（救赎）· 败（败坏）· 召（有效呼召）· 守（保守）—— 正是信经本身的次序。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h2)"><h3>✨ 三一口诀</h3><p style="font-size:1.25rem;text-align:center;font-family:var(--serif)">父<b style="color:var(--h1)">选</b>、子<b style="color:var(--h2)">赎</b>、灵<b style="color:var(--h34)">召</b>、神<b style="color:var(--h5)">守</b></p><p>三一神的工作次序，对应四个部分。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h34)"><h3>🔢 数字诀</h3><p style="font-size:1.25rem;text-align:center"><b>18 · 9 · 17 · 15</b> ＝ 59条<br><b>9 · 7 · 9 · 9</b> ＝ 34条驳斥</p><p>“一八、九、一七、一五”；驳斥“九七九九”。</p></div>
<div class="glass card rv" style="border-top:4px solid var(--h5)"><h3>📅 年份诀</h3><p style="text-align:center;font-size:1.1rem"><b>1610</b> 抗辩书 → <b>1618</b> 开幕 → <b>1619</b> 签署</p><p>“十年争、八年开、九年成”。</p></div></div>
<div class="grid g4" style="margin-top:16px">{''.join(f'<div class="glass card rv" style="border-left:6px solid {HEADS[k]["color"]}"><span class="tag" style="--c:{HEADS[k]["color"]}">{HEADS[k]["no"]}</span><h3>{HEADS[k]["icon"]} {HEADS[k]["short"]}</h3><p>{mk(HEADS[k]["hook"])}</p></div>' for k in ['h1','h2','h34','h5'])}</div>'''
b+=sec('mnemonic','💡','口诀与记忆钩子',mn)
b+=sec('colors','🏷️','标记图例 · 颜色编码',f'<div class="glass rv">{legend_html()}</div>')
b+=sec('flash','🃏',f'闪卡（{len(cards)} 张：条目标题 → 一句话核心）','''<div class="glass rv"><div class="sticky-tools" style="position:static"><select id="fcSel" class="btn"><option value="">全部教义</option><option>第一项教义</option><option>第二项教义</option><option>第三、四项教义</option><option>第五项教义</option></select><button class="btn" id="fcPrev">⬅ 上一张</button><button class="btn" id="fcFlip">🔄 翻面</button><button class="btn" id="fcNext">下一张 ➡</button><button class="btn" id="fcShuf">🔀 洗牌</button><span class="chip" id="fcPos"></span></div>
<div class="fc-wrap"><div class="fc" id="fc"><div class="front"><span class="tag" id="fcH"></span><b id="fcF"></b><p class="muted">点击卡片翻面</p></div><div class="back"><b id="fcB" style="font-size:1.15rem;font-family:var(--serif)"></b><p class="m-hook" id="fcM"></p></div></div></div></div>''')
b+=sec('quiz','✅',f'自我测验（{len(Q)} 题）','<div class="glass rv qz" id="quizBox"></div><p class="center"><button class="btn on" id="quizReset">🔁 重新测验</button> <span class="chip" id="quizScore"></span></p>')
b+=sec('verses','📖','钥匙经文背诵卡','<div class="grid g4">'+''.join(f'<div class="glass card rv" style="border-top:4px solid {HEADS[k]["color"]}"><h3 style="margin-top:0">{HEADS[k]["icon"]} {HEADS[k]["short"]}</h3><p>'+'　'.join(f'<span class="m-bib">{v}</span>' for v in HEADS[k]['verses'])+'</p></div>' for k in ['h1','h2','h34','h5'])+'</div>')
b+=sec('plan','🗓️','七天背诵计划',table(['天','内容','方法'],[['Day 1','总览 + 历史故事线','讲给别人听：六幕剧'],['Day 2','第一项 1-9条','闪卡 + 遮盖背诵第7条'],['Day 3','第一项 10-18条 + 驳斥','背诵罗11:33-36'],['Day 4','第二项全部','“价值无限、意图特定、果效确实”'],['Day 5','第三四项 1-9条','流程图默画'],['Day 6','第三四项 10-17条','填空背诵第11、16条'],['Day 7','第五项 + 三项对比','完成测验，满分为止']]))
js='<script>(function(){var C='+json.dumps(cards,ensure_ascii=False)+',Q='+json.dumps(Q,ensure_ascii=False)+''';
var list=C.slice(),i=0,fc=document.getElementById('fc');function show(){if(!list.length)return;var c=list[i];fc.classList.remove('flip');var t=document.getElementById('fcH');t.textContent=c.h;t.style.setProperty('--c',c.c);document.getElementById('fcF').textContent=c.f;document.getElementById('fcB').textContent=c.b;document.getElementById('fcM').textContent='🪝 '+c.m;document.getElementById('fcPos').textContent=(i+1)+' / '+list.length}
fc.onclick=function(){fc.classList.toggle('flip')};document.getElementById('fcFlip').onclick=function(){fc.classList.toggle('flip')};
document.getElementById('fcNext').onclick=function(){i=(i+1)%list.length;show()};document.getElementById('fcPrev').onclick=function(){i=(i-1+list.length)%list.length;show()};
document.getElementById('fcShuf').onclick=function(){for(var k=list.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1));var t=list[k];list[k]=list[j];list[j]=t}i=0;show()};
document.getElementById('fcSel').onchange=function(e){var v=e.target.value;list=C.filter(function(c){return !v||c.h===v});i=0;show()};show();
var box=document.getElementById('quizBox'),score=0,done=0;function quiz(){score=0;done=0;box.innerHTML=Q.map(function(q,n){return '<div style="margin:0 0 18px"><b>'+(n+1)+'. '+q[0]+'</b>'+q[1].map(function(o,k){return '<button class="opt" data-q="'+n+'" data-k="'+k+'">'+String.fromCharCode(65+k)+'. '+o+'</button>'}).join('')+'<div class="muted exp" style="display:none">💡 '+q[3]+'</div></div>'}).join('');upd()}
function upd(){document.getElementById('quizScore').textContent='得分 '+score+' / '+Q.length+'（已答 '+done+'）'}
box.onclick=function(e){var b=e.target.closest('.opt');if(!b)return;var n=+b.dataset.q,k=+b.dataset.k,p=b.parentNode;if(p.dataset.done)return;p.dataset.done=1;done++;var ok=Q[n][2];p.querySelectorAll('.opt')[ok].classList.add('ok');if(k===ok)score++;else b.classList.add('no');p.querySelector('.exp').style.display='block';upd()};
document.getElementById('quizReset').onclick=quiz;quiz();})();</script>'''
open('../memory.html','w').write(page('memory.html','记忆训练',b,extra_js=js))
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
b+=sec('policy','📌','引用原则',call('key','原文一字不差','本站所有标注“原文 · ccifellowship.org”的区块，以及“干净阅读版”各页，均为程序从 ccifellowship.org 逐页抓取的原始文字（2026-10-23），未作改写；上标数字与经文出处列表亦来自原站。高亮、着色、填空、遮盖只改变显示效果。')+call('note','讲解与概括','“一句话核心”“深度解析”“应用”、错谬反驳概括表、历史叙述等为 GROKstudy 原创研读笔记，立场为欧陆改革宗（三项联合信条）正统神学，可与原文对照阅读。')+call('note','对照校验','原文另与用户提供的《中国改革宗教会敬拜手册》（2015）PDF 作了抽样对照，两者为同一译本。该中文译本未收录多特信经“结语”（Conclusion）。'))
b+=sec('img','🖼️','图像来源',table(['图像','来源','授权'],[['多特大会版画','Wikimedia Commons: Synode van Dordrecht.jpg','公有领域'],['多特大会会场版画','Wikimedia Commons: The-Synod-of-Dort-in-a-seventeenth-century-Dutch-engraving.jpg','公有领域'],['阿米念肖像','Wikimedia Commons: Jacobus Arminius.jpg','公有领域'],['奥尔登巴内费尔特肖像','Wikimedia Commons: Johan van Oldenbarnevelt.jpg','公有领域'],['多特雷赫特大教堂','Wikimedia Commons: Grote Kerk Dordrecht.jpg','CC BY-SA 3.0 NL'],['地图底图','OpenStreetMap','ODbL']]))
V1='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v1.0.0'
V2='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v2.0.0'
V3='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.0.0'
V31='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v3.1.0'
V4='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.0.0'
V41='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v4.1.0'
V5='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v5.0.0'
V501='https://github.com/07-Je-Grok-Love-Personal-20260928/CanonsOfDort-GROKstudy/releases/tag/v5.0.1'
b+=sec('ver','🏷️','版本记录',table(['版本','日期（台北时间）','链接','说明'],[
['v5.0.1',DATE,f'<a href="https://canonsofdort-20261205-v5-0-1-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261205-v5-0-1-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V501}" target="_blank" rel="noopener">Release</a>','性能补丁：目录置顶不再引起布局位移（CLS 0），空闲机复测滚动/展开/经文弹窗均约 58–60 fps；无经文引用的页面不再预载经文库。'],
['v5.0.0','2026-11-29',f'<a href="https://canonsofdort-20261129-v5-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261129-v5-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V5}" target="_blank" rel="noopener">Release</a>','说明与来源移至页底；经文引用可点击查看和合本修订版（2010）；目录与主题启动器调整。'],
['v4.1.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v4-1-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v4-1-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V41}" target="_blank" rel="noopener">Release</a>','滚动补完：去掉长列表滚动中的渐显绘制、列表卡片阴影与 mark 的 box-decoration-break，原文章卡片加 contain。'],
['v4.0.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v4-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v4-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V4}" target="_blank" rel="noopener">Release</a>','三级可折叠目录（一/二/三编号）、目录可拖动改宽并记住宽度；历史与地图册增补代表团/会场节奏表。'],
['v3.1.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v3-1-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v3-1-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V31}" target="_blank" rel="noopener">Release</a>','滚动性能专版：默认原生滚动（丝滑滚动改为可选）、示意与流程图改为视口内再挂载的 WebP、去掉顶栏 backdrop-filter 与大面积 will-change。'],
['v3.0.0','2026-11-14',f'<a href="https://canonsofdort-20261114-v3-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261114-v3-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V3}" target="_blank" rel="noopener">Release</a>','六幅离线示意图（七省、会场、代表路线、两派、战争、世界传播）+ 多源交互地图（Esri / OSM 镜像 / 高德等，自动探测与回退；官方 OSM 占位图可识别）。标记与字体再细化。'],
['v2.0.0','2026-10-23',f'<a href="https://canonsofdort-20261023-v2-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261023-v2-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V2}" target="_blank" rel="noopener">Release</a>','性能重构（去掉大面积模糊与 backdrop-filter、流程图预渲染为 SVG、IntersectionObserver、content-visibility、可选丝滑滚动）；5 套主题配色；统一标记系统与图例；内容精炼（三句话核心、条文地图、易错汇总、记忆钩）；新增图表（维恩图、热力表、时代刻度、救恩论光谱、篇幅分布）；背诵进度。'],
['v1.0.0','2026-10-23',f'<a href="https://canonsofdort-20261023-v1-0-0-grokstudy.surge.sh" target="_blank" rel="noopener">Surge</a> · <a href="https://canonsofdort-20261023-v1-0-0-grokstudy.netlify.app" target="_blank" rel="noopener">Netlify</a> · <a href="{V1}" target="_blank" rel="noopener">Release</a>','首个发布版：总览/圣经与圣约神学、历史时间线·故事线·地图·文化、五项教义逐条精读（59条+34条驳斥）、三项联合信条深度对比、四个原文干净阅读页、背诵模式、闪卡与测验。']]))
open('../sources.html','w').write(page('sources.html','资料来源',b,src_open=True,notes=[call('note','引用原则','信经/信条原文只来自 ccifellowship.org，逐字保留；讲解为 GROKstudy 原创。经文弹窗使用和合本修订版 2010，仅收录本站引用的经节。')]))
print('memory+sources ok')
