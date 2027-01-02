/* GROKstudy · 多特信经 v5.0.0 — native-scroll first, work deferred to idle */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const root=document.documentElement,LS=localStorage;
const get=(k,d)=>{try{const v=LS.getItem(k);return v===null?d:v}catch(e){return d}},set=(k,v)=>{try{LS.setItem(k,v)}catch(e){}};
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const idle=window.requestIdleCallback||(f=>setTimeout(f,60));
/* ---------- settings popover ---------- */
const pops=[['#lgBtn','#lgPop']];
pops.forEach(([b,p])=>{const B=$(b),P=$(p);if(!B||!P)return;B.addEventListener('click',e=>{e.stopPropagation();const open=P.hidden;pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true});P.hidden=!open})});
document.addEventListener('click',e=>{if(!e.target.closest('.pop'))pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true});const dp=$('#dockPop'),fb=$('#dockFab');if(dp){dp.hidden=true;fb&&fb.setAttribute('aria-expanded','false')}if(innerWidth<1100)root.classList.remove('toc-open')}});
/* ---------- 2-dot launcher (themes + icon dock) ---------- */
const fab=$('#dockFab'), dockPop=$('#dockPop');
fab?.addEventListener('click',e=>{e.stopPropagation();if(!dockPop)return;closeNg();if(typeof closeCfg==='function')closeCfg();pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true});const open=dockPop.hidden;dockPop.hidden=!open;fab.setAttribute('aria-expanded',open?'true':'false')});
document.addEventListener('click',e=>{if(!e.target.closest('.dock')){if(dockPop){dockPop.hidden=true;fab&&fab.setAttribute('aria-expanded','false')}}});
$$('#dockPop [data-nav]').forEach(b=>b.addEventListener('click',()=>{
  const k=b.dataset.nav;
  if(k==='back') history.back();
  else if(k==='fwd') history.forward();
  else if(k==='top') (window.__lenis?window.__lenis.scrollTo(0):scrollTo({top:0,behavior:reduced?'auto':'smooth'}));
  else if(k==='bottom'){const y=document.documentElement.scrollHeight;window.__lenis?window.__lenis.scrollTo(y):scrollTo({top:y,behavior:reduced?'auto':'smooth'})}
  else if(k==='home') location.href='index.html';
  else if(k==='toc'){$('#tocBtn')?.click()}
  if(dockPop){dockPop.hidden=true;fab&&fab.setAttribute('aria-expanded','false')}
}));
function syncSet(){$$('.pal').forEach(b=>b.classList.toggle('on',b.dataset.pal===root.dataset.pal));$$('[data-mode]').forEach(b=>b.classList.toggle('on',b.dataset.mode===root.dataset.theme));
 $('#smoothBtn')?.classList.toggle('on',!!window.__lenis);$('#motionBtn')?.classList.toggle('on',!root.classList.contains('no-motion'))}
