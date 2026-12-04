from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':950}); errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==5
    assert page.evaluate('report.rows.map(r=>r.review)')==[False,True,True,True,True]
    assert page.evaluate("display(report.rows[1],'mapped')")=='3–4, 8–9'
    assert page.evaluate("display(report.rows[2],'deleted')")=='8'
    assert page.evaluate("display(report.rows[4],'unknown')")=='15'
    page.locator('#only').check();assert page.locator('#rows tr').count()==4;page.locator('#only').uncheck()
    # Independent Python page-wise mapping compared with expanded JS segment results.
    import random
    rng=random.Random(186)
    for i in range(300):
        n=rng.randint(2,35); targets=list(range(1,n+1));rng.shuffle(targets)
        mapping={j:rng.choice([targets[j-1],targets[j-1],-1,-2,0]) for j in range(1,n+1)}
        m='\n'.join(f'{j}\t'+('?' if q==-2 else '-' if q==-1 else str(q)) for j,q in mapping.items() if q) or '1\t?'
        a=rng.randint(1,n);z=rng.randint(a,n+2)
        got=page.evaluate('([m,e])=>audit(m,e).rows[0].segments',[m,f'項目\t{a}-{z}'])
        flat=[]
        for s in got:
            for j in range(s['oldStart'],s['oldEnd']+1):
                flat.append((j,s['newStart']+j-s['oldStart'] if s['kind']=='mapped' else -1 if s['kind']=='deleted' else -2))
        assert flat==[(j,mapping.get(j,0) or -2) for j in range(a,z+1)],(m,a,z,got)
    assert page.evaluate('''()=>{const bad=[['1-3\\t1\\n3\\t9','x\\t1'],['1-2\\t1\\n3\\t2','x\\t1'],['1-2\\t100000','x\\t1'],['1\\t1','x\\t0'],['1\\t1','x\\t2-1'],['1\\t1','x\\t1,'],['1\\t1','x\\t1-100000,1'],['1\\t2.5','x\\t1']];return bad.every(([m,e])=>{try{audit(m,e);return false}catch{return true}})}''')
    assert page.evaluate("audit('1-100000\\t1','x\\t1-100000').rows[0].segments.length")==1
    assert page.evaluate("audit('1-2\\t1','x\\t1,2').rows[0].segments.length")==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl:page.locator('#save').click()
    assert json.loads(Path(dl.value.path()).read_text())['rows'][2]['deleted']
    page.locator('#mapping').fill('1-3\t1\n3\t9');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '旧ページ重複' in page.locator('#status').inner_text()
    page.locator('#demo').click();assert page.locator('#rows tr').count()==5
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    b.close()
print('PASS: sample, 300 independent page-wise comparisons, 8 invalid cases, 100000-page range, token separation, filter, download, invalidation, reset, mobile, zero HTTP requests and JS errors')
