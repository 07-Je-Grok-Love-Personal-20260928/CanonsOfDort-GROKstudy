# -*- coding: utf-8 -*-
"""Parse Chinese scripture refs, wrap them (text unchanged), prefetch RCUV 2010 (FHL rcuv)."""
import json, re, os, html as H
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
RCUV_DIR = Path('/workspace/rcuv_raw')
OUT = ROOT / 'data' / 'bible-rcuv.json'

# longest-first book aliases -> (fhl_chineses, usfm)
_BOOKS = [
    ('帖撒罗尼迦前书','帖前','1TH'),('帖撒罗尼迦后书','帖后','2TH'),
    ('哥林多前书','林前','1CO'),('哥林多后书','林后','2CO'),
    ('提摩太前书','提前','1TI'),('提摩太后书','提后','2TI'),
    ('撒母耳记上','撒上','1SA'),('撒母耳记下','撒下','2SA'),
    ('列王纪上','王上','1KI'),('列王纪下','王下','2KI'),
    ('历代志上','代上','1CH'),('历代志下','代下','2CH'),
    ('以弗所书','弗','EPH'),('腓立比书','腓','PHP'),('歌罗西书','西','COL'),
    ('腓利门书','门','PHM'),('帖撒罗尼迦','帖前','1TH'),
    ('马太福音','太','MAT'),('马可福音','可','MRK'),('路加福音','路','LUK'),
    ('约翰福音','约','JHN'),('使徒行传','徒','ACT'),('罗马书','罗','ROM'),
    ('加拉太书','加','GAL'),('希伯来书','来','HEB'),('雅各书','雅','JAS'),
    ('彼得前书','彼前','1PE'),('彼得后书','彼后','2PE'),
    ('约翰一书','约一','1JN'),('约翰二书','约二','2JN'),('约翰三书','约三','3JN'),
    ('约翰壹书','约一','1JN'),('约翰贰书','约二','2JN'),('约翰叁书','约三','3JN'),
    ('犹大书','犹','JUD'),('启示录','启','REV'),
    ('创世记','创','GEN'),('出埃及记','出','EXO'),('利未记','利','LEV'),
    ('民数记','民','NUM'),('申命记','申','DEU'),('约书亚记','书','JOS'),
    ('士师记','士','JDG'),('路得记','得','RUT'),('以斯拉记','拉','EZR'),
    ('尼希米记','尼','NEH'),('以斯帖记','斯','EST'),('约伯记','伯','JOB'),
    ('诗篇','诗','PSA'),('箴言','箴','PRO'),('传道书','传','ECC'),('雅歌','歌','SNG'),
    ('以赛亚书','赛','ISA'),('耶利米哀歌','哀','LAM'),('耶利米书','耶','JER'),
    ('以西结书','结','EZK'),('但以理书','但','DAN'),('何西阿书','何','HOS'),
    ('约珥书','珥','JOL'),('阿摩司书','摩','AMO'),('俄巴底亚书','俄','OBA'),
    ('约拿书','拿','JON'),('弥迦书','弥','MIC'),('那鸿书','鸿','NAM'),
    ('哈巴谷书','哈','HAB'),('西番雅书','番','ZEP'),('哈该书','该','HAG'),
    ('撒迦利亚书','亚','ZEC'),('玛拉基书','玛','MAL'),
    ('约壹','约一','1JN'),('约贰','约二','2JN'),('约叁','约三','3JN'),
    ('约一','约一','1JN'),('约二','约二','2JN'),('约三','约三','3JN'),
    ('林前','林前','1CO'),('林后','林后','2CO'),
    ('帖前','帖前','1TH'),('帖后','帖后','2TH'),
    ('提前','提前','1TI'),('提后','提后','2TI'),
    ('彼前','彼前','1PE'),('彼后','彼后','2PE'),
    ('撒上','撒上','1SA'),('撒下','撒下','2SA'),
    ('王上','王上','1KI'),('王下','王下','2KI'),
    ('代上','代上','1CH'),('代下','代下','2CH'),
    ('创','创','GEN'),('出','出','EXO'),('利','利','LEV'),('民','民','NUM'),
    ('申','申','DEU'),('书','书','JOS'),('士','士','JDG'),('得','得','RUT'),
    ('拉','拉','EZR'),('尼','尼','NEH'),('斯','斯','EST'),('伯','伯','JOB'),
    ('诗','诗','PSA'),('箴','箴','PRO'),('传','传','ECC'),('歌','歌','SNG'),
    ('赛','赛','ISA'),('耶','耶','JER'),('哀','哀','LAM'),('结','结','EZK'),
    ('但','但','DAN'),('何','何','HOS'),('珥','珥','JOL'),('摩','摩','AMO'),
    ('俄','俄','OBA'),('拿','拿','JON'),('弥','弥','MIC'),('鸿','鸿','NAM'),
    ('哈','哈','HAB'),('番','番','ZEP'),('该','该','HAG'),('亚','亚','ZEC'),
    ('玛','玛','MAL'),('太','太','MAT'),('可','可','MRK'),('路','路','LUK'),
    ('徒','徒','ACT'),('罗','罗','ROM'),('加','加','GAL'),('弗','弗','EPH'),
    ('腓','腓','PHP'),('西','西','COL'),('多','多','TIT'),('门','门','PHM'),
    ('来','来','HEB'),('雅','雅','JAS'),('犹','犹','JUD'),('启','启','REV'),
    ('约','约','JHN'),
]
ALIAS = {a: (short, usfm) for a, short, usfm in _BOOKS}
# unique shorts for regex (longest first already)
SHORTS = []
seen=set()
for a,_,_ in _BOOKS:
    if a not in seen:
        seen.add(a); SHORTS.append(a)
