# -*- coding: utf-8 -*-
import html as H
from common import page, sec, mk, call
from content_heads import HEADS, ART, REJ

ORDER = ['h1', 'h2', 'h34', 'h5']
ROM = {'h1': 'I', 'h2': 'II', 'h34': 'III/IV', 'h5': 'V'}
CN = ['一','二','三','四','五','六','七','八','九','十']

total_art = sum(len(ART[k]) for k in ORDER)
total_rej = sum(len(REJ[k]) for k in ORDER)

# Compact top filter/lookup bar (no bulky hero!)
b = f'''<div class="ess-bar glass">
  <div class="ess-tabs" role="tablist" aria-label="筛选教义项">
    <button type="button" class="tb on" data-ef="all">全部 {total_art}+{total_rej}</button>
    <button type="button" class="tb" data-ef="h1">👑 第一项 18+9</button>
    <button type="button" class="tb" data-ef="h2">✝️ 第二项 9+7</button>
    <button type="button" class="tb" data-ef="h34">🕊️ 第三四项 17+9</button>
    <button type="button" class="tb" data-ef="h5">🛡️ 第五项 15+9</button>
    <a class="tb" href="analysis.html">🔬 深度分析</a>
  </div>
  <input id="essQ" class="ess-q" type="search" placeholder="🔍 搜条文 / 错谬 / 记忆钩 / 关键词…" aria-label="筛选多特条文">
</div>'''

for hk in ORDER:
    h = HEADS[hk]
    rom = ROM[hk]
    slug = h['slug']
    c = h['color']
    arts = ART[hk]
    rejs = REJ[hk]

    # 3-sentence essence strip
    c3 = ''.join(f'<li>{mk(x)}</li>' for x in h['core3'])
    head_intro = (
        f'<div class="ess-head glass" style="--c:{c}" data-eh="{hk}">'
        f'<div class="eh-top"><span class="eh-badge" style="--c:{c}">{h["tulip"]} · {h["no"]}</span>'
        f'<span class="eh-who">🙏 {h["who"]} · <b>{h["verb"]}</b></span>'
        f'<a class="pos-lk" href="{slug}.html">精读本项全部正文 ➡</a></div>'
        f'<ol class="eh-c3">{c3}</ol>'
        f'</div>'
    )

    # All positive articles: compact full-width rows with one-line core + memory hook
    rows = []
    for num in sorted(arts.keys()):
        a = arts[num]
        hook_h = f'<span class="ess-hook">{H.escape(a["m"])}</span>' if a.get('m') else ''
        rows.append(
            f'<div class="ess-row" data-eh="{hk}" style="--c:{c}">'
            f'<a class="ess-n" href="{slug}.html#{hk}-a{num}">{rom}.{num}</a>'
            f'<span class="ess-k">{mk(a["k"])}</span>'
            f'{hook_h}'
            f'</div>'
        )

    # All rejections in a clean collapsible block
    r_rows = []
    for idx, (err, ans) in enumerate(rejs, 1):
        cn = CN[idx-1] if idx <= len(CN) else str(idx)
        r_rows.append(
            f'<div class="ess-rrow" data-eh="{hk}">'
            f'<a class="ess-rn" href="{slug}.html#rejection">错谬{cn}</a>'
            f'<span class="ess-re">✗ {mk(err)}</span>'
            f'<span class="ess-ra">✓ {mk(ans)}</span>'
            f'</div>'
        )
    rej_box = (
        f'<details class="ess-rej glass" data-eh="{hk}">'
        f'<summary>🛡️ {h["no"]}错谬反驳（{len(rejs)} 条速查）</summary>'
        f'<div class="ess-rlist">{"".join(r_rows)}</div>'
        f'</details>'
    )

    b += sec(
        f'ess-{hk}',
        h['icon'],
        f'{h["no"]} · {h["short"]}',
        head_intro + f'<div class="ess-list glass" data-eh="{hk}">{"".join(rows)}</div>' + rej_box
    )

b += '<nav class="pager"><a class="glass" href="analysis.html"><small>结构全景</small>🔬 深度分析（圣约 · 抗辩对照 · 思维导图） ➡</a><a class="glass r" href="head1.html"><small>逐条精读</small>👑 第一项 · 无条件拣选 ➡</a></nav>'

extra_js = '''<script>
(function(){
  const tabs=document.querySelectorAll('.ess-tabs button[data-ef]');
  const qIn=document.getElementById('essQ');
  let cur='all';
  function apply(){
    const q=(qIn?.value||'').trim().toLowerCase();
    document.querySelectorAll('main > section[id^="s-ess-"]').forEach(sec=>{
      const hk=sec.id.replace('s-ess-','');
      const headOk=(cur==='all'||cur===hk);
      if(!headOk){sec.hidden=true;return;}
      let any=false;
      sec.querySelectorAll('.ess-row,.ess-rrow').forEach(r=>{
        const ok=!q||r.textContent.toLowerCase().includes(q);
        r.hidden=!ok;
        if(ok)any=true;
      });
      if(q&&any)sec.querySelectorAll('details.ess-rej').forEach(d=>d.open=true);
      sec.hidden=!!(q&&!any);
    });
  }
  tabs.forEach(t=>t.addEventListener('click',()=>{
    cur=t.dataset.ef;
    tabs.forEach(x=>x.classList.toggle('on',x===t));
    apply();
  }));
  qIn?.addEventListener('input',apply);
})();
</script>'''

notes = [
    call('note','五项总览说明','本页为《多特信经》59 条正面教义与 34 条错谬反驳的速查与背诵入口；点击任意条目即直达对应教义页的 CCI 逐字原文、解析与应用。结构全景、圣约骨架与 1610《抗辩书》全文对照见「1.2 深度分析」。'),
]
open('../index.html', 'w', encoding='utf-8').write(
    page('index.html', '五项总览', b, extra_js=extra_js, desc='多特信经五项总览：59 条正面教义与 34 条错谬反驳速查背诵', notes=notes)
)
print('index (1.1 五项总览) ok')
