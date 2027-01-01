from pathlib import Path
from itertools import product
import random
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent

def interpret(sig, notes, printed):
    # Independent reference: scan backward for last explicit accidental.
    out=[]
    for i,r in enumerate(notes):
        value=sig.get(r['note'][0],'n'); source=0
        for j in range(i,-1,-1):
            if notes[j]['bar'] != r['bar']: break
            if notes[j]['note']==r['note'] and printed[j]!='-':
                value=printed[j]; source=j+1; break
        out.append((value,source))
    return out

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((ROOT/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['4','3','2','1']
    rng=random.Random(20270102); cases=[]
    for _ in range(200):
        sig=rng.choice([{}, {'F':'#'}, {'B':'b','E':'b'}]); bar=1; notes=[]
        for i in range(rng.randint(1,5)):
            if rng.random()<.2: bar+=1
            notes.append(dict(bar=bar,note=rng.choice(['F4','F5','B4','E4']),want=rng.choice('#bn'),printed=rng.choice('#bn-')))
        cases.append([sig,notes])
    actual=page.evaluate('(cases)=>cases.map(([s,n])=>audit(s,n))',cases)
    for (sig,notes),out in zip(cases,actual):
        raw=[r['printed'] for r in notes]; want=[r['want'] for r in notes]; corrected=[r['chosen'] for r in out]
        assert [(r['heard'],r['source']) for r in out]==interpret(sig,notes,raw)
        assert [v for v,_ in interpret(sig,notes,corrected)]==want
        cost=sum(a!=b for a,b in zip(raw,corrected))
        best=min(sum(a!=b for a,b in zip(raw,c)) for c in product('#bn-',repeat=len(notes)) if [v for v,_ in interpret(sig,notes,c)]==want)
        assert cost==best
        assert all(r['chosen']==r['printed'] for r in out if r['printed']==r['want'])
    assert page.locator('#rows tr').count()==9
    page.locator('#filter').check(); assert page.locator('#rows tr').count()==5
    with page.expect_download() as d: page.locator('#export').click()
    assert len(Path(d.value.path()).read_text().splitlines())==10
    with page.expect_download() as d: page.locator('#fixed').click()
    corrected=Path(d.value.path()).read_text()
    page.locator('#data').fill(corrected); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert page.locator('.metric strong').all_text_contents()==['0','0','0','0']
    for key,data in [('F#,Fb','1,F4,n,-'),('',''),('','2,F4,n,-\n1,F4,n,-'),('','1,F9,n,-'),('','1,F4,-,-'),('','1,F4,n,x'),('','\n'.join(['1,F4,n,-']*1001))]:
        page.locator('#key').fill(key); page.locator('#data').fill(data); page.locator('#run').click(); assert page.locator('#export').is_disabled()
    page.locator('#reset').click(); assert page.locator('.metric strong').all_text_contents()==['4','3','2','1']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('200 random cases: independent backward interpretation and exhaustive minimum-edit oracle PASS; 7 invalid cases PASS; browser filter, downloads, re-audit, reset, mobile overflow, no JS errors or HTTP requests PASS')