$$('.pal').forEach(b=>b.addEventListener('click',()=>{root.dataset.pal=b.dataset.pal;set('gs-pal',b.dataset.pal);syncSet();document.dispatchEvent(new Event('gs-theme'))}));
$$('[data-mode]').forEach(b=>b.addEventListener('click',()=>{root.dataset.theme=b.dataset.mode;set('gs-theme',b.dataset.mode);syncSet();document.dispatchEvent(new Event('gs-theme'))}));
let fs=parseFloat(get('gs-fs','16.5'));const setFs=v=>{fs=Math.max(13,Math.min(22,v));root.style.setProperty('--fs',fs+'px');set('gs-fs',fs)};
$('#fsUp')?.addEventListener('click',()=>setFs(fs+1));$('#fsDn')?.addEventListener('click',()=>setFs(fs-1));$('#fsRe')?.addEventListener('click',()=>setFs(16.5));
$('#motionBtn')?.addEventListener('click',()=>{const off=!root.classList.toggle('no-motion');set('gs-motion',off?'1':'0');if(!off)stopLenis();syncSet()});
$('#smoothBtn')?.addEventListener('click',()=>{if(window.__lenis){stopLenis();set('gs-smooth','0')}else{set('gs-smooth','1');startLenis()}});
/* ---------- Lenis: opt-in only (native scroll is the default; smoother under load) ---------- */
function startLenis(){
  if(window.__lenis||reduced||root.classList.contains('no-motion'))return syncSet();
  const go=()=>{
    window.__lenis=new Lenis({lerp:.14,wheelMultiplier:1,smoothWheel:true,anchors:{offset:-70},
      prevent:n=>!!n.closest&&!!n.closest('[data-lenis-prevent],.pop,.table-wrap,.imap,.imap-canvas,.leaflet-container,#map')});
    const raf=t=>{if(!window.__lenis)return;window.__lenis.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf);syncSet()};
  if(window.Lenis)return go();
  const s=document.createElement('script');s.src='vendor/lenis.min.js';s.onload=go;document.head.appendChild(s);
}
function stopLenis(){if(window.__lenis){window.__lenis.destroy();window.__lenis=null}syncSet()}
/* only start if the user previously enabled it — default is native scroll */
if(get('gs-smooth','0')==='1'&&matchMedia('(pointer:fine)').matches&&!reduced)addEventListener('load',()=>idle(startLenis));
/* ---------- TOC: nested, collapsible, resizable, scrollspy ---------- */
const tocList=$('#tocList'), tocEl=$('#toc');
const tocMin=200, tocMax=()=>Math.max(tocMin+40, Math.min(520, Math.floor(innerWidth*0.7)));
const applyTocW=w=>{w=Math.round(Math.max(tocMin, Math.min(tocMax(), +w||286)));root.style.setProperty('--tocw',w+'px');set('gs-tocw',w);return w};
{const saved=+get('gs-tocw',0); if(saved) applyTocW(saved)}
const handle=$('#tocResize');
if(handle&&tocEl){
  let x0=0,w0=286,pid=null;
  const widthNow=()=>parseFloat(getComputedStyle(root).getPropertyValue('--tocw'))||tocEl.getBoundingClientRect().width;
  const move=e=>{if(pid===null)return;applyTocW(w0+(e.clientX-x0))};
  const up=e=>{if(pid===null)return;pid=null;root.classList.remove('toc-drag');try{handle.releasePointerCapture(e.pointerId)}catch(ex){}};
  handle.addEventListener('pointerdown',e=>{e.preventDefault();pid=e.pointerId;x0=e.clientX;w0=widthNow();root.classList.add('toc-drag');handle.setPointerCapture(e.pointerId)});
  handle.addEventListener('pointermove',move);
  handle.addEventListener('pointerup',up);
  handle.addEventListener('pointercancel',up);
  handle.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();applyTocW(widthNow()+(e.key==='ArrowRight'?16:-16))}});
  addEventListener('resize',()=>{const w=widthNow();if(w>tocMax())applyTocW(w)},{passive:true});
}
let tocLinks=[];
if(tocList){
 tocList.addEventListener('click',e=>{
  const tw=e.target.closest('.toc-tw');
  if(tw){e.preventDefault();e.stopPropagation();const li=tw.closest('li');const on=li.classList.toggle('open');tw.setAttribute('aria-expanded',on?'true':'false');return}
 });
 const hs=$$('a[href^="#"]',tocList).map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
 tocLinks=$$('a[href^="#"]',tocList);const map=new Map();hs.forEach((h,i)=>{const box=h.closest('.art,.item,.tl,.mapscene')||h;map.set(box,i)});
 const vis=new Set();let pend=false,cur=-1;
 const revealToc=a=>{if(!a)return;let n=a.parentElement;while(n&&n!==tocList){if(n.matches&&n.matches('li')){n.classList.add('open');n.querySelector(':scope > .toc-tw')?.setAttribute('aria-expanded','true')}n=n.parentElement}};
 let swapping=false,queued=null;
 const applyFocus=a=>{
   const topLi=a.closest('#tocList > li'); if(!topLi||!tocList) return;
   [...tocList.children].forEach(li=>{
     if(li===topLi){li.classList.add('open');li.querySelector(':scope > .toc-tw')?.setAttribute('aria-expanded','true')}
     else {li.classList.remove('open');li.querySelector(':scope > .toc-tw')?.setAttribute('aria-expanded','false')}
   });
   revealToc(a);
   if(!$('#tocFilter')?.value && topLi!==tocList.firstElementChild) tocList.insertBefore(topLi, tocList.firstElementChild);
   if(tocEl) tocEl.scrollTop=0;
 };
 // The TOC is rebuilt while hidden (visibility) so the reorder is not a layout shift, then faded back in.
 const focusToc=a=>{
   if(!a||!tocList) return;
   const topLi=a.closest('#tocList > li');
   if(!topLi) return;
   if(!tocEl||tocEl.getBoundingClientRect().right<=1){applyFocus(a);return}
   if(swapping){queued=a;return}
   swapping=true;
   tocEl.classList.add('toc-swap');
   requestAnimationFrame(()=>requestAnimationFrame(()=>{
     applyFocus(queued||a);queued=null;
     requestAnimationFrame(()=>{tocEl.classList.remove('toc-swap');tocEl.classList.remove('toc-in');void tocEl.offsetWidth;tocEl.classList.add('toc-in');swapping=false});
   }));
 };
 const spy=new IntersectionObserver(es=>{es.forEach(e=>{const i=map.get(e.target);e.isIntersecting?vis.add(i):vis.delete(i)});if(!pend){pend=true;requestAnimationFrame(()=>{pend=false;if(!vis.size)return;const i=Math.min(...vis);if(i===cur)return;
  tocLinks[cur]?.classList.remove('active');cur=i;const a=tocLinks[i];a.classList.add('active');focusToc(a)})}},{rootMargin:'-64px 0px -55% 0px'});
 map.forEach((_,box)=>spy.observe(box));
 $('#tocFilter')?.addEventListener('input',e=>{
  const q=e.target.value.trim();
  $$('li',tocList).forEach(li=>{
    const hit=!q||li.textContent.includes(q);
    li.style.display=hit?'':'none';
    if(q&&hit){li.classList.add('open');let p=li.parentElement;while(p&&p!==tocList){if(p.matches&&p.matches('li')){p.style.display='';p.classList.add('open')}p=p.parentElement}}
  });
 });
 tocEl?.addEventListener('click',e=>{const a=e.target.closest('a');if(!a||a.closest('.site'))return;const h=a.getAttribute('href');if(h&&h.startsWith('#')){e.preventDefault();const t=document.getElementById(h.slice(1));if(t){window.__lenis?window.__lenis.scrollTo(t,{offset:-70}):t.scrollIntoView({behavior:reduced?'auto':'smooth'});history.replaceState(null,'',h)}}if(innerWidth<1100)root.classList.remove('toc-open')});
}
const wide=()=>innerWidth>=1100;
$('#tocBtn')?.addEventListener('click',()=>{const o=root.classList.toggle('toc-open');if(wide())set('gs-toc',o?'1':'0')});
$('#tocClose')?.addEventListener('click',()=>{root.classList.remove('toc-open');if(wide())set('gs-toc','0')});
$('.scrim')?.addEventListener('click',()=>root.classList.remove('toc-open'));
/* ---------- progress bar + to-top (passive + rAF) ---------- */
const pb=$('.progress i'),tt=$('.totop');let ticking=false,maxS=1;
const measure=()=>{maxS=Math.max(1,root.scrollHeight-innerHeight)};
addEventListener('resize',()=>{measure()},{passive:true});
/* measure once after layout; avoid ResizeObserver on the whole body (it fires during cv/reveal and costs style) */
idle(()=>{measure();if('ResizeObserver' in window){const ro=new ResizeObserver(()=>measure());ro.observe(document.getElementById('main')||document.body)}});
const onScroll=()=>{if(ticking)return;ticking=true;requestAnimationFrame(()=>{ticking=false;const y=scrollY;if(pb)pb.style.transform=`scaleX(${Math.min(1,y/maxS)})`;tt&&tt.classList.toggle('show',y>700)})};
addEventListener('scroll',onScroll,{passive:true});onScroll();
tt?.addEventListener('click',()=>window.__lenis?window.__lenis.scrollTo(0):scrollTo({top:0,behavior:reduced?'auto':'smooth'}));
/* ---------- reveal + counters ---------- */
/* Reveal only first screen with a generous pre-margin; once the user scrolls,
   snap the rest in (opacity transitions mid-scroll were a paint hitch on long pages). */