BOOK_RE = '|'.join(re.escape(b) for b in SHORTS)

# A complete citation cluster: book + chapter[:verse[-verse]][,verse][; (book)? chapter:verse ...]
# Allows optional spaces and full-width punctuation.
CLUSTER = re.compile(
    r'(?<![\w\u4e00-\u9fff])'
    r'(?:' + BOOK_RE + r')\s*'
    r'(?:第\s*\d+\s*章|\d+\s*(?:[:：]\s*\d+(?:\s*[-–—至]\s*\d+)?)?)'
    r'(?:\s*[,，、]\s*\d+(?:\s*[:：]\s*\d+)?(?:\s*[-–—至]\s*\d+)?){0,12}'
    r'(?:\s*[;；]\s*(?:(?:' + BOOK_RE + r')\s*)?(?:第\s*\d+\s*章|\d+\s*(?:[:：]\s*\d+(?:\s*[-–—至]\s*\d+)?)?)(?:\s*[,，、]\s*\d+(?:\s*[:：]\s*\d+)?(?:\s*[-–—至]\s*\d+)?){0,8}){0,8}'
)

SKIP_PARENTS = {'script','style','textarea','code','pre','svg','noscript','button','a'}
SKIP_ANCESTORS = SKIP_PARENTS | {'text','tspan','desc'}

# Protestant chapter counts (RCUV/CUV same at chapter level)
MAX_CHAP = {
    '创':50,'出':40,'利':27,'民':36,'申':34,'书':24,'士':21,'得':4,
    '撒上':31,'撒下':24,'王上':22,'王下':25,'代上':29,'代下':36,'拉':10,'尼':13,'斯':10,
    '伯':42,'诗':150,'箴':31,'传':12,'歌':8,'赛':66,'耶':52,'哀':5,'结':48,'但':12,
    '何':14,'珥':3,'摩':9,'俄':1,'拿':4,'弥':7,'鸿':3,'哈':3,'番':3,'该':2,'亚':14,'玛':4,
    '太':28,'可':16,'路':24,'约':21,'徒':28,'罗':16,'林前':16,'林后':13,'加':6,'弗':6,
    '腓':4,'西':4,'帖前':5,'帖后':3,'提前':6,'提后':4,'多':3,'门':1,'来':13,'雅':5,
    '彼前':5,'彼后':3,'约一':5,'约二':1,'约三':1,'犹':1,'启':22,
}
SINGLE_CH = {'俄','门','约二','约三','犹'}
MAX_VS = {'俄':21,'门':25,'约二':13,'约三':15,'犹':25}
# CUV/KJV verse numbers that RCUV 2010 numbers differently
VERSE_ALIAS = {'林后13:14':'林后13:13'}
SKIP_CLASS = {'ref','m-bib'}

