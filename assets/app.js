/* GROKstudy · 多特信经 v2.0.0 — lean runtime: IntersectionObserver everywhere, rAF-throttled passive listeners, lazy Leaflet/Lenis */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const root=document.documentElement,LS=localStorage;
const get=(k,d)=>{try{const v=LS.getItem(k);return v===null?d:v}catch(e){return d}},set=(k,v)=>{try{LS.setItem(k,v)}catch(e){}};
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const idle=window.requestIdleCallback||(f=>setTimeout(f,60));
/* ---------- settings popover ---------- */
const pops=[['#setBtn','#setPop'],['#lgBtn','#lgPop']];
pops.forEach(([b,p])=>{const B=$(b),P=$(p);if(!B||!P)return;B.addEventListener('click',e=>{e.stopPropagation();const open=P.hidden;pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true});P.hidden=!open})});
document.addEventListener('click',e=>{if(!e.target.closest('.pop'))pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){pops.forEach(([,q])=>{const Q=$(q);if(Q)Q.hidden=true});if(innerWidth<1100)root.classList.remove('toc-open')}});
function syncSet(){$$('.pal').forEach(b=>b.classList.toggle('on',b.dataset.pal===root.dataset.pal));$$('[data-mode]').forEach(b=>b.classList.toggle('on',b.dataset.mode===root.dataset.theme));
 $('#smoothBtn')?.classList.toggle('on',!!window.__lenis);$('#motionBtn')?.classList.toggle('on',!root.classList.contains('no-motion'))}
$$('.pal').forEach(b=>b.addEventListener('click',()=>{root.dataset.pal=b.dataset.pal;set('gs-pal',b.dataset.pal);syncSet()}));
$$('[data-mode]').forEach(b=>b.addEventListener('click',()=>{root.dataset.theme=b.dataset.mode;set('gs-theme',b.dataset.mode);syncSet()}));
let fs=parseFloat(get('gs-fs','16.5'));const setFs=v=>{fs=Math.max(13,Math.min(22,v));root.style.setProperty('--fs',fs+'px');set('gs-fs',fs)};
$('#fsUp')?.addEventListener('click',()=>setFs(fs+1));$('#fsDn')?.addEventListener('click',()=>setFs(fs-1));$('#fsRe')?.addEventListener('click',()=>setFs(16.5));
$('#motionBtn')?.addEventListener('click',()=>{const off=!root.classList.toggle('no-motion');set('gs-motion',off?'1':'0');if(!off)stopLenis();syncSet()});
$('#smoothBtn')?.addEventListener('click',()=>{if(window.__lenis){stopLenis();set('gs-smooth','0')}else{set('gs-smooth','1');startLenis()}});
/* ---------- Lenis smooth scroll (lazy, desktop pointer only, respects reduced motion) ---------- */
function startLenis(){if(window.__lenis||reduced||root.classList.contains('no-motion'))return syncSet();
 const go=()=>{window.__lenis=new Lenis({lerp:.11,wheelMultiplier:1,smoothWheel:true,anchors:{offset:-70},prevent:n=>!!n.closest&&!!n.closest('[data-lenis-prevent],.pop,.table-wrap,#map')});
  const raf=t=>{if(!window.__lenis)return;window.__lenis.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf);syncSet()};
 if(window.Lenis)return go();const s=document.createElement('script');s.src='vendor/lenis.min.js';s.onload=go;document.head.appendChild(s)}
