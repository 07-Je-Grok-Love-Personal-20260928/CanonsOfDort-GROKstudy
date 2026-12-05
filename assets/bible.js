/* GROKstudy v5 — RCUV 2010 scripture popover (one at a time, touch bottom-sheet) */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s);
const pop=$('#refPop'), lab=$('#refPopLab'), body=$('#refPopBody'), closeBtn=$('#refPopX');
if(!pop) return;
let data=null, openEl=null, loadP=null, scrollY0=0, ignoreScrollUntil=0;
const stem=(location.pathname.split('/').pop()||'index.html').replace(/\.html?$/,'')||'index';
function fetchJSON(u){return fetch(u).then(r=>r.ok?r.json():Promise.reject())}
function load(){
  if(data) return Promise.resolve(data);
  if(loadP) return loadP;
  // per-page file first (only this page's verses); full file is the fallback
  loadP=fetchJSON('data/bible/'+stem+'.json').catch(()=>fetchJSON('data/bible-rcuv.json')).then(d=>{data=d;return d})
    .catch(()=>{data={verses:{},meta:{}};return data});
  return loadP;
}
// Lazy: nothing is fetched while the page loads. A hover/touch/focus on a reference starts the download.
['pointerover','touchstart','focusin'].forEach(ev=>document.addEventListener(ev,e=>{if(!data&&!loadP&&e.target.closest&&e.target.closest('.ref'))load()},{passive:true,capture:true}));

function renderKeys(keys){
  const v=(data&&data.verses)||{};
  const chunks=[];
  keys.forEach(k=>{
    const t=v[k];
    if(!t){chunks.push(`<p class="ref-miss"><b>${k}</b> <span>未能解析此节（本地经文库无此条）。</span></p>`);return;}
    const m=k.match(/^(.+?)(\d+):(\d+)$/);
    const label=m?`${m[1]} ${m[2]}:${m[3]}`:k;
    chunks.push(`<p class="ref-v"><b>${label}</b> ${t}</p>`);
  });
  return chunks.join('')||'<p class="ref-miss">没有可显示的经文。</p>';
}
function isPhone(){return matchMedia('(max-width:700px)').matches}
function place(anchor){
  pop.classList.toggle('sheet', isPhone());
  if(isPhone()){ pop.style.left=''; pop.style.top=''; pop.style.right=''; return; }
  const r=anchor.getBoundingClientRect(), vw=innerWidth, vh=innerHeight;
  pop.style.visibility='hidden'; pop.hidden=false;
  const pw=Math.min(420, vw-16), ph=pop.offsetHeight||200;
  let left=r.left, top=r.bottom+8;
  if(left+pw>vw-8) left=vw-pw-8;
  if(left<8) left=8;
  if(top+ph>vh-8 && r.top-ph-8>8) top=r.top-ph-8;
  if(top+ph>vh-8) top=Math.max(8, vh-ph-8);
  pop.style.left=left+'px'; pop.style.top=top+'px'; pop.style.right='auto';
  pop.style.visibility='';
}
function close(){
  pop.hidden=true; pop.classList.remove('sheet','in');
  if(openEl){openEl.classList.remove('on'); openEl.setAttribute('aria-expanded','false')}
  openEl=null;
}
function open(el){
  if(openEl===el){close();return;}
  close();
  openEl=el; el.classList.add('on'); el.setAttribute('aria-expanded','true');
  const keys=(el.getAttribute('data-ref')||'').split(',').filter(Boolean);
  lab.textContent=el.getAttribute('data-lab')||el.textContent.trim();
  scrollY0=window.scrollY||0;
  ignoreScrollUntil=performance.now()+400;
  // Show the popover only once its text is ready, so a bottom sheet never grows (no layout shift).
  let shown=false;
  const show=()=>{
    if(openEl!==el||shown) return; shown=true;
    body.innerHTML=renderKeys(keys);
    pop.hidden=false; place(el); pop.classList.add('in');
  };
  const slow=setTimeout(()=>{ if(openEl===el&&!shown){body.innerHTML='<p class="muted">载入经文…</p>';pop.hidden=false;place(el)} },500);
  load().then(()=>{clearTimeout(slow); if(openEl!==el) return; shown=false; show()});
}
document.addEventListener('click',e=>{
  const x=e.target.closest('#refPopX'); if(x){e.preventDefault();close();return;}
  const t=e.target.closest('.ref');
  if(t){e.preventDefault();e.stopPropagation();open(t);return;}
  if(!pop.hidden && !e.target.closest('#refPop')) close();
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&!pop.hidden){close();e.preventDefault();}
  if((e.key==='Enter'||e.key===' ') && e.target.classList&&e.target.classList.contains('ref')){e.preventDefault();open(e.target);}
});
addEventListener('resize',()=>{if(!pop.hidden&&openEl)place(openEl)},{passive:true});
addEventListener('scroll',()=>{
  if(pop.hidden||pop.classList.contains('sheet'))return;
  if(performance.now()<ignoreScrollUntil)return;
  const y=window.scrollY||0;
  if(Math.abs(y-scrollY0)<12)return;
  close();
},{passive:true});
})();
