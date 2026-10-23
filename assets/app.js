(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement,body=document.body;
// theme
const th=localStorage.getItem('gs-theme');if(th)root.dataset.theme=th;
$('#themeBtn')?.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='light'?'dark':'light';localStorage.setItem('gs-theme',root.dataset.theme);if(document.querySelector('.mermaid'))location.reload();});
// font size
let fs=parseFloat(localStorage.getItem('gs-fs')||'16.5');root.style.setProperty('--fs',fs+'px');
$('#fsUp')?.addEventListener('click',()=>{fs=Math.min(22,fs+1);root.style.setProperty('--fs',fs+'px');localStorage.setItem('gs-fs',fs)});
$('#fsDn')?.addEventListener('click',()=>{fs=Math.max(13,fs-1);root.style.setProperty('--fs',fs+'px');localStorage.setItem('gs-fs',fs)});
// TOC
const toc=$('#tocList');
if(toc){
  const hs=$$('main h2[id], main h3[id]');
  toc.innerHTML=hs.map(h=>`<li class="${h.tagName==='H3'?'l3':'l2'}"><a href="#${h.id}">${h.dataset.toc||h.textContent.trim()}</a></li>`).join('');
  const links=$$('a',toc);
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id));const act=links.find(a=>a.classList.contains('active'));if(act&&body.classList.contains('toc-open')){const r=act.getBoundingClientRect(),t=$('#toc').getBoundingClientRect();if(r.top<t.top+40||r.bottom>t.bottom-20)act.scrollIntoView({block:'nearest'})}}})},{rootMargin:'-70px 0px -70% 0px'});
  hs.forEach(h=>io.observe(h));
  $('#tocFilter')?.addEventListener('input',e=>{const q=e.target.value.trim();$$('li',toc).forEach(li=>li.style.display=!q||li.textContent.includes(q)?'':'none')});
  toc.addEventListener('click',e=>{if(e.target.tagName==='A'&&innerWidth<1100)body.classList.remove('toc-open')});
}
const wide=()=>innerWidth>=1100;
const saved=localStorage.getItem('gs-toc');
if(wide()&&saved!=='0')body.classList.add('toc-open');
$('#tocBtn')?.addEventListener('click',()=>{body.classList.toggle('toc-open');if(wide())localStorage.setItem('gs-toc',body.classList.contains('toc-open')?'1':'0');setTimeout(()=>window.dispatchEvent(new Event('resize')),400)});
$('#tocClose')?.addEventListener('click',()=>{body.classList.remove('toc-open');if(wide())localStorage.setItem('gs-toc','0')});
$('.scrim')?.addEventListener('click',()=>body.classList.remove('toc-open'));
// progress & to-top
const pb=$('.progress'),tt=$('.totop');
addEventListener('scroll',()=>{const h=document.documentElement;const p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);if(pb)pb.style.width=(p*100)+'%';tt?.classList.toggle('show',h.scrollTop>600)},{passive:true});
tt?.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
// reveal
const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px'});
$$('.rv').forEach(el=>rio.observe(el));
// counters
$$('[data-count]').forEach(el=>{const n=+el.dataset.count;let s=null;const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){o.disconnect();const st=performance.now();const f=t=>{const k=Math.min(1,(t-st)/1200);el.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}});o.observe(el)});
// TTS
const synth=window.speechSynthesis;
function speak(text,btn){if(!synth){alert('此浏览器不支持朗读');return}if(synth.speaking){synth.cancel();$$('.tts.on').forEach(b=>b.classList.remove('on'));if(btn&&btn._on){btn._on=false;return}}const u=new SpeechSynthesisUtterance(text);u.lang='zh-CN';u.rate=+(localStorage.getItem('gs-rate')||1);const v=synth.getVoices().find(v=>/zh[-_]CN|Chinese|普通话/i.test(v.lang+v.name));if(v)u.voice=v;if(btn){btn.classList.add('on');btn._on=true;u.onend=()=>{btn.classList.remove('on');btn._on=false}}synth.speak(u)}
document.addEventListener('click',e=>{
  const b=e.target.closest('.tts');if(b){const tgt=document.getElementById(b.dataset.target);if(tgt){const c=tgt.cloneNode(true);c.querySelectorAll('sup').forEach(s=>s.remove());speak(c.innerText,b)}}
  const r=e.target.closest('.recite .rtext');if(r)r.classList.toggle('show');
  const k=e.target.closest('.cloze .kp');if(k)k.classList.toggle('show');
  const rb=e.target.closest('.reciteBtn');if(rb){const t=document.getElementById(rb.dataset.target)||$('main');t.classList.toggle('recite');rb.classList.toggle('on');$$('.rtext.show',t).forEach(x=>x.classList.remove('show'))}
});
// global toolbar toggles
$$('[data-toggle]').forEach(b=>b.addEventListener('click',()=>{const cls=b.dataset.toggle;const t=document.getElementById(b.dataset.target)||$('main');t.classList.toggle(cls);b.classList.toggle('on');if(cls==='cloze'&&t.classList.contains('cloze'))makeCloze(t);$$('.show',t).forEach(x=>x.classList.remove('show'))}));
// keyword highlight
const KW=window.GS_KW||[['拣选',1],['弃绝',1],['定旨',1],['美意',1],['基督',2],['宝血',2],['十字架',2],['救赎',2],['恩典',3],['圣灵',3],['重生',3],['呼召',3],['信心',4],['悔改',4],['保守',4],['确信',4],['圣约',5],['之约',5],['律法',5],['福音',5]];
function wrapKW(el){const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('sup,.kw,script,style,h3,summary,button')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);const re=new RegExp('('+KW.map(k=>k[0]).join('|')+')','g');const cmap=Object.fromEntries(KW);nodes.forEach(n=>{if(!re.test(n.data))return;re.lastIndex=0;const f=document.createDocumentFragment();let last=0;n.data.replace(re,(m,_,i)=>{f.append(n.data.slice(last,i));const s=document.createElement('span');s.className='kw c'+cmap[m];s.textContent=m;f.append(s);last=i+m.length});f.append(n.data.slice(last));n.replaceWith(f)})}
$$('.kwable').forEach(wrapKW);
// cloze: hide keyword spans
function makeCloze(t){$$('.kw',t).forEach(s=>s.classList.add('kp'))}
// mermaid
if(window.mermaid){mermaid.initialize({startOnLoad:true,theme:root.dataset.theme==='light'?'default':'dark',securityLevel:'loose',flowchart:{htmlLabels:true,curve:'basis'},themeVariables:{fontFamily:'"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif'}})}
// active nav
const here=location.pathname.split('/').pop()||'index.html';$$('.nav a').forEach(a=>{if(a.getAttribute('href')===here)a.classList.add('on')});
})();
