# -*- coding: utf-8 -*-
from common import *
import html as H

CATS = [
    ('theology', '📚', '教义神学', '#e11d48'),
    ('covenant', '🤝', '圣约神学', '#0ea5e9'),
    ('history',  '🏛️', '历史与政治', '#d97706'),
    ('church',   '⛪', '教会与信条', '#059669'),
]

TERMS = [
    # 教义神学
    ('theology', '无条件拣选', 'Unconditional Election',
     '神在创立世界以前，单凭自己主权的美意在基督里拣选特定的人得救，不是因预见人会有信心、顺服或任何好品性（I.7, 9, 10）。',
     [('第一项 第7条', 'head1.html#h1-a7'), ('第一项 第9条', 'head1.html#h1-a9')]),
    ('theology', '弃绝 / 遗弃', 'Reprobation / Preterition',
     '神在永恒定旨中未拣选某些人，任凭他们留在自己所陷的罪与愁苦中，并因他们自己的不信与罪行定他们的罪。多特强调不信的罪责完全在人，神绝非罪的创始者（I.5, 15）。',
     [('第一项 第15条', 'head1.html#h1-a15'), ('第一项 第16条', 'head1.html#h1-a16')]),
    ('theology', '特定救赎 / 确定的补赎', 'Definite / Particular Atonement',
     '基督之死的价值无限，足以补赎全世界的罪（II.3），但其救赎的意图与果效是特定的：确实为父所赐的选民赢得称义、信心与永生（II.8）。比英文“Limited”更不易引起误解。',
     [('第二项 第3条', 'head2.html#h2-a3'), ('第二项 第8条', 'head2.html#h2-a8')]),
    ('theology', '全然败坏', 'Total Depravity',
     '不是指人坏到极点、毫无社会善行，而是指罪玷污了人的全人（理智、意志、情感），使人在属灵上死了，既不能也不愿靠自己归向神（III/IV.1-3）。',
     [('第三四项 第3条', 'head34.html#h34-a3')]),
    ('theology', '有效恩典 / 不可抗拒的恩典', 'Efficacious / Irresistible Grace',
     '圣灵藉着福音的传讲，以超自然的大能打开人心、更新意志，使人从不愿变成甘心乐意地信靠基督。神不把人当木头石头，而是医治并更新人的意志（III/IV.11-12, 16）。',
     [('第三四项 第11条', 'head34.html#h34-a11'), ('第三四项 第16条', 'head34.html#h34-a16')]),
    ('theology', '圣徒蒙保守', 'Perseverance / Preservation of the Saints',
     '真信徒虽仍有残余罪性、甚至可能严重跌倒，但因三一神的信实、基督的代求与圣灵的印记，神必保守他们不至最终失落救恩，并使他们再次悔改归正（V.3-8）。',
     [('第五项 第8条', 'head5.html#h5-a8'), ('第五项 第10条', 'head5.html#h5-a10')]),
    ('theology', '先行恩典', 'Prevenient Grace (Gratia Praeveniens)',
     '抗辩派（阿米念主义）的核心概念：认为神赐给所有人一种普遍的“先行恩典”，部分恢复堕落之人的自由意志，使人能够自行决定接受或拒绝福音。多特信经驳斥此说，指出归信最终仍由神的有效恩典成就（III/IV 错谬 6–9）。',
     [('总览 救恩论光谱', 'index.html#spectrum'), ('第三四项 错谬反驳', 'head34.html#rejection')]),
    ('theology', '堕落后预定论 / 堕落前预定论', 'Infralapsarianism / Supralapsarianism',
     '改革宗内部关于神永恒定旨逻辑次序的讨论：“堕落后论”认为神拣选的对象在逻辑上被视为已堕落的罪人；“堕落前论”认为拣选与弃绝在逻辑上先于允许堕落的定旨。戈马鲁斯持堕落前论，但多特信经（如 I.1, 7）采温和的堕落后论表述，未将堕落前论定为异端。',
     [('第一项 第1条', 'head1.html#h1-a1'), ('历史 人物群像', 'history.html#people')]),
    ('theology', '本性之余光', 'Light of Nature (Lumen Naturae)',
     '堕落后人身上仍存留的些微理性、良心与道德意识（罗1:19-20）。多特肯定其存在，但明确指出它不足以使人认识救恩、归向神，反而叫人无可推诿（III/IV.4）。',
     [('第三四项 第4条', 'head34.html#h34-a4')]),
    ('theology', '救恩的金链', 'Golden Chain of Salvation (Catena Salutis)',
     '出自罗马书 8:29-30：预知 → 预定 → 呼召 → 称义 → 得荣耀。多特信经用以说明救恩每一环都出于同一位三一神，对象完全一致，不可人为割裂（I 错谬二）。',
     [('总览 救恩的金链', 'index.html#chain'), ('第一项 错谬反驳', 'head1.html#rejection')]),
    ('theology', '半伯拉纠主义', 'Semi-Pelagianism',
     '认为人因堕落受伤但未在属灵上死亡，仍能凭自由意志迈出信心的第一步，然后神再赐恩典协助（神人协同）。多特信经多次指出抗辩派的某些主张实质上复兴了伯拉纠或半伯拉纠主义。',
     [('总览 救恩论光谱', 'index.html#spectrum'), ('第二项 错谬反驳', 'head2.html#rejection')]),
    # 圣约神学
    ('covenant', '救赎之约', 'Pactum Salutis (Covenant of Redemption)',
     '三一神（圣父、圣子、圣灵）在永恒中关于救赎选民的协定：父拣选并将选民赐给子，子甘愿作中保成就救赎，圣灵施行重生与保守（约6:37-39；多特 I.7、II.8）。',
     [('总览 圣约神学', 'index.html#covenant'), ('第一项 圣约视角', 'head1.html#overview')]),
    ('covenant', '行为之约', 'Covenant of Works (Foedus Operum)',
     '神在伊甸园与作为全人类盟约元首的亚当所立之约，以完全顺服为永生条件。亚当失败后，全人类在他里面陷在罪与咒诅之下（罗5:12-19；多特 I.1、III/IV.1-2）。',
     [('总览 圣约神学', 'index.html#covenant'), ('第三四项 第1条', 'head34.html#h34-a1')]),
    ('covenant', '恩典之约', 'Covenant of Grace (Foedus Gratiae)',
     '人类堕落后，神在基督里赐下的救赎之约，从创3:15的应许经列祖、旧约展开，在新约基督的宝血里完全成全（II.8）。约的条件（包括信心本身）都由神白白赐下，并及于信徒的儿女（I.17）。',
     [('总览 圣约神学', 'index.html#covenant'), ('第一项 第17条', 'head1.html#h1-a17')]),
    ('covenant', '蒙恩之道', 'Means of Grace',
     '神在恩典之约中通常用以生发并坚固信心的外在管道，核心是圣道的传讲、圣礼（洗礼与圣餐）及教会惩戒。多特强调神的主权从不废除蒙恩之道，反而藉着它们施行恩典（III/IV.17；V.14）。',
     [('第三四项 第17条', 'head34.html#h34-a17'), ('第五项 第14条', 'head5.html#h5-a14')]),
    # 历史与政治
    ('history', '抗辩派 / 阿米念派', 'Remonstrants / Arminians',
     '因 1610 年 46 位牧师在豪达签署《抗辩书》（Remonstrance）呈交荷兰省议会而得名，追随莱顿教授雅各·阿米念的神学路线，主张有条件拣选、普遍救赎、可抗拒恩典与可能失落救恩。',
     [('历史 时间线', 'history.html#timeline'), ('总览 五点对照', 'index.html#tulip')]),
    ('history', '反抗辩派 / 戈马鲁斯派', 'Contra-Remonstrants / Gomarists',
     '1611 年提出《反抗辩书》七条回应抗辩派的荷兰改革宗正统多数派，以莱顿教授戈马鲁斯及南方难民教会、多数牧师为主力，坚持三项联合信条的恩典教义，要求召开全国教会会议。',
     [('历史 故事线', 'history.html#story'), ('地图册 两派地理', 'maps.html#ms-parties')]),
    ('history', '摄政阶层', 'Regenten (Urban Regents)',
     '17 世纪荷兰联省共和国各城市（尤其是荷兰省商业大城）的世袭市政寡头与富裕市民统治阶层，重视商业秩序与宗教宽容，多支持奥尔登巴内费尔特与抗辩派。',
     [('历史 文化区域特征', 'history.html#culture')]),
    ('history', '伊拉斯图主义', 'Erastianism',
     '主张由世俗政府（国家/省议会）掌握教会的最高治理权与教义争议裁决权。抗辩派在 1610–1618 年间借助荷兰省议会保护其立场，倾向伊拉斯图主义；反抗辩派则坚持教会应由全国总会自主裁决。',
     [('历史 权力结构', 'history.html#power'), ('历史 文化区域特征', 'history.html#culture')]),
    ('history', '十二年停战', 'Twelve Years’ Truce (1609–1621)',
     '八十年战争期间荷兰联省共和国与西班牙哈布斯堡王朝之间的停战期。外部战事暂停使共和国得以腾出手来召开多特全国大会，但也让内部神学与省权矛盾集中爆发。',
     [('历史 时间线', 'history.html#timeline'), ('地图册 八十年战争', 'maps.html#ms-war')]),
    ('history', '国家译本', 'Statenvertaling (1637)',
     '由多特大会决议并由联省议会资助、直接从希伯来文与希腊文原文翻译的荷兰语圣经译本，1637 年出版。它不仅把多特的神学判定带入荷兰千家万户，也奠定了现代标准荷兰语的基础。',
     [('历史 会场声音', 'history.html#langpress'), ('历史 传承时间线', 'history.html#transmission')]),
    # 教会与信条
    ('church', '三项联合信条', 'Three Forms of Unity',
     '欧陆改革宗教会的三大认信标准：《比利时信条》（1561，告白）、《海德堡要理问答》（1563，教导）与《多特信经》（1619，辩正）。三者在多特大会上被共同确认为合一标准。',
     [('三项对比', 'compare.html#venn'), ('多特原文', 'texts-dort.html')]),
    ('church', '签署书 / 认信订阅', 'Formula of Subscription (Ondertekeningsformulier)',
     '多特大会确立的教会制度：牧师、长老、执事与神学教授须公开签署认同三项联合信条完全合乎圣经，并承诺若对其中教义存疑，先向教会会议提出而不私下传讲异议。',
     [('历史 传承时间线', 'history.html#transmission'), ('来源 延伸阅读', 'sources.html#src')]),
    ('church', '多特教会规章', 'Church Order of Dort (1619)',
     '多特大会在通过五项教义之后制定的长老会制教会治理宪章，涵盖圣职、堂会/区会/总会三级会议、讲道与要理教导、圣礼与惩戒，至今仍是许多欧陆改革宗教会规章的蓝本。',
     [('历史 传承时间线', 'history.html#transmission'), ('来源 延伸阅读', 'sources.html#src')]),
    ('church', '结语（Conclusion）', 'Conclusion of the Canons of Dort',
     '多特信经拉丁文/英文原版在第五项之后附有一段结语，驳斥对手对改革宗教义的种种诬告（如“使人放纵”“视神为罪的创始者”等），并劝勉牧者以敬虔谦卑的方式教导。ccifellowship.org 中文译本未收录此段。',
     [('总览 说明与来源', 'index.html#src-foot'), ('来源 引用原则', 'sources.html#policy')]),
]