const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'200px 0px 200px 0px'});
$$('.rv').forEach(el=>rio.observe(el));
const revealRest=()=>{$$('.rv:not(.in)').forEach(el=>{el.classList.add('in');rio.unobserve(el)});root.classList.add('rv-done');};
addEventListener('scroll',revealRest,{once:true,passive:true});
addEventListener('pointerdown',revealRest,{once:true,passive:true});
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,n=+el.dataset.count;if(reduced||root.classList.contains('no-motion')){el.textContent=n;return}
 const st=performance.now(),f=t=>{const k=Math.min(1,(t-st)/1100);el.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}));
$$('[data-count]').forEach(el=>cio.observe(el));
/* ---------- active nav ---------- */
const here=location.pathname.split('/').pop()||'index.html';$$('.nav a').forEach(a=>{if(a.getAttribute('href')===here)a.classList.add('on')});
/* ---------- memorised toggles ---------- */
let mem={};try{mem=JSON.parse(get('gs-mem','{}'))||{}}catch(e){}
const saveMem=()=>set('gs-mem',JSON.stringify(mem));
$$('.memBtn').forEach(b=>{const on=!!mem[b.dataset.id];b.classList.toggle('on',on);b.textContent=on?'★ 已背':'☆ 已背';
 b.addEventListener('click',()=>{const id=b.dataset.id;mem[id]?delete mem[id]:mem[id]=1;saveMem();const o=!!mem[id];b.classList.toggle('on',o);b.textContent=o?'★ 已背':'☆ 已背'})});