COLLECTED = []

def parse_cluster(text):
    """Return list of (short, chap, v1|None, v2|None, label) from a cluster string."""
    out=[]; last=None
    chunks=re.split(r'[;；]', text)
    for ch in chunks:
        ch=ch.strip()
        if not ch: continue
        m0=re.match(r'(?P<book>' + BOOK_RE + r')\s*', ch)
        book=m0.group('book') if m0 else None
        rest=ch[m0.end():] if m0 else ch
        if book:
            last=ALIAS[book][0]
        if not last:
            continue
        rest=re.sub(r'第\s*(\d+)\s*章', r'\1', rest)
        parts=re.split(r'[,，、]', rest)
        cur_chap=None; saw_verse=False
        for part in parts:
            part=part.strip()
            if not part: continue
            mbook=re.match(r'(?P<book>' + BOOK_RE + r')\s*(?P<rest>.*)$', part)
            if mbook:
                last=ALIAS[mbook.group('book')][0]; part=mbook.group('rest').strip()
            m=re.match(r'(?P<chap>\d+)\s*[:：]\s*(?P<v1>\d+)(?:\s*[-–—至]\s*(?P<v2>\d+))?$', part)
            if m:
                cur_chap=int(m.group('chap')); saw_verse=True
                v1=int(m.group('v1')); v2=int(m.group('v2') or v1)
                if v2<v1: v2=v1
                lab=f'{last}{cur_chap}:{v1}' + (f'-{v2}' if v2!=v1 else '')
                out.append((last,cur_chap,v1,v2,lab)); continue
            m=re.match(r'(?P<n>\d+)(?:\s*[-–—至]\s*(?P<n2>\d+))?$', part)
            if not m: continue
            n=int(m.group('n')); n2=int(m.group('n2') or n)
            if n2<n: n2=n
            if saw_verse and cur_chap is not None:
                lab=f'{last}{cur_chap}:{n}' + (f'-{n2}' if n2!=n else '')
                out.append((last,cur_chap,n,n2,lab))
            else:
                cur_chap=n
                lab=f'{last}{cur_chap}'+(f'-{n2}' if n2!=n else '')
                out.append((last,cur_chap,None,None,lab))
    norm=[]
    for short,chap,v1,v2,lab in out:
        mx=MAX_CHAP.get(short,150)
        if short in SINGLE_CH and v1 is None and chap>1:
            # 犹24-25 → Jude 1:24-25
            n2 = chap  # default
            # recover range from label if present
            m=re.search(r'(\d+)\s*[-–—至]\s*(\d+)$', lab)
            if m and int(m.group(1))==chap:
                v1,v2=int(m.group(1)),int(m.group(2))
            else:
                v1,v2=chap,chap
            if v2>MAX_VS.get(short,200) or v1<1:
                continue
            chap=1
            lab_keep=lab
            lab=f'{short}{chap}:{v1}'+(f'-{v2}' if v2!=v1 else '')
            # keep original label text only in wrap; unit lab can be canonical
            norm.append((short,chap,v1,v2,lab_keep if lab_keep else lab))
            continue
        if chap<1 or chap>mx:
            continue
        if v1 is not None and (v1<1 or v1>200 or (v2 or v1)>200):
            continue
        norm.append((short,chap,v1,v2,lab))
    return norm