b = '''<div class="hero rv"><div class="hero-glow"></div>
<div class="chips"><span class="chip">📚 核心术语</span><span class="chip">🔤 中文 · 拉丁/荷兰/英文</span><span class="chip">🔗 直达条文</span></div>
<h1>📚 术语表 · 核心词汇索引</h1>
<p class="sub">集中解释《多特信经》与三项联合信条研读中的高频神学、圣约、历史与教会治理术语，支持按分类筛选与站内直达。</p></div>'''

# Category filter bar + quick filter input
cat_btns = '<button type="button" class="btn on gl-tab" data-gl-cat="">全部（' + str(len(TERMS)) + '）</button>' + ''.join(
    f'<button type="button" class="btn gl-tab" data-gl-cat="{k}">{ic} {lb}（{sum(1 for t in TERMS if t[0]==k)}）</button>'
    for k, ic, lb, _ in CATS
)
b += f'<div class="glass rv gl-bar"><div class="gl-tabs">{cat_btns}</div><input id="glFilter" class="gl-in" type="search" placeholder="🔍 筛选本页术语（中文或外文）…" aria-label="筛选术语"></div>'

cat_meta = {k: (ic, lb, c) for k, ic, lb, c in CATS}
for ck, cic, clb, cc in CATS:
    cards = []
    for cat, zh, orig, desc, links in TERMS:
        if cat != ck:
            continue
        gid = 'gl-' + re.sub(r'[^a-zA-Z0-9\u4e00-\u9fff]+', '-', zh).strip('-')
        lks = ''.join(f'<a class="gl-lk" href="{u}">🔗 {H.escape(lb)}</a>' for lb, u in links)
        cards.append(
            f'<div class="glass card rv gl-card" id="{gid}" data-cat="{cat}" data-kw="{H.escape((zh+" "+orig+" "+desc).lower())}" style="border-top:3px solid {cc}">'
            f'<div class="gl-top"><h3 class="h3c" data-toc="{H.escape(zh)}">{H.escape(zh)}</h3><span class="tag" style="--c:{cc}">{cic} {clb}</span></div>'
            f'<div class="gl-orig muted tiny">{H.escape(orig)}</div>'
            f'<p>{mk(desc)}</p>'
            f'<div class="gl-links">{lks}</div></div>'
        )
    b += sec(f'gl-{ck}', cic, clb, f'<div class="grid g2">{"".join(cards)}</div>')