$$('.prog').forEach(p=>{const k=p.dataset.head,t=+p.dataset.total,c=Object.keys(mem).filter(x=>x.startsWith(k+'-a')).length,pc=Math.round(c/t*100);
 p.querySelector('.pc').textContent=c;p.querySelector('b').textContent=pc+'%';requestAnimationFrame(()=>p.querySelector('.rf').style.setProperty('--off',100-pc))});
$('#memReset')?.addEventListener('click',()=>{if(confirm('确定清空本机的背诵进度？')){mem={};saveMem();location.reload()}});
/* ---------- TTS (constructed only on first use) ---------- */
function speak(text,btn){
  const synth=window.speechSynthesis;if(!synth){alert('此浏览器不支持朗读');return}
  if(synth.speaking){synth.cancel();const was=btn.classList.contains('on');$$('.tts.on').forEach(b=>b.classList.remove('on'));if(was)return}
  const u=new SpeechSynthesisUtterance(text);u.lang='zh-CN';u.rate=1;u.onend=()=>btn.classList.remove('on');btn.classList.add('on');synth.speak(u)}
/* ---------- keyword colouring / cloze (on demand only) ---------- */
const KW=[['拣选',1],['弃绝',1],['定旨',1],['美意',1],['基督',2],['宝血',2],['十字架',2],['救赎',2],['恩典',3],['圣灵',3],['重生',3],['呼召',3],['信心',4],['悔改',4],['保守',4],['确信',4],['圣约',5],['之约',5],['律法',5],['福音',5]];
const cmap=Object.fromEntries(KW),re=new RegExp('('+KW.map(k=>k[0]).join('|')+')','g');
function wrapKW(el){if(el.dataset.kw)return;el.dataset.kw=1;const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('sup,.kw,script,style,h2,h3,summary,button,.q,.ref')?2:1});const ns=[];while(w.nextNode())ns.push(w.currentNode);
 ns.forEach(n=>{re.lastIndex=0;if(!re.test(n.data))return;re.lastIndex=0;const f=document.createDocumentFragment();let last=0;n.data.replace(re,(m,_,i)=>{f.append(n.data.slice(last,i));const s=document.createElement('span');s.className='kw c'+cmap[m];s.textContent=m;f.append(s);last=i+m.length});f.append(n.data.slice(last));n.replaceWith(f)})}
$$('[data-toggle]').forEach(b=>b.addEventListener('click',()=>{const cls=b.dataset.toggle,t=document.getElementById(b.dataset.target)||$('main');
 if(cls==='kw-on'||cls==='cloze')wrapKW(t);const on=t.classList.toggle(cls);b.classList.toggle('on',on);if(cls==='cloze')$$('.kw',t).forEach(s=>s.classList.toggle('kp',on));$$('.show',t).forEach(x=>x.classList.remove('show'))}));
document.addEventListener('click',e=>{
 const b=e.target.closest('.tts');if(b){const tg=document.getElementById(b.dataset.target);if(tg){const c=tg.cloneNode(true);c.querySelectorAll('sup').forEach(s=>s.remove());speak(c.innerText,b)}return}
 const rb=e.target.closest('.reciteBtn');if(rb){const t=document.getElementById(rb.dataset.target)||$('main');rb.classList.toggle('on',t.classList.toggle('recite'));$$('.rtext.show',t).forEach(x=>x.classList.remove('show'));return}
 const r=e.target.closest('.recite .rtext');if(r){r.classList.toggle('show');return}
 const k=e.target.closest('.cloze .kp');if(k)k.classList.toggle('show');
});
syncSet();
/* ---------- v5.1.0: Topbar horizontal scroll cue ---------- */
const navWrap=$('.nav-wrap'),navEl=navWrap&&$('.nav',navWrap),navPrev=navWrap&&$('.nav-arr.prev',navWrap),navNext=navWrap&&$('.nav-arr.next',navWrap);
function updNav(){
  if(!navEl)return;
  const max=navEl.scrollWidth-navEl.clientWidth;
  const hasL=navEl.scrollLeft>4,hasR=max-navEl.scrollLeft>4;
  navWrap.classList.toggle('ov-l',hasL);navWrap.classList.toggle('ov-r',hasR);
  if(navPrev)navPrev.hidden=!hasL;if(navNext)navNext.hidden=!hasR;
}
if(navEl){
  navPrev?.addEventListener('click',()=>navEl.scrollBy({left:-220,behavior:'smooth'}));
  navNext?.addEventListener('click',()=>navEl.scrollBy({left:220,behavior:'smooth'}));
  navEl.addEventListener('scroll',updNav,{passive:true});
  window.addEventListener('resize',updNav,{passive:true});
  const onA=$('.on',navEl);if(onA)onA.scrollIntoView({inline:'nearest',block:'nearest'});
  requestAnimationFrame(updNav);
}