def verse_keys(units):
    keys=[]
    for short,chap,v1,v2,lab in units:
        if v1 is None:
            keys.append(f'{short}{chap}')  # chapter key, expanded later
        else:
            for v in range(v1, v2+1):
                keys.append(f'{short}{chap}:{v}')
    return keys

def clean_verse(t):
    if not t: return ''
    t=re.sub(r'<h[1-6][^>]*>.*?</h[1-6]>','',t,flags=re.I|re.S)
    t=re.sub(r'<br\s*/?>','',t,flags=re.I)
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'\(\s*\[[^\]]+\][^)]*\)','',t)
    t=t.replace('\u3000','').replace('&nbsp;','')
    t=H.unescape(t)
    t=re.sub(r'[ \t]+','',t).strip()
    return t

_CHAP_CACHE={}
def load_chapter(usfm, chap):
    key=(usfm,chap)
    if key in _CHAP_CACHE: return _CHAP_CACHE[key]
    p=RCUV_DIR/f'{usfm}.{chap}.json'
    recs={}
    if p.exists():
        try:
            d=json.loads(p.read_text())
            for r in d.get('record') or []:
                recs[int(r['sec'])]=clean_verse(r.get('bible_text',''))
            _CHAP_CACHE[key]=(d.get('v_name'), d.get('version'), recs)
        except Exception:
            _CHAP_CACHE[key]=(None,None,{})
    else:
        _CHAP_CACHE[key]=(None,None,{})
    return _CHAP_CACHE[key]

SHORT_USFM={short:usfm for a,short,usfm in _BOOKS}

def fetch_keys(keys):
    verses={}; failed=[]
    vname=None; ver=None
    for k in keys:
        m=re.match(r'^(.+?)(\d+)(?::(\d+))?$', k)
        if not m:
            failed.append(k); continue
        short,chap,vs=m.group(1),int(m.group(2)),m.group(3)
        usfm=SHORT_USFM.get(short)
        if not usfm:
            failed.append(k); continue
        name,version,recs=load_chapter(usfm, chap)
        vname=vname or name; ver=ver or version
        if vs:
            canon=f'{short}{chap}:{int(vs)}'
            txt=recs.get(int(vs))
            if not txt:
                alt=VERSE_ALIAS.get(k) or VERSE_ALIAS.get(canon)
                if alt:
                    am=re.match(r'^(.+?)(\d+):(\d+)$', alt)
                    if am:
                        _,_,arecs=load_chapter(SHORT_USFM.get(am.group(1),usfm), int(am.group(2)))
                        txt=arecs.get(int(am.group(3)))
            if txt: verses[canon]=txt
            else: failed.append(k)
        else:
            if not recs:
                failed.append(k); continue
            # store each verse; chapter key points to list of verse keys
            for sec,txt in recs.items():
                verses[f'{short}{chap}:{sec}']=txt
            verses[f'{short}{chap}']=' '.join(f'{sec} {recs[sec]}' for sec in sorted(recs))
    return verses, failed, vname, ver

def wrap_cluster(raw, units):
    keys=verse_keys(units)
    label=raw.strip()
    # data-ref is first unit label or joined
    ref=','.join(dict.fromkeys(keys))
    return f'<span class="m-bib ref" data-ref="{H.escape(ref,quote=True)}" data-lab="{H.escape(label,quote=True)}" tabindex="0" role="button" aria-label="查看经文 {H.escape(label,quote=True)}">{label}</span>'