b += '<nav class="pager"><a class="glass" href="memory.html"><small>上一页</small>⬅ 🧠 记忆训练</a><a class="glass r" href="sources.html"><small>下一页</small>🔗 资料来源 ➡</a></nav>'

js = '''<script>(function(){
var cur='',q='';
function apply(){
  var cards=document.querySelectorAll('.gl-card');
  cards.forEach(function(c){
    var ok=(!cur||c.dataset.cat===cur)&&(!q||c.dataset.kw.indexOf(q)>=0);
    c.style.display=ok?'':'none';
  });
  document.querySelectorAll('main section.block').forEach(function(s){
    var vis=s.querySelectorAll('.gl-card:not([style*="display: none"])').length;
    s.style.display=vis?'':'none';
  });
}
document.querySelectorAll('.gl-tab').forEach(function(b){
  b.addEventListener('click',function(){
    cur=b.dataset.glCat||'';
    document.querySelectorAll('.gl-tab').forEach(function(x){x.classList.toggle('on',x===b)});
    apply();
  });
});
var inp=document.getElementById('glFilter');
if(inp) inp.addEventListener('input',function(){q=inp.value.trim().toLowerCase();apply()});
})();</script>'''

open('../glossary.html', 'w').write(page('glossary.html', '术语表', b, extra_js=js, notes=[
    call('note', '术语说明', '本术语表为 GROKstudy 研读整理，参照欧陆改革宗标准辞书与多特大会历史文献；涉及信经条文处均链接至本站对应条文与 CCI 原文。')
]))
print('glossary ok')