/* ---------- v5.1.0: Switchable 5-mode Icon Memory Maps ---------- */
$$('.mmap').forEach(mp=>{
  const tabs=$$('.mm-tab',mp),cats=$$('.mm-cat',mp),tiles=$$('.mm-tile',mp),revBtn=$('.mm-cov-all',mp);
  tabs.forEach(tb=>tb.addEventListener('click',()=>{
    const m=tb.dataset.mmMode;mp.dataset.mode=m;
    tabs.forEach(x=>{const on=x===tb;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});
    if(m!=='cat')tiles.forEach(t=>t.classList.remove('dim'));
  }));
  cats.forEach(cb=>cb.addEventListener('click',()=>{
    const c=cb.dataset.mmCat||'';cats.forEach(x=>x.classList.toggle('on',x===cb));
    tiles.forEach(t=>t.classList.toggle('dim',!!c&&t.dataset.cat!==c));
  }));
  tiles.forEach(t=>t.addEventListener('click',e=>{
    if(mp.dataset.mode==='cover'&&!t.classList.contains('rev')){e.preventDefault();t.classList.add('rev')}
  }));
  revBtn?.addEventListener('click',()=>{
    const allRev=tiles.every(t=>t.classList.contains('rev'));
    tiles.forEach(t=>t.classList.toggle('rev',!allRev));
    revBtn.textContent=allRev?'👁 全部显示':'🙈 全部遮盖';
  });
});

/* ---------- v5.1.0: Diagram Tap-to-Zoom Lightbox ---------- */
const lb=$('#lb'),lbImg=$('#lbImg'),lbTitle=$('#lbTitle');let lbScale=1;
function openLb(img,title){
  if(!lb||!lbImg)return;
  lbScale=1;lbImg.src=img.currentSrc||img.src;lbImg.alt=img.alt||'';lbImg.style.transform='scale(1)';
  if(lbTitle)lbTitle.textContent=title||img.alt||'示意图放大查看';
  lb.hidden=false;document.body.style.overflow='hidden';
}
function closeLb(){if(!lb)return;lb.hidden=true;document.body.style.overflow=''}
$$('.mm[data-zoom] .mm-in img').forEach(img=>{
  img.addEventListener('click',()=>{
    const cap=img.closest('.mm')?.querySelector('figcaption')?.textContent||'示意图';
    openLb(img,cap);
  });
});
$('#lbIn')?.addEventListener('click',()=>{lbScale=Math.min(3,+(lbScale+0.35).toFixed(2));lbImg.style.transform='scale('+lbScale+')'});
$('#lbOut')?.addEventListener('click',()=>{lbScale=Math.max(0.5,+(lbScale-0.35).toFixed(2));lbImg.style.transform='scale('+lbScale+')'});
$('#lbReset')?.addEventListener('click',()=>{lbScale=1;lbImg.style.transform='scale(1)'});
$('#lbClose')?.addEventListener('click',closeLb);
lb?.addEventListener('click',e=>{if(e.target===lb||e.target.id==='lbStage')closeLb()});