def linkify_html(html, collect=True):
    if not html: return html
    soup=BeautifulSoup(f'<div id="__linkr">{html}</div>','lxml')
    root=soup.find(id='__linkr')
    # upgrade existing .m-bib that are not yet .ref
    for el in list(root.select('.m-bib')):
        if 'ref' in (el.get('class') or []):
            if collect and el.get('data-ref'):
                for k in el['data-ref'].split(','):
                    COLLECTED.append(k)
            continue
        raw=el.get_text()
        units=parse_cluster(raw)
        if not units:
            continue
        keys=verse_keys(units)
        if collect:
            COLLECTED.extend(keys)
        el['class'] = [c for c in (el.get('class') or []) if c!='m-bib'] + ['m-bib','ref']
        el['data-ref']=','.join(dict.fromkeys(keys))
        el['data-lab']=raw
        el['tabindex']='0'
        el['role']='button'
    # wrap remaining text nodes
    for n in list(root.find_all(string=True)):
        if not n or not n.strip(): continue
        p=n.parent
        if not p or p.name in SKIP_ANCESTORS: continue
        if p.find_parent(list(SKIP_ANCESTORS)): continue
        if isinstance(p,Tag) and p.name in ('script','style'): continue
        if n.find_parent(class_='ref') or n.find_parent(class_='m-bib'): continue
        # skip pure whitespace
        text=str(n)
        parts=[]; last=0; found=False
        for m in CLUSTER.finditer(text):
            raw=m.group(0)
            units=parse_cluster(raw)
            if not units: continue
            # reject likely false positives: book "书"+"digit" as 文书... already guarded
            if collect:
                COLLECTED.extend(verse_keys(units))
            if m.start()>last:
                parts.append(NavigableString(text[last:m.start()]))
            wrap=BeautifulSoup(wrap_cluster(raw, units),'html.parser')
            # wrap_cluster returns a span; extract it
            sp=wrap.find('span')
            if sp is None:
                parts.append(NavigableString(raw))
            else:
                parts.append(sp)
            last=m.end(); found=True
        if not found: continue
        if last<len(text):
            parts.append(NavigableString(text[last:]))
        n.replace_with(*parts)
    return root.decode_contents()

def collect_from_tree(root_dir=None):
    root_dir=Path(root_dir or ROOT)
    keys=[]
    for p in sorted(root_dir.glob('*.html')):
        soup=BeautifulSoup(p.read_text(),'lxml')
        for el in soup.select('.ref[data-ref]'):
            keys.extend(el['data-ref'].split(','))
    return keys

def write_json(keys=None, path=None):
    keys=list(dict.fromkeys(keys if keys is not None else COLLECTED))
    verses, failed, vname, ver = fetch_keys(keys)
    out={
        'meta':{
            'version':'rcuv',
            'code': ver or 'rcuv',
            'name':'中文和合本修订版（2010）',
            'v_name': vname or '和合本2010',
            'source':'https://bible.fhl.net/json/  version=rcuv  gb=1',
            'n_keys':len(keys),'n_ok':len(verses),'n_fail':len(failed)
        },
        'verses':verses,
        'failed':failed
    }
    path=Path(path or OUT)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(',',':')))
    return out


def write_per_page(root_dir=None, out_dir=None):
    """data/bible/<page>.json holds only the verses that page cites (small, lazy-loaded)."""
    root_dir=Path(root_dir or ROOT); out_dir=Path(out_dir or (ROOT/'data'/'bible'))
    out_dir.mkdir(parents=True, exist_ok=True)
    sizes={}
    for p in sorted(root_dir.glob('*.html')):
        soup=BeautifulSoup(p.read_text(),'lxml')
        keys=[]
        for el in soup.select('.ref[data-ref]'):
            keys.extend(el['data-ref'].split(','))
        keys=list(dict.fromkeys(keys))
        f=out_dir/(p.stem+'.json')
        if not keys:
            if f.exists(): f.unlink()
            continue
        verses, failed, vname, ver = fetch_keys(keys)
        f.write_text(json.dumps({'meta':{'name':'中文和合本修订版（2010）','v_name':vname or '和合本2010','n_fail':len(failed)},'verses':verses,'failed':failed}, ensure_ascii=False, separators=(',',':')))
        sizes[p.name]=(len(keys), f.stat().st_size, failed)
    return sizes
