# prerender pending mermaid diagrams to static SVG (dark + light) using vendored mermaid in headless Chromium
import json, os, asyncio
from playwright.async_api import async_playwright
P='mm_pending.json'; C='mm_cache.json'
pend=json.load(open(P)) if os.path.exists(P) else {}
cache=json.load(open(C)) if os.path.exists(C) else {}
todo={k:v for k,v in pend.items() if k not in cache}
FONT='"Noto Sans SC","PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif'
CFG={
'd':dict(theme='base',themeVariables=dict(darkMode=True,background='transparent',primaryColor='#222a4d',primaryTextColor='#eef1fb',primaryBorderColor='#7c89c9',lineColor='#9aa6d1',secondaryColor='#2c2552',tertiaryColor='#1a2140',edgeLabelBackground='#1a2140',fontFamily=FONT,fontSize='15px',
  cScale0='#e11d48',cScale1='#d97706',cScale2='#7c3aed',cScale3='#059669',cScale4='#0ea5e9',cScale5='#db2777',cScale6='#65a30d',cScale7='#9333ea',cScale8='#0891b2',cScale9='#ca8a04',cScale10='#4f46e5',cScale11='#16a34a',cScaleLabel0='#fff',cScaleLabel1='#fff',cScaleLabel2='#fff',cScaleLabel3='#fff',cScaleLabel4='#fff')),
'l':dict(theme='base',themeVariables=dict(darkMode=False,background='transparent',primaryColor='#eef1fb',primaryTextColor='#1b2033',primaryBorderColor='#8b95c9',lineColor='#5b6480',secondaryColor='#f3e8ff',tertiaryColor='#ffffff',edgeLabelBackground='#ffffff',fontFamily=FONT,fontSize='15px',
  cScale0='#fecdd3',cScale1='#fde68a',cScale2='#ddd6fe',cScale3='#a7f3d0',cScale4='#bae6fd',cScale5='#fbcfe8',cScale6='#d9f99d',cScale7='#e9d5ff',cScale8='#a5f3fc',cScale9='#fef08a',cScale10='#c7d2fe',cScale11='#bbf7d0'))}
async def main():
  if not todo: print('mermaid: nothing to render'); return
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None); pg=await b.new_page(viewport={'width':1400,'height':900})
    await pg.set_content('<html><body style="font-family:'+FONT.replace('"',"'")+'"><div id="x"></div></body></html>')
    await pg.add_script_tag(path='../vendor/mermaid.min.js')
    for k,code in todo.items():
      out={}
      for m,cfg in CFG.items():
        c=dict(cfg,startOnLoad=False,securityLevel='strict',flowchart=dict(htmlLabels=True,curve='basis',useMaxWidth=True),mindmap=dict(useMaxWidth=True))
        svg=await pg.evaluate('''async([id,code,cfg])=>{mermaid.initialize(cfg);const r=await mermaid.render(id,code);return r.svg}''',[f'mm{k}{m}',code,c])
        out[m]=svg
      cache[k]=out; print('rendered',k,len(out['d']),len(out['l']))
    await b.close()
  json.dump(cache,open(C,'w'),ensure_ascii=False)
asyncio.run(main())