/* ---------- v5.1.0: Site-wide Search Modal (lazy-loaded index) ---------- */
const srchM=$('#srchModal'),srchIn=$('#srchIn'),srchRes=$('#srchRes'),srchMeta=$('#srchMeta');
let srchData=null,srchLoading=false;
async function loadSrch(){
  if(srchData||srchLoading)return;
  srchLoading=true;if(srchMeta)srchMeta.textContent='正在加载全站索引…';
  try{const r=await fetch('data/search-index.json');srchData=await r.json();if(srchMeta)srchMeta.textContent='共索引 '+srchData.length+' 条内容，输入关键词即刻检索'}
  catch(e){if(srchMeta)srchMeta.textContent='索引加载失败，请刷新重试'}
  srchLoading=false;if(srchIn&&srchIn.value.trim())runSrch(srchIn.value);
}
function escH(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function hi(txt,qs){
  let h=escH(txt);
  qs.forEach(q=>{if(!q)return;const r=new RegExp('('+q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');h=h.replace(r,'<mark>$1</mark>')});
  return h;
}
function runSrch(raw){
  if(!srchRes||!srchMeta)return;
  const q=raw.trim();
  if(!q){srchRes.innerHTML='';srchMeta.textContent=srchData?('共索引 '+srchData.length+' 条内容，输入关键词即刻检索'):'输入关键词检索全站';return}
  if(!srchData){loadSrch();return}
  const qs=q.toLowerCase().split(/\s+/).filter(Boolean);
  const hits=[];
  for(const it of srchData){
    const hay=(it.t+' '+it.b+' '+it.c).toLowerCase();
    if(qs.every(w=>hay.includes(w))){
      const score=(it.t.toLowerCase().includes(qs[0])?3:0)+((it.u||'').startsWith('glossary.html')?1:0);
      hits.push({it,score});
    }
  }
  hits.sort((a,b)=>b.score-a.score);
  const top=hits.slice(0,40);
  srchMeta.textContent='找到 '+hits.length+' 条匹配'+(hits.length>40?'（显示前 40 条）':'');
  srchRes.innerHTML=top.map(({it})=>`<a class="srch-item" href="${it.u}"><div class="srch-it-h"><span class="badge">${escH(it.c)}</span><span>${hi(it.t,qs)}</span></div>${it.b?`<div class="srch-it-b">${hi(it.b.slice(0,140),qs)}</div>`:''}</a>`).join('')||'<p class="muted" style="padding:12px">未找到匹配内容，请换个关键词试试。</p>';
}
function openSrch(){if(!srchM)return;srchM.hidden=false;loadSrch();setTimeout(()=>srchIn?.focus(),30)}
function closeSrch(){if(!srchM)return;srchM.hidden=true}
$('#srchBtn')?.addEventListener('click',openSrch);
$('#srchClose')?.addEventListener('click',closeSrch);
srchM?.addEventListener('click',e=>{if(e.target===srchM)closeSrch()});
srchIn?.addEventListener('input',e=>runSrch(e.target.value));
document.addEventListener('keydown',e=>{
  if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSrch()}
  else if(e.key==='/'&&!/INPUT|TEXTAREA/.test(document.activeElement?.tagName||'')){e.preventDefault();openSrch()}
  else if(e.key==='Escape'){closeSrch();closeLb();closeNg();if(typeof closeCfg==='function')closeCfg()}
});

/* ---------- v7.1.0: Bulletproof Portaled Topbar Dropdowns (HB v15-aligned, never clipped on mobile/Safari) ---------- */
const ngs=$$('.ng'),ddMap=new WeakMap(),topbarEl=$('.topbar');
let activeNg=null;
ngs.forEach(g=>{const d=$('.ndd',g);if(d)ddMap.set(g,d)});
function placeDd(g){
  const b=$('.ngb',g),d=ddMap.get(g);
  if(!b||!d)return;
  const r=b.getBoundingClientRect(),tb=topbarEl?topbarEl.getBoundingClientRect().bottom:56;
  const w=Math.min(340,innerWidth-16);
  const left=Math.max(8,Math.min(r.left,innerWidth-w-8));
  d.style.setProperty('--ddx',Math.round(left)+'px');
  d.style.setProperty('--ddy',Math.round(Math.max(tb+4,r.bottom+4))+'px');
  d.style.width=w+'px';
}
function closeNg(except){
  ngs.forEach(g=>{
    if(g===except)return;
    const d=ddMap.get(g);
    if(g.classList.contains('open')||(d&&d.classList.contains('open'))){
      g.classList.remove('open');
      $('.ngb',g)?.setAttribute('aria-expanded','false');
      if(d){d.classList.remove('open');if(d.parentNode!==g)g.appendChild(d)}
    }
  });
  if(!except)activeNg=null;
}
function openNg(g){
  closeNg(g);
  if(typeof closeCfg==='function')closeCfg()
  if(dockPop){dockPop.hidden=true;fab?.setAttribute('aria-expanded','false')}
  const b=$('.ngb',g),d=ddMap.get(g);
  if(!b||!d)return;
  try{b.scrollIntoView({inline:'nearest',block:'nearest'})}catch(e){}
  if(d.parentNode!==document.body)document.body.appendChild(d);
  placeDd(g);
  g.classList.add('open');
  d.classList.add('open');
  b.setAttribute('aria-expanded','true');
  activeNg=g;
}
ngs.forEach(g=>{
  const b=$('.ngb',g);
  b?.addEventListener('click',e=>{e.stopPropagation();g.classList.contains('open')?closeNg():openNg(g)});
});
document.addEventListener('click',e=>{if(!e.target.closest('.ng,.ndd'))closeNg()});
window.addEventListener('resize',()=>{if(activeNg)placeDd(activeNg)},{passive:true});

/* ---------- v6.0.0: TOC Level Expand/Collapse (1级 / 2级 / 3级 / 全部) ---------- */
const lvBtns=$$('.toclv button');
function setTocLv(lv,save){
  $$('#tocList li').forEach(li=>{
    if(!li.querySelector(':scope > .toc-sub'))return;
    const isL1=li.classList.contains('tl1'),isL2=li.classList.contains('tl2');
    const open=lv>=9||(lv===3&&(isL1||isL2))||(lv===2&&isL1);
    li.classList.toggle('open',open);
    const tw=li.querySelector(':scope > .toc-tw');
    if(tw)tw.setAttribute('aria-expanded',open?'true':'false');
  });
  lvBtns.forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.lv===lv)));
  if(save)try{localStorage.setItem('gs-toclv',String(lv))}catch(e){}
}
lvBtns.forEach(b=>b.addEventListener('click',()=>setTocLv(+b.dataset.lv,true)));
try{const savedLv=+localStorage.getItem('gs-toclv');if(savedLv)setTocLv(savedLv,false)}catch(e){}

