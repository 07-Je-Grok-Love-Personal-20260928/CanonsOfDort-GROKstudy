/* GROKstudy v8.0.0 — RCUV 2010 + 6 Switchable Bible Sources + Single/Multi-Chapter Tabbed Popover */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s);
const pop=$('#refPop'), lab=$('#refPopLab'), srcTag=$('#refPopSrc'), body=$('#refPopBody'), closeBtn=$('#refPopX');
if(!pop) return;

const LS={g:(k,d)=>{try{const v=localStorage.getItem(k);return v===null?d:v}catch(e){return d}},s:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const SOURCES=[
  {id:'rcuv-local', name:'和合本修订版 2010（本地离线）', short:'和合本修订版 2010'},
  {id:'fhl-rcuv',   name:'信望爱 FHL · 和合本2010（在线）', short:'FHL · 和合本2010'},
  {id:'fhl-unv',    name:'信望爱 FHL · 传统和合本 CUV（在线）', short:'FHL · 传统和合本'},
  {id:'fhl-tcv',    name:'信望爱 FHL · 现代中文译本 TCV（在线）', short:'FHL · 现代中文译本'},
  {id:'bolls-cuvs', name:'Bolls.life · 和合本简体 CUVS（在线）', short:'Bolls · 和合本简体'},
  {id:'fhl-lcc',    name:'信望爱 FHL · 吕振中译本（在线）', short:'FHL · 吕振中译本'}
];
const BOLLS_ID={
  '创':1,'出':2,'利':3,'民':4,'申':5,'书':6,'士':7,'得':8,'撒上':9,'撒下':10,
  '王上':11,'王下':12,'代上':13,'代下':14,'拉':15,'尼':16,'斯':17,'伯':18,'诗':19,'箴':20,
  '传':21,'歌':22,'赛':23,'耶':24,'哀':25,'结':26,'但':27,'何':28,'珥':29,'摩':30,
  '俄':31,'拿':32,'弥':33,'鸿':34,'哈':35,'番':36,'该':37,'亚':38,'玛':39,
  '太':40,'可':41,'路':42,'约':43,'徒':44,'罗':45,'林前':46,'林后':47,'加':48,'弗':49,
  '腓':50,'西':51,'帖前':52,'帖后':53,'提前':54,'提后':55,'多':56,'门':57,'来':58,'雅':59,
  '彼前':60,'彼后':61,'约一':62,'约二':63,'约三':64,'犹':65,'启':66
};

let curSrc=LS.g('gs-bsrc','rcuv-local');
if(!SOURCES.some(x=>x.id===curSrc)) curSrc='rcuv-local';

let localData=null, localP=null, openEl=null, scrollY0=0, ignoreScrollUntil=0;
let activeChapKey=null, curKeys=[];
const remoteCache={};
const stem=(location.pathname.split('/').pop()||'index.html').replace(/\.html?$/,'')||'index';
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const stripHtml=t=>String(t||'').replace(/<h[1-6][^>]*>[\s\S]*?<\/h[1-6]>/gi,'').replace(/<[^>]+>/g,'').replace(/\u3000|&nbsp;/g,'').trim();

function fetchJSON(u, ms=4500){
  const ctl=typeof AbortController!=='undefined'?new AbortController():null;
  const tid=ctl?setTimeout(()=>ctl.abort(),ms):0;
  return fetch(u, ctl?{signal:ctl.signal}:undefined)
    .then(r=>{clearTimeout(tid); if(!r.ok) throw 0; return r.json()})
    .catch(e=>{clearTimeout(tid); throw e});
}
function loadLocal(){
  if(localData) return Promise.resolve(localData);
  if(localP) return localP;
  localP=fetchJSON('data/bible/'+stem+'.json', 6000)
    .catch(()=>fetchJSON('data/bible-rcuv.json', 8000))
    .then(d=>{localData=d||{verses:{},chapters:{},meta:{}}; return localData})
    .catch(()=>{localData={verses:{},chapters:{},meta:{}}; return localData});
  return localP;
}
['pointerover','touchstart','focusin'].forEach(ev=>document.addEventListener(ev,e=>{
  if(!localData&&!localP&&e.target.closest&&e.target.closest('.ref')) loadLocal();
},{passive:true,capture:true}));

function parseKey(k){
  const m=k.match(/^(.+?)(\d+)(?::(\d+))?$/);
  return m?{short:m[1], chap:+m[2], vs:m[3]?+m[3]:null, ck:m[1]+m[2]}:null;
}

function fetchRemoteChapter(srcId, short, chap){
  const ck=srcId+'|'+short+'|'+chap;
  if(remoteCache[ck]) return remoteCache[ck];
  let p;
  if(srcId.startsWith('fhl-')){
    const ver=srcId==='fhl-rcuv'?'rcuv':srcId==='fhl-unv'?'unv':srcId==='fhl-tcv'?'tcv2019':'lcc';
    const u='https://bible.fhl.net/json/qb.php?chineses='+encodeURIComponent(short)+'&chap='+chap+'&version='+ver+'&gb=1';
    p=fetchJSON(u, 4000).then(j=>{
      if(!j||!j.record||!j.record.length) return null;
      const map={};
      j.record.forEach(r=>{map[+r.sec]=stripHtml(r.bible_text)});
      return map;
    }).catch(()=>null);
  }else if(srcId==='bolls-cuvs'){
    const bid=BOLLS_ID[short];
    if(!bid) return Promise.resolve(null);
    p=fetchJSON('https://bolls.life/get-chapter/CUVS/'+bid+'/'+chap+'/', 4000).then(arr=>{
      if(!Array.isArray(arr)||!arr.length) return null;
      const map={};
      arr.forEach(r=>{map[+r.verse]=stripHtml(r.text)});
      return map;
    }).catch(()=>null);
  }else{
    p=Promise.resolve(null);
  }
  remoteCache[ck]=p;
  return p;
}

function renderLocalChapter(ck){
  const chs=(localData&&localData.chapters)||{};
  const arr=chs[ck];
  if(Array.isArray(arr)&&arr.length){
    return arr.map(([sec,txt])=>`<p class="ref-v"><b>${sec}</b> ${esc(txt)}</p>`).join('');
  }
  const flat=(localData&&localData.verses&&localData.verses[ck])||'';
  if(flat) return `<p class="ref-v">${esc(flat)}</p>`;
  return '';
}

async function resolveAndRender(keys){
  await loadLocal();
  const parsed=keys.map(parseKey).filter(Boolean);
  const chapOnly=parsed.filter(x=>x.vs===null);
  const srcObj=SOURCES.find(x=>x.id===curSrc)||SOURCES[0];
  let usedFallback=false;

  // Multi-chapter or single-chapter mode
  if(chapOnly.length && chapOnly.length===parsed.length){
    const cks=chapOnly.map(x=>x.ck);
    if(!activeChapKey || !cks.includes(activeChapKey)) activeChapKey=cks[0];
    let tabs='';
    if(cks.length>1){
      tabs='<div class="ref-tabs" role="tablist" aria-label="切换章节">'+cks.map(ck=>{
        const m=ck.match(/^(.+?)(\d+)$/);
        const lbl=m?(m[1]+'第'+m[2]+(m[1]==='诗'?'篇':'章')):ck;
        return `<button type="button" class="ref-tab${ck===activeChapKey?' on':''}" data-ck="${esc(ck)}" role="tab" aria-selected="${ck===activeChapKey}">${esc(lbl)}</button>`;
      }).join('')+'</div>';
    }
    const curP=parseKey(activeChapKey);
    let html='';
    if(curSrc!=='rcuv-local' && curP){
      const rmap=await fetchRemoteChapter(curSrc, curP.short, curP.chap);
      if(rmap && Object.keys(rmap).length){
        html=Object.keys(rmap).map(Number).sort((a,b)=>a-b).map(sec=>`<p class="ref-v"><b>${sec}</b> ${esc(rmap[sec])}</p>`).join('');
      }else{
        usedFallback=true;
      }
    }
    if(!html) html=renderLocalChapter(activeChapKey);
    if(!html) html='<p class="ref-miss">暂未收录此章经文。</p>';
    if(srcTag) srcTag.textContent=usedFallback?(srcObj.short+'（已自动回退本地 RCUV）'):srcObj.short;
    return tabs+`<div class="ref-ch">${html}</div>`;
  }

  // Verse-level mode (possibly mixed)
  const neededChaps=new Map();
  if(curSrc!=='rcuv-local'){
    parsed.forEach(x=>{neededChaps.set(x.ck, [x.short, x.chap])});
  }
  const rmaps={};
  if(neededChaps.size){
    await Promise.all(Array.from(neededChaps.entries()).map(async ([ck,[sh,ch]])=>{
      const m=await fetchRemoteChapter(curSrc, sh, ch);
      if(m) rmaps[ck]=m; else usedFallback=true;
    }));
  }
  const v=(localData&&localData.verses)||{};
  const chunks=[];
  parsed.forEach(x=>{
    if(x.vs===null){
      const chHtml=(rmaps[x.ck]&&Object.keys(rmaps[x.ck]).length)
        ? Object.keys(rmaps[x.ck]).map(Number).sort((a,b)=>a-b).map(sec=>`<p class="ref-v"><b>${x.short} ${x.chap}:${sec}</b> ${esc(rmaps[x.ck][sec])}</p>`).join('')
        : renderLocalChapter(x.ck);
      if(chHtml) chunks.push(chHtml);
      return;
    }
    const k=`${x.short}${x.chap}:${x.vs}`;
    const rt=rmaps[x.ck]&&rmaps[x.ck][x.vs];
    const lt=v[k];
    const txt=rt||lt;
    if(!rt && curSrc!=='rcuv-local') usedFallback=true;
    if(txt) chunks.push(`<p class="ref-v"><b>${esc(x.short)} ${x.chap}:${x.vs}</b> ${esc(txt)}</p>`);
    else chunks.push(`<p class="ref-miss"><b>${esc(k)}</b> <span>此节未收录。</span></p>`);
  });
  if(srcTag) srcTag.textContent=usedFallback?(srcObj.short+'（已自动回退本地 RCUV）'):srcObj.short;
  return chunks.join('')||'<p class="ref-miss">没有可显示的经文。</p>';
}

function isPhone(){return matchMedia('(max-width:700px)').matches}
function place(anchor){
  pop.classList.toggle('sheet', isPhone());
  if(isPhone()){ pop.style.left=''; pop.style.top=''; pop.style.right=''; return; }
  const r=anchor.getBoundingClientRect(), vw=innerWidth, vh=innerHeight;
  pop.style.visibility='hidden'; pop.hidden=false;
  const pw=Math.min(460, vw-16), ph=pop.offsetHeight||240;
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
  openEl=null; activeChapKey=null; curKeys=[];
}
async function renderOpen(el){
  if(openEl!==el) return;
  const html=await resolveAndRender(curKeys);
  if(openEl!==el) return;
  body.innerHTML=html;
  pop.hidden=false; place(el); pop.classList.add('in');
}
function open(el){
  if(openEl===el){close();return;}
  close();
  openEl=el; el.classList.add('on'); el.setAttribute('aria-expanded','true');
  curKeys=(el.getAttribute('data-ref')||'').split(',').filter(Boolean);
  activeChapKey=null;
  lab.textContent=el.getAttribute('data-lab')||el.textContent.trim();
  scrollY0=window.scrollY||0;
  ignoreScrollUntil=performance.now()+400;
  body.innerHTML='<p class="muted" style="padding:8px 0">载入经文…</p>';
  pop.hidden=false; place(el); pop.classList.add('in');
  renderOpen(el);
}

// Switch Bible source from unified settings panel
window.__setBibleSource=function(id){
  if(!SOURCES.some(x=>x.id===id)) id='rcuv-local';
  curSrc=id; LS.s('gs-bsrc', id);
  document.querySelectorAll('[data-bsrc]').forEach(b=>b.classList.toggle('on', b.dataset.bsrc===id));
  if(openEl && !pop.hidden) renderOpen(openEl);
};
window.__getBibleSource=()=>curSrc;

document.addEventListener('click',e=>{
  const tab=e.target.closest('.ref-tab');
  if(tab && openEl){
    e.preventDefault(); e.stopPropagation();
    activeChapKey=tab.dataset.ck;
    renderOpen(openEl);
    return;
  }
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
