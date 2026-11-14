/* GROKstudy v3 maps: multi-source tiles, probe + auto fallback, one reusable Leaflet map, offline SVG always visible. */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const LS=localStorage, get=(k,d)=>{try{const v=LS.getItem(k);return v==null?d:v}catch(e){return d}}, set=(k,v)=>{try{LS.setItem(k,v)}catch(e){}};

/* Tile sources tested 2026-11-14 from the build box. Official OSM often returns a 200-status 403 image from some networks. Carto/Stadia/Stamen/Tianditu/MapTiler need keys or failed. */
const SOURCES=[
  {id:'esri-topo',name:'Esri 地形',kind:'vector',attr:'Tiles © Esri',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',sub:null,xyz:'zyx',probe:[6,21,32],minOk:4000},
  {id:'esri-street',name:'Esri 街道',kind:'vector',attr:'Tiles © Esri',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',sub:null,xyz:'zyx',probe:[6,21,32],minOk:4000},
  {id:'esri-img',name:'Esri 卫星',kind:'sat',attr:'Tiles © Esri — Source: Esri, Maxar, Earthstar Geographics',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',sub:null,xyz:'zyx',probe:[6,21,32],minOk:4000},
  {id:'esri-gray',name:'Esri 浅灰',kind:'vector',attr:'Tiles © Esri',url:'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}',sub:null,xyz:'zyx',probe:[6,21,32],minOk:2500},
  {id:'esri-nat',name:'Esri 国家地理',kind:'vector',attr:'Tiles © Esri',url:'https://server.arcgisonline.com/ArcGIS/rest/services/NatGeo_World_Map/MapServer/tile/{z}/{y}/{x}',sub:null,xyz:'zyx',probe:[6,21,32],minOk:4000},
  {id:'osm-de',name:'OSM 德国',kind:'vector',attr:'© OpenStreetMap contributors · tile.openstreetmap.de',url:'https://tile.openstreetmap.de/{z}/{x}/{y}.png',sub:null,xyz:'zxy',probe:[6,32,21],minOk:8000},
  {id:'osm-fr',name:'OSM 法国',kind:'vector',attr:'© OpenStreetMap contributors · openstreetmap.fr',url:'https://{s}.tile.openstreetmap.fr/osmfr/{z}/{x}/{y}.png',sub:'abc',xyz:'zxy',probe:[6,32,21],minOk:8000},
  {id:'osm-hot',name:'OSM 人道图层',kind:'vector',attr:'© OpenStreetMap contributors · HOT',url:'https://{s}.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png',sub:'abc',xyz:'zxy',probe:[6,32,21],minOk:8000},
  {id:'otm',name:'OpenTopoMap 等高',kind:'topo',attr:'© OpenStreetMap contributors, SRTM | © OpenTopoMap (CC-BY-SA)',url:'https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',sub:'abc',xyz:'zxy',probe:[6,32,21],minOk:8000},
  {id:'cyclosm',name:'CyclOSM',kind:'vector',attr:'© CyclOSM · © OpenStreetMap contributors',url:'https://{s}.tile-cyclosm.openstreetmap.fr/cyclosm/{z}/{x}/{y}.png',sub:'abc',xyz:'zxy',probe:[6,32,21],minOk:8000},
  {id:'gaode',name:'高德标准（国内）',kind:'vector',attr:'© 高德地图 AutoNavi',url:'https://wprd0{s}.is.autonavi.com/appmaptile?lang=zh_cn&size=1&style=7&x={x}&y={y}&z={z}&scl=1&ltype=0',sub:'1234',xyz:'zxy',probe:[6,32,21],minOk:6000},
  {id:'gaode-sat',name:'高德卫星（国内）',kind:'sat',attr:'© 高德地图 AutoNavi',url:'https://webst0{s}.is.autonavi.com/appmaptile?style=6&x={x}&y={y}&z={z}',sub:'1234',xyz:'zxy',probe:[6,32,21],minOk:4000},
  {id:'osm-org',name:'OpenStreetMap.org',kind:'vector',attr:'© OpenStreetMap contributors',url:'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',sub:'abc',xyz:'zxy',probe:[6,32,21],minOk:8000,note:'部分网络会返回 403 占位图'},
  {id:'opnv',name:'ÖPNVKarte',kind:'vector',attr:'© OpenStreetMap contributors · MeMoMaps',url:'https://tileserver.memomaps.de/tilegen/{z}/{x}/{y}.png',sub:null,xyz:'zxy',probe:[6,32,21],minOk:5000}
];

function tileUrl(src,z,x,y){
  const s=src.sub?src.sub[0]:'a';
  return src.url.replace('{s}',s).replace('{z}',z).replace('{x}',x).replace('{y}',y);
}

const BLOCK_SIZES=new Set([2049,6725,3545]); /* carto key tile, OSM 403 image, etc. */
async function probe(src,ms=8000){
  const [z,a,b]=src.probe;
  const x=src.xyz==='zyx'?b:a, y=src.xyz==='zyx'?a:b;
  const url=tileUrl(src,z,x,y);
  const ac=new AbortController();
  const t=setTimeout(()=>ac.abort(),ms);
  try{
    const r=await fetch(url,{mode:'cors',signal:ac.signal,cache:'no-store'});
    clearTimeout(t);
    if(!r.ok) return {ok:false,why:'HTTP '+r.status};
    const blob=await r.blob();
    const typ=blob.type||'';
    if(typ && !typ.startsWith('image/')) return {ok:false,why:'not image'};
    if(blob.size< (src.minOk||4000) || BLOCK_SIZES.has(blob.size)) return {ok:false,why:'error-tile '+blob.size};
    return {ok:true,size:blob.size,ms:0};
  }catch(e){
    clearTimeout(t);
    /* no-CORS servers: try Image() onload */
    return await probeImg(url,ms);
  }
}
function probeImg(url,ms){
  return new Promise(res=>{
    const im=new Image();
    const t=setTimeout(()=>{im.src='';res({ok:false,why:'timeout'})},ms);
    im.onload=()=>{clearTimeout(t);res({ok:true,via:'img'})};
    im.onerror=()=>{clearTimeout(t);res({ok:false,why:'img-error'})};
    im.referrerPolicy='no-referrer';
    im.src=url+(url.includes('?')?'&':'?')+'t='+Date.now();
  });
}

const readyCache={};
async function firstWorking(preferred){
  const order=[];
  const seen=new Set();
  const add=id=>{const s=SOURCES.find(x=>x.id===id);if(s&&!seen.has(id)){seen.add(id);order.push(s)}};
  (preferred||[]).forEach(add);
  const last=get('gs-tiles',''); if(last) add(last);
  SOURCES.forEach(s=>add(s.id));
  for(const src of order){
    if(readyCache[src.id]===false) continue;
    if(readyCache[src.id]===true) return src;
    const r=await probe(src);
    readyCache[src.id]=r.ok;
    if(r.ok) return src;
  }
  return null;
}

const D=[51.8133,4.6901];
const icon=(c)=>L.divIcon({className:'',html:`<div class="pin" style="--p:${c};background:${c}"></div>`,iconSize:[16,16],iconAnchor:[8,8],popupAnchor:[0,-8]});

const SCENES={
  provinces:{center:[52.1,5.3],zoom:7,fit:null,lines:[],markers:[
    ['多特雷赫特',51.8133,4.6901,'#059669','🏛️ 大会会址 · 荷兰省南端、河网交汇'],
    ['阿姆斯特丹',52.3676,4.9041,'#7c3aed','商业中心；阿米念曾在此任牧师'],
    ['海牙',52.0705,4.3007,'#d97706','联省议会；大议长受审处'],
    ['莱顿',52.1601,4.4970,'#7c3aed','莱顿大学：阿米念 vs 戈马鲁斯'],
    ['豪达',52.0115,4.7105,'#e11d48','1610《抗辩书》签署地'],
    ['乌得勒支',52.0907,5.1214,'#64748b','乌得勒支同盟 1579'],
    ['米德尔堡（泽兰）',51.4988,3.6136,'#d97706','泽兰省，反抗辩派偏强'],
    ['弗拉讷克',53.1872,5.5408,'#7c3aed','弗里斯兰大学'],
    ['格罗宁根',53.2194,6.5665,'#64748b','北部省份'],
    ['卢夫斯泰因城堡',51.8166,5.0225,'#94a3b8','格劳秀斯越狱处']
  ]},
  dordrecht:{center:[51.8133,4.665],zoom:14,markers:[
    ['射手公会大厅（示意）',51.8129,4.6688,'#d97706','Kloveniersdoelen · 大会主会场（位置示意，原址邻近今日 Statenplein 一带）'],
    ['大教堂 Grote Kerk',51.8142,4.6620,'#059669','1619.5.6 信经在此公开宣读'],
    ['多特雷赫特市中心',51.8133,4.6901,'#0ea5e9','河网商埠，七省中资格最老的城市之一']
  ],lines:[]},
  delegates:{center:[51.2,5.2],zoom:5,markers:[
    ['多特雷赫特',51.8133,4.6901,'#059669','🏛️ 大会会址 1618–1619'],
    ['伦敦',51.5074,-0.1278,'#38bdf8','🇬🇧 英王詹姆士一世代表团'],
    ['爱丁堡',55.9533,-3.1883,'#38bdf8','🏴 苏格兰人巴尔坎夸尔随英国代表团'],
    ['海德堡',49.3988,8.6724,'#38bdf8','🇩🇪 普法尔茨 · 海德堡要理问答故乡'],
    ['卡塞尔',51.3127,9.4797,'#38bdf8','🇩🇪 黑森代表团'],
    ['黑博恩',50.6826,8.3069,'#38bdf8','🇩🇪 拿骚-韦特劳'],
    ['不来梅',53.0793,8.8017,'#38bdf8','🇩🇪 不来梅'],
    ['埃姆登',53.3670,7.2061,'#38bdf8','🇩🇪 东弗里斯兰；1571 埃姆登会议'],
    ['日内瓦',46.2044,6.1432,'#38bdf8','🇨🇭 迪奥达蒂、特龙尚'],
    ['苏黎世',47.3769,8.5417,'#38bdf8','🇨🇭 布赖廷格等'],
    ['伯尔尼',46.9480,7.4474,'#38bdf8','🇨🇭 瑞士改革宗城邦'],
    ['巴塞尔',47.5596,7.5886,'#38bdf8','🇨🇭 瑞士改革宗城邦'],
    ['沙夫豪森',47.6973,8.6349,'#38bdf8','🇨🇭 瑞士改革宗城邦'],
    ['巴黎',48.8566,2.3522,'#f43f5e','🇫🇷 路易十三禁止代表出席；1620 年法国教会采纳']
  ],lines:'blue-to-dort'},
  parties:{center:[52.05,4.9],zoom:8,markers:[
    ['阿姆斯特丹',52.3676,4.9041,'#e11d48','城市摄政；抗辩派有影响力'],
    ['鹿特丹',51.9225,4.47917,'#e11d48','抗辩派偏强的商埠'],
    ['豪达',52.0115,4.7105,'#e11d48','《抗辩书》签署'],
    ['海牙',52.0705,4.3007,'#f59e0b','政治中心，两派拉锯'],
    ['莱顿',52.1601,4.4970,'#f59e0b','大学辩论的战场'],
    ['乌得勒支',52.0907,5.1214,'#f59e0b','拉锯'],
    ['米德尔堡',51.4988,3.6136,'#1d4ed8','泽兰 · 反抗辩派'],
    ['弗拉讷克',53.1872,5.5408,'#1d4ed8','弗里斯兰大学，反抗辩派重镇'],
    ['格罗宁根',53.2194,6.5665,'#1d4ed8','北部，反抗辩派偏强']
  ],lines:[]},
  war:{center:[51.6,4.4],zoom:6,markers:[
    ['多特雷赫特',51.8133,4.6901,'#059669','停战窗口中召开的大会'],
    ['莱顿',52.1601,4.4970,'#f43f5e','1574 解围；大学因此而立'],
    ['布里尔 Den Briel',51.9017,4.1633,'#f43f5e','1572 海上乞丐占领，起义转折'],
    ['安特卫普',51.2213,4.4051,'#7f1d1d','1585 陷落，南方难民北迁'],
    ['瓦朗谢讷',50.3579,3.5234,'#7f1d1d','1567 德布利殉道'],
    ['明斯特',51.9607,7.6261,'#94a3b8','1648 和约，西班牙承认共和国']
  ],lines:'truce'},
  world:{center:[30,10],zoom:2,markers:[
    ['多特雷赫特',51.8133,4.6901,'#059669','1619 信经签署'],
    ['阿莱斯 Alès',44.1249,4.0766,'#d97706','1620 法国改革宗教会采纳'],
    ['威斯敏斯特',51.4994,-0.1273,'#7c3aed','1646 信仰告白，恩典教义一致'],
    ['日内瓦',46.2044,6.1432,'#38bdf8','改革宗传统源头之一'],
    ['大急流城一带（示意）',42.9634,-85.6681,'#0ea5e9','后世北美欧陆改革宗教会'],
    ['汉密尔顿（示意）',43.2557,-79.8711,'#0ea5e9','加拿大改革宗教会等'],
    ['开普敦（示意）',-33.9249,18.4241,'#0ea5e9','南非荷兰改革宗传统'],
    ['东亚（示意）',31.23,121.47,'#a78bfa','当代华人改革宗教会研读与认信']
  ],lines:[]}
};

let map,tileLayer,overlay,currentSrc=null,currentScene='delegates',errCount=0,statusEl,selEl,rootEl;

function setStatus(msg,cls){if(statusEl){statusEl.textContent=msg;statusEl.className='imap-status '+(cls||'')}}

function leafletLayer(src){
  const o={attribution:src.attr,maxZoom:19};
  if(src.sub) o.subdomains=src.sub.split('');
  return L.tileLayer(src.url,o);
}

function drawScene(id){
  if(!map||!window.L) return;
  currentScene=id;
  if(overlay){overlay.clearLayers();map.removeLayer(overlay)}
  overlay=L.layerGroup().addTo(map);
  const sc=SCENES[id]; if(!sc) return;
  map.setView(sc.center,sc.zoom);
  sc.markers.forEach(m=>{
    L.marker([m[1],m[2]],{icon:icon(m[3])}).addTo(overlay).bindPopup(`<b>${m[0]}</b><br>${m[4]}`);
  });
  if(sc.lines==='blue-to-dort'){
    sc.markers.forEach(m=>{
      if(m[3]==='#38bdf8') L.polyline([[m[1],m[2]],D],{color:'#38bdf8',weight:2,dashArray:'6 6',opacity:.7}).addTo(overlay);
    });
    L.circle(D,{radius:30000,color:'#059669',fillOpacity:.12,weight:1}).addTo(overlay);
  }
  if(sc.lines==='truce'){
    /* schematic 1609 truce, roughly along the great rivers / current border */
    L.polyline([[51.2,2.6],[51.3,3.7],[51.45,4.3],[51.7,5.0],[51.85,5.8],[51.9,6.6]],{color:'#f59e0b',weight:3,dashArray:'8 6',opacity:.85}).addTo(overlay).bindPopup('十二年停战线（示意，非精确战线）');
  }
  setTimeout(()=>{try{map.invalidateSize()}catch(e){}},80);
}

async function useSource(src,reason){
  if(!map||!src) return false;
  const next=leafletLayer(src);
  return await new Promise(res=>{
    let settled=false, ok=0, bad=0;
    const done=v=>{if(settled)return;settled=true;res(v)};
    const t=setTimeout(()=>{
      if(ok===0){try{map.removeLayer(next)}catch(e){} done(false)}
      else done(true);
    },9000);
    next.on('tileerror',()=>{
      bad++;
      if(bad>=4 && ok===0){clearTimeout(t);try{map.removeLayer(next)}catch(e){} done(false)}
    });
    next.on('tileload',()=>{ok++; if(ok>=1){clearTimeout(t);done(true)}});
    setStatus('正在加载 '+src.name+'…','warn');
    if(selEl) selEl.value=src.id;
    next.addTo(map);
    if(tileLayer){try{map.removeLayer(tileLayer)}catch(e){}}
    tileLayer=next;
    currentSrc=src;
  }).then(ok=>{
    if(ok){ set('gs-tiles',src.id); if(selEl) selEl.value=src.id;
      setStatus((reason?reason+' · ':'')+'已连接 '+src.name,'ok');
      rootEl&&rootEl.classList.remove('failed');
      try{map.invalidateSize()}catch(e){}
    }
    return ok;
  });
}

async function switchTo(id,reason){
  const src=SOURCES.find(s=>s.id===id); if(!src) return;
  setStatus('正在探测 '+src.name+'…','warn');
  const r=readyCache[src.id]===true?{ok:true}:await probe(src);
  readyCache[src.id]=r.ok;
  if(!r.ok){ setStatus(src.name+' 不可用（'+(r.why||'失败')+'），正在尝试备源','warn'); return fallback(id) }
  const ok=await useSource(src,reason||'手动选择');
  if(!ok){ readyCache[src.id]=false; return fallback(id) }
}

async function fallback(exceptId){
  setStatus('底图失败，正在切换备源…','warn');
  const src=await firstWorking(SOURCES.map(s=>s.id).filter(id=>id!==exceptId));
  if(!src){ failAll(); return }
  const ok=await useSource(src,'自动切换');
  if(!ok) failAll();
}

function failAll(){
  rootEl&&rootEl.classList.add('failed');
  setStatus('所有在线底图均失败，已改用本页示意图（可离线阅读）','fail');
}

function fillSelect(sel){
  sel.innerHTML=SOURCES.map(s=>`<option value="${s.id}">${s.name}</option>`).join('');
  sel.addEventListener('change',()=>switchTo(sel.value,'手动选择'));
}

async function bootMap(el,scene){
  rootEl=el;
  statusEl=$('.imap-status',el); selEl=$('.src-sel',el);
  if(selEl) fillSelect(selEl);
  if(!window.L){
    await new Promise((res,rej)=>{
      if(!document.querySelector('link[href$="leaflet.css"]')){
        const l=document.createElement('link');l.rel='stylesheet';l.href='vendor/leaflet.css';document.head.appendChild(l);
      }
      const s=document.createElement('script');s.src='vendor/leaflet.js';s.onload=res;s.onerror=rej;document.head.appendChild(s);
    }).catch(()=>{failAll();return});
  }
  if(!window.L){failAll();return}
  const canvas=$('.imap-canvas',el);
  canvas.innerHTML='';
  map=L.map(canvas,{scrollWheelZoom:false,attributionControl:true,zoomControl:true});
  map.on('click',()=>map.scrollWheelZoom.enable());
  map.on('mouseout',()=>map.scrollWheelZoom.disable());
  addEventListener('resize',()=>{try{map.invalidateSize()}catch(e){}},{passive:true});
  if('ResizeObserver' in window) new ResizeObserver(()=>{try{map.invalidateSize()}catch(e){}}).observe(canvas);
  currentScene=scene||currentScene;
  map.setView(SCENES[currentScene].center, SCENES[currentScene].zoom);
  drawScene(currentScene);
  try{map.invalidateSize()}catch(e){}
  const src=await firstWorking();
  if(!src){failAll();return}
  const ok=await useSource(src,'自动选择');
  if(!ok) await fallback(src.id);
  drawScene(currentScene);
  try{map.invalidateSize()}catch(e){}
}

function bindScenes(){
  $$('.scene-tabs button').forEach(b=>b.addEventListener('click',()=>{
    $$('.scene-tabs').forEach(bar=>$$('button',bar).forEach(x=>x.classList.toggle('on',x.dataset.scene===b.dataset.scene)));
    const id=b.dataset.scene;
    if(map) drawScene(id);
    const panel=$('#liveMap');
    if(panel) panel.dataset.scene=id;
    const t=document.getElementById('ms-'+id)||document.getElementById('sch-'+id);
    if(t) t.classList.add('in');
  }));
}

function mountLive(el){
  if(el.querySelector('svg')) return;
  const tpl=el.querySelector('template.sch-live');
  if(!tpl) return;
  el.appendChild(tpl.content.cloneNode(true));
  el.classList.add('has-live');
}
function unmountLive(el){
  if(!el.querySelector('template.sch-live')) return;
  const svg=el.querySelector('svg');
  if(svg){ if(svg.pauseAnimations) svg.pauseAnimations(); svg.remove(); }
  el.classList.remove('has-live');
}
function pauseSchematics(){
  $$('.sch').forEach(el=>{el.classList.remove('on');el.classList.add('off')});
  const io=new IntersectionObserver(es=>es.forEach(e=>{
    const el=e.target, on=e.isIntersecting;
    el.classList.toggle('on',on);
    el.classList.toggle('off',!on);
    if(on){
      mountLive(el);
      const svg=el.querySelector('svg');
      if(svg && svg.unpauseAnimations) svg.unpauseAnimations();
    }else{
      const svg=el.querySelector('svg');
      if(svg && svg.pauseAnimations) svg.pauseAnimations();
      unmountLive(el);
    }
  }),{rootMargin:'200px 0px'});
  $$('.sch').forEach(el=>io.observe(el));
}

function ready(fn){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fn);else fn()}
ready(()=>{
  pauseSchematics();
  bindScenes();
  const panel=$('#liveMap');
  if(!panel) return;
  const start=()=>{if(panel.dataset.on)return;panel.dataset.on='1';bootMap(panel,panel.dataset.scene||'delegates')};
  $('#mapLoad')?.addEventListener('click',start);
  const idle=window.requestIdleCallback||(f=>setTimeout(f,200));
  const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();idle(start)}},{rootMargin:'80px 0px'});
  io.observe(panel);
  window.GSMaps={switchTo,drawScene,SOURCES,SCENES};
});
})();
