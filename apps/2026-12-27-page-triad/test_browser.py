from pathlib import Path
import json, random
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':390,'height':844})
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text(),wait_until='load')
    assert page.locator('#rows tr').count()==6
    assert page.locator('#rows .bad').count()==3
    page.select_option('#filter','issues'); assert page.locator('#rows tr').count()==3
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text()); assert len(report['rows'])==6
    assert sum(any('Wrong page' in s for s in r['issues']) for r in report['rows'])==2
    page.fill('#expected','1\n1'); assert page.locator('#save').is_disabled(); page.click('#run'); assert '重複不可' in page.locator('#status').inner_text()
    page.click('#sample'); assert page.locator('#rows tr').count()==6
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    # Independent brute-force oracle: per label, count flags with direct scans.
    rng=random.Random(752)
    def oracle(e,m,n):
        labels=[r[0] for r in e]; result={}
        for x in dict.fromkeys(labels+[r[0] for r in m+n]):
            a=[t for l,t in m if l==x]; b=[t for l,t in n if l==x]; flags=set()
            for cond,flag in [(x not in labels,'Unexpected'),(not a,'No marker'),(not b,'No entry'),(len(a)>1,'Duplicate marker label'),(len(b)>1,'Duplicate entry label'),(any(sum(t==z for _,z in m)>1 for t in a),'Shared marker target'),(any(sum(t==z for _,z in n)>1 for t in b),'Shared nav target')]:
                if cond: flags.add(flag)
            for seq,flag in [(m,'Marker order'),(n,'Nav order')]:
                if x in labels and any(l==x and any(k in labels and labels.index(k)>labels.index(x) for k,_ in seq[:i]) for i,(l,t) in enumerate(seq)): flags.add(flag)
            for t in b:
                hits=[l for l,z in m if z==t]
                if not hits:flags.add('Unknown target: '+t)
                elif len(hits)>1:flags.add('Ambiguous target: '+t)
                elif hits[0]!=x:flags.add('Wrong page: '+hits[0])
            result[x]=flags
        return result
    for i in range(300):
        e=[[str(k)] for k in range(rng.randint(1,7))]
        def gen():return [[str(rng.randrange(9)), 'ch#'+str(rng.randrange(9))] for _ in range(rng.randrange(14))]
        m,n=gen(),gen(); actual=page.evaluate('a=>audit(...a)',[e,m,n]); assert {r['label']:{s.split(' / ',1)[1] for s in r['issues']} for r in actual}==oracle(e,m,n),i
    assert page.evaluate("()=>audit(Array.from({length:2000},(_,i)=>[String(i)]),[],[]).length")==2000
    assert page.evaluate("()=>{try{parse('a\\tb',true);return false}catch{return true}}")
    assert page.evaluate("()=>{try{parse('x\\n'.repeat(2001),false);return false}catch{return true}}")
    page.fill('#expected','<img src=x onerror=alert(1)>');page.fill('#markers','');page.fill('#nav','');page.click('#run');assert page.locator('#rows img').count()==0
    assert not errors and not requests,(errors,requests)
    print('PASS: 300 randomized oracle comparisons; 2000-row boundary; malformed input and limit; sample, filter, JSON download, stale result, duplicate rejection, reset, literal text, 390px; no page errors or external HTTP requests.')
    browser.close()