function stopLenis(){if(window.__lenis){window.__lenis.destroy();window.__lenis=null}syncSet()}
if(get('gs-smooth','1')!=='0'&&matchMedia('(pointer:fine)').matches&&!reduced)addEventListener('load',()=>idle(startLenis));
/* ---------- TOC + scrollspy ---------- */
const tocList=$('#tocList');let tocLinks=[];
if(tocList){
 const hs=$$('a',tocList).map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
 tocLinks=$$('a',tocList);const map=new Map();hs.forEach((h,i)=>{const box=h.closest('.art,.item,.tl')||h;map.set(box,i)});
 const vis=new Set();let pend=false,cur=-1;
 const spy=new IntersectionObserver(es=>{es.forEach(e=>{const i=map.get(e.target);e.isIntersecting?vis.add(i):vis.delete(i)});if(!pend){pend=true;requestAnimationFrame(()=>{pend=false;if(!vis.size)return;const i=Math.min(...vis);if(i===cur)return;
  tocLinks[cur]?.classList.remove('active');cur=i;const a=tocLinks[i];a.classList.add('active');if(root.classList.contains('toc-open')){const t=$('#toc'),r=a.offsetTop-t.clientHeight/2;if(Math.abs(t.scrollTop-r)>t.clientHeight/3)t.scrollTo({top:r})}})}},{rootMargin:'-64px 0px -55% 0px'});
 map.forEach((_,box)=>spy.observe(box));
 $('#tocFilter')?.addEventListener('input',e=>{const q=e.target.value.trim();$$('li',tocList).forEach(li=>li.style.display=!q||li.textContent.includes(q)?'':'none')});
 $('#toc').addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href');if(h.startsWith('#')){e.preventDefault();const t=document.getElementById(h.slice(1));if(t){window.__lenis?window.__lenis.scrollTo(t,{offset:-70}):t.scrollIntoView({behavior:reduced?'auto':'smooth'});history.replaceState(null,'',h)}}if(innerWidth<1100)root.classList.remove('toc-open')});
}
const wide=()=>innerWidth>=1100;
$('#tocBtn')?.addEventListener('click',()=>{const o=root.classList.toggle('toc-open');if(wide())set('gs-toc',o?'1':'0')});
$('#tocClose')?.addEventListener('click',()=>{root.classList.remove('toc-open');if(wide())set('gs-toc','0')});
$('.scrim')?.addEventListener('click',()=>root.classList.remove('toc-open'));
/* ---------- progress bar + to-top (passive + rAF) ---------- */
const pb=$('.progress i'),tt=$('.totop');let ticking=false,maxS=1;
const measure=()=>{maxS=Math.max(1,root.scrollHeight-innerHeight)};measure();addEventListener('resize',()=>{measure()},{passive:true});
if('ResizeObserver' in window)new ResizeObserver(()=>measure()).observe(document.body);
const onScroll=()=>{if(ticking)return;ticking=true;requestAnimationFrame(()=>{ticking=false;const y=scrollY;if(pb)pb.style.transform=`scaleX(${Math.min(1,y/maxS)})`;tt&&tt.classList.toggle('show',y>700)})};
addEventListener('scroll',onScroll,{passive:true});onScroll();
tt?.addEventListener('click',()=>window.__lenis?window.__lenis.scrollTo(0):scrollTo({top:0,behavior:reduced?'auto':'smooth'}));
/* ---------- reveal + counters ---------- */
const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'0px 0px -5% 0px'});
$$('.rv').forEach(el=>rio.observe(el));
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
/* ---------- TTS ---------- */
const synth=window.speechSynthesis;
function speak(text,btn){if(!synth){alert('此浏览器不支持朗读');return}
 if(synth.speaking){synth.cancel();const was=btn.classList.contains('on');$$('.tts.on').forEach(b=>b.classList.remove('on'));if(was)return}
 const u=new SpeechSynthesisUtterance(text);u.lang='zh-CN';u.rate=1;u.onend=()=>btn.classList.remove('on');btn.classList.add('on');synth.speak(u)}
/* ---------- keyword colouring / cloze (on demand only) ---------- */
const KW=[['拣选',1],['弃绝',1],['定旨',1],['美意',1],['基督',2],['宝血',2],['十字架',2],['救赎',2],['恩典',3],['圣灵',3],['重生',3],['呼召',3],['信心',4],['悔改',4],['保守',4],['确信',4],['圣约',5],['之约',5],['律法',5],['福音',5]];
const cmap=Object.fromEntries(KW),re=new RegExp('('+KW.map(k=>k[0]).join('|')+')','g');
function wrapKW(el){if(el.dataset.kw)return;el.dataset.kw=1;const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('sup,.kw,script,style,h2,h3,summary,button,.q')?2:1});const ns=[];while(w.nextNode())ns.push(w.currentNode);
 ns.forEach(n=>{re.lastIndex=0;if(!re.test(n.data))return;re.lastIndex=0;const f=document.createDocumentFragment();let last=0;n.data.replace(re,(m,_,i)=>{f.append(n.data.slice(last,i));const s=document.createElement('span');s.className='kw c'+cmap[m];s.textContent=m;f.append(s);last=i+m.length});f.append(n.data.slice(last));n.replaceWith(f)})}
$$('[data-toggle]').forEach(b=>b.addEventListener('click',()=>{const cls=b.dataset.toggle,t=document.getElementById(b.dataset.target)||$('main');
 if(cls==='kw-on'||cls==='cloze')wrapKW(t);const on=t.classList.toggle(cls);b.classList.toggle('on',on);if(cls==='cloze')$$('.kw',t).forEach(s=>s.classList.toggle('kp',on));$$('.show',t).forEach(x=>x.classList.remove('show'))}));
document.addEventListener('click',e=>{
 const b=e.target.closest('.tts');if(b){const tg=document.getElementById(b.dataset.target);if(tg){const c=tg.cloneNode(true);c.querySelectorAll('sup').forEach(s=>s.remove());speak(c.innerText,b)}return}
 const rb=e.target.closest('.reciteBtn');if(rb){const t=document.getElementById(rb.dataset.target)||$('main');rb.classList.toggle('on',t.classList.toggle('recite'));$$('.rtext.show',t).forEach(x=>x.classList.remove('show'));return}
 const r=e.target.closest('.recite .rtext');if(r){r.classList.toggle('show');return}
 const k=e.target.closest('.cloze .kp');if(k)k.classList.toggle('show');
});
/* ---------- lazy Leaflet map ---------- */
const mapEl=$('#map');
if(mapEl&&window.initMap){let loaded=false;const load=()=>{if(loaded)return;loaded=true;const l=document.createElement('link');l.rel='stylesheet';l.href='vendor/leaflet.css';document.head.appendChild(l);
 const s=document.createElement('script');s.src='vendor/leaflet.js';s.onload=()=>window.initMap();document.head.appendChild(s)};
 $('#mapLoad')?.addEventListener('click',load);const mo=new IntersectionObserver(es=>{if(es[0].isIntersecting){mo.disconnect();idle(load)}},{rootMargin:'300px 0px'});mo.observe(mapEl)}
syncSet();
requestAnimationFrame(()=>requestAnimationFrame(()=>root.classList.add('ready')));
})();