/* ---------- v8.0.0: Unified Top-Right Settings Panel (16 Themes, 12x12 Marking, 6 Bible Sources, Reading Aids) ---------- */
const cfgBtn=$('#cfgBtn'),cfgPop=$('#cfgPop'),ruler=$('#focusRuler');
const MK_ORDER=['pastel','ink','pill','editorial','pen','typo','morandi','flash','rubric','glow','sermon','underline','off'];
const DARK_TH={midnight:1,rembrandt:1,obsidian:1,pine:1};

function closeCfg(){
  if(cfgPop){cfgPop.hidden=true;cfgBtn?.setAttribute('aria-expanded','false')}
}
function openCfg(){
  closeNg();
  if(dockPop){dockPop.hidden=true;fab?.setAttribute('aria-expanded','false')}
  if(!cfgPop)return;
  if(cfgPop.parentNode!==document.body)document.body.appendChild(cfgPop);
  cfgPop.hidden=false;
  cfgBtn?.setAttribute('aria-expanded','true');
  syncCfgUI();
}
cfgBtn?.addEventListener('click',e=>{
  e.stopPropagation();
  if(!cfgPop)return;
  cfgPop.hidden?openCfg():closeCfg();
});
document.addEventListener('click',e=>{
  if(cfgPop&&!cfgPop.hidden&&!e.target.closest('#cfgPop,#cfgBtn'))closeCfg();
});

