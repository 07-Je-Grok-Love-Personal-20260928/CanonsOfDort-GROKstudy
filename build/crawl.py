import requests, json, time, sys
from bs4 import BeautifulSoup
B='https://ccifellowship.org'
S=requests.Session(); S.headers['User-Agent']='Mozilla/5.0 GROKstudy'
seen=set()
def get(path):
    for i in range(4):
        try:
            r=S.get(B+path,timeout=30); r.raise_for_status(); return r.text
        except Exception as e: time.sleep(2)
    raise Exception(path)
def walk(path, depth=0):
    if path in seen: return []
    seen.add(path)
    s=BeautifulSoup(get(path),'lxml')
    title=s.title.text.split('|')[0].strip()
    body=s.select_one('article.article-body')
    refs=s.select_one('ol.reference-list')
    node={'path':path,'title':title,'depth':depth,
      'html': body.decode_contents().strip() if body else '',
      'refs':[li.get_text(strip=True) for li in refs.select('li')] if refs else []}
    out=[node]
    tree=s.select_one('#block-tulip-content ul.book-tree')
    if tree:
        for a in tree.find_all('a',recursive=True):
            # only direct children: li of this ul
            pass
        for li in tree.find_all('li',recursive=False):
            a=li.find('a'); h=a['href']
            if h.startswith(path+'/'): out+=walk(h,depth+1)
    return out
roots={'creeds':'/books/book-of-praise/creeds','belgic':'/books/book-of-praise/confessions/the-belgic-confession',
'heidelberg':'/books/book-of-praise/confessions/heidelberg-catechism','dort':'/books/book-of-praise/confessions/canons-of-dort'}
k=sys.argv[1]
res=walk(roots[k])
json.dump(res,open(f'data/src_{k}.json','w'),ensure_ascii=False,indent=1)
print(k,len(res))
