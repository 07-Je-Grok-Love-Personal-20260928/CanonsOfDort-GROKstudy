import requests, json, time
from bs4 import BeautifulSoup
d=json.load(open('data/src_heidelberg.json'))
S=requests.Session(); S.headers['User-Agent']='Mozilla/5.0 GROKstudy'
for x in d:
    if not x['title'].startswith('主日'): continue
    s=BeautifulSoup(S.get('https://ccifellowship.org'+x['path'],timeout=30).text,'lxml')
    qa=[]
    for art in s.select('#block-tulip-content .entity-reference article'):
        q=art.find('h4').get_text(strip=True)
        p=art.select('div > div p'); 
        a=''.join(str(e) for e in art.select('p'))
        refs=[li.get_text(strip=True) for li in art.select('ol.reference-list li')]
        qa.append({'q':q,'a':a,'refs':refs})
    x['qa']=qa
json.dump(d,open('data/src_heidelberg.json','w'),ensure_ascii=False,indent=1)
print(sum(len(x.get('qa',[])) for x in d))