// Tabs inside #cfgPop
$$('.cfg-tab').forEach(t=>t.addEventListener('click',()=>{
  const k=t.dataset.ctab;
  $$('.cfg-tab').forEach(x=>{const on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',String(on))});
  $$('.cfg-pane').forEach(p=>p.classList.toggle('on',p.dataset.cpane===k));
}));

// 16 Curated Themes
function setTheme(id,save){
  const mode=DARK_TH[id]?'dark':'light';
  root.dataset.pal=id;
  root.dataset.theme=mode;
  if(save){set('gs-pal',id);set('gs-theme',mode)}
  $$('.th-btn').forEach(b=>b.classList.toggle('on',b.dataset.th===id));
  document.dispatchEvent(new Event('gs-theme'));
}
$$('.th-btn').forEach(b=>b.addEventListener('click',()=>setTheme(b.dataset.th,true)));

// 12+1 Marking Styles & 12 Marking Palettes
function setMkStyle(st,save){
  if(!MK_ORDER.includes(st))st='pastel';
  root.dataset.mkstyle=st;
  $$('.mk-opt').forEach(b=>b.classList.toggle('on',b.dataset.mk===st));
  if(save)set('gs-mkstyle',st);
}
function setMkPal(pl,save){
  root.dataset.mkpal=pl||'reformed';
  $$('.mkp-btn').forEach(b=>b.classList.toggle('on',b.dataset.mkp===root.dataset.mkpal));
  if(save)set('gs-mkpal',root.dataset.mkpal);
}
$$('.mk-opt').forEach(b=>b.addEventListener('click',()=>setMkStyle(b.dataset.mk,true)));
$$('.mkp-btn').forEach(b=>b.addEventListener('click',()=>setMkPal(b.dataset.mkp,true)));

// 6 Bible Sources
$$('.bsrc-btn').forEach(b=>b.addEventListener('click',()=>{
  const id=b.dataset.bsrc;
  set('gs-bsrc',id);
  if(window.__setBibleSource)window.__setBibleSource(id);
  $$('.bsrc-btn').forEach(x=>x.classList.toggle('on',x.dataset.bsrc===id));
}));

// Reading Aids (Line height, Letter spacing, Focus ruler, Progress bar, Recite all, Mem reset)
$$('[data-lh]').forEach(b=>b.addEventListener('click',()=>{
  root.style.setProperty('--lh',b.dataset.lh);set('gs-lh',b.dataset.lh);
  $$('[data-lh]').forEach(x=>x.classList.toggle('on',x===b));
}));
$$('[data-ls]').forEach(b=>b.addEventListener('click',()=>{
  root.style.setProperty('--ls',b.dataset.ls);set('gs-ls',b.dataset.ls);
  $$('[data-ls]').forEach(x=>x.classList.toggle('on',x===b));
}));
function updateRuler(on){
  root.classList.toggle('ruler-on',on);
  if(ruler)ruler.hidden=!on;
  $('#rulerBtn')?.classList.toggle('on',on);
  set('gs-ruler',on?'1':'0');
}
$('#rulerBtn')?.addEventListener('click',()=>updateRuler(!root.classList.contains('ruler-on')));
document.addEventListener('pointermove',e=>{
  if(ruler&&!ruler.hidden)ruler.style.top=Math.max(56,Math.min(innerHeight-56,e.clientY-24))+'px';
},{passive:true});

$('#progBtn')?.addEventListener('click',()=>{
  const off=root.classList.toggle('no-prog');
  set('gs-prog',off?'0':'1');
  $('#progBtn')?.classList.toggle('on',!off);
});
$('#reciteAllBtn')?.addEventListener('click',()=>{
  const m=$('main');if(!m)return;
  const on=m.classList.toggle('recite');
  $('#reciteAllBtn')?.classList.toggle('on',on);
});
function refreshMemCnt(){
  let n=0;try{const d=JSON.parse(get('gs-mem','{}'));n=Object.values(d).filter(Boolean).length}catch(e){}
  const el=$('#memCnt');if(el)el.textContent=String(n);
}
$('#memResetBtn')?.addEventListener('click',()=>{
  set('gs-mem','{}');
  $$('.memBtn.on').forEach(b=>{b.classList.remove('on');b.textContent='☆ 已背'});
  refreshMemCnt();
});
document.addEventListener('click',e=>{if(e.target.closest('.memBtn'))setTimeout(refreshMemCnt,30)});

function syncCfgUI(){
  $$('.th-btn').forEach(b=>b.classList.toggle('on',b.dataset.th===(root.dataset.pal||'dawn')));
  $$('.mk-opt').forEach(b=>b.classList.toggle('on',b.dataset.mk===(root.dataset.mkstyle||'pastel')));
  $$('.mkp-btn').forEach(b=>b.classList.toggle('on',b.dataset.mkp===(root.dataset.mkpal||'reformed')));
  const bs=get('gs-bsrc','rcuv-local');
  $$('.bsrc-btn').forEach(b=>b.classList.toggle('on',b.dataset.bsrc===bs));
  const lh=get('gs-lh','1.9'),ls=get('gs-ls','0.015em');
  $$('[data-lh]').forEach(b=>b.classList.toggle('on',b.dataset.lh===lh));
  $$('[data-ls]').forEach(b=>b.classList.toggle('on',b.dataset.ls===ls));
  const rOn=root.classList.contains('ruler-on');
  if(ruler)ruler.hidden=!rOn;
  $('#rulerBtn')?.classList.toggle('on',rOn);
  $('#progBtn')?.classList.toggle('on',!root.classList.contains('no-prog'));
  $('#smoothBtn')?.classList.toggle('on',!!window.__lenis);
  $('#motionBtn')?.classList.toggle('on',!root.classList.contains('no-motion'));
  refreshMemCnt();
}
syncCfgUI();

// Keyboard shortcuts: M cycles marking styles, Esc closes settings
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){closeCfg();return}
  if(/INPUT|TEXTAREA/.test(document.activeElement?.tagName||''))return;
  if((e.key==='m'||e.key==='M')&&!e.ctrlKey&&!e.metaKey&&!e.altKey){
    e.preventDefault();
    const cur=root.dataset.mkstyle||'pastel';
    const next=MK_ORDER[(MK_ORDER.indexOf(cur)+1)%MK_ORDER.length];
    setMkStyle(next,true);
  }
});

requestAnimationFrame(()=>requestAnimationFrame(()=>root.classList.add('ready')));
})();
