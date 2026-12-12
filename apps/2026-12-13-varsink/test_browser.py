from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os

html=Path(__file__).with_name('index.html').read_text()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(html)
    assert not page.locator('#error').inner_text()
    rows=page.evaluate('report.rows')
    expected=[('rejected',None,'rgb(0, 0, 255)'),('computed-risk','16px','rgb(34, 45, 56)'),('accepted','red','rgb(255, 0, 0)'),('accepted','#258278','rgb(37, 130, 120)'),('accepted','16px','16px'),('accepted','.3','0.3'),('computed-risk','','rgb(34, 45, 56)')]
    assert [(r['status'],r['substituted'],r['actual']) for r in rows]==expected
    assert page.locator('#invalid').inner_text()=='2'
    assert page.locator('#rejected').inner_text()=='1'
    # Cross-product of CSS literals and consuming properties, independently check actual computed values.
    n=page.evaluate('''()=>{let n=0;for(const v of ['red','12px','.5','block','left','2','transparent','calc(2px + 3px)'])for(const [prop,base] of [['color','blue'],['background-color','blue'],['font-size','20px'],['opacity','.8'],['display','inline'],['text-align','right'],['padding-left','4px'],['line-height','24px'],['border-top-width','3px']]){const r=audit('--x: '+v,prop+' | '+base+' | var(--x, '+base+')')[0];const valid=CSS.supports(prop,v);if(r.substituted!==v||r.status!==(valid?'accepted':'computed-risk')||(!valid&&r.actual!==r.unset))throw Error(JSON.stringify(r));n++}return n}''')
    assert n==72
    # Independent expected results for nested fallbacks, missing variable, and cycle.
    rows2=page.evaluate('''()=>audit('--a: var(--b);\\n--b: var(--a);\\n--c: var(--not, 5px);','padding-left | 2px | var(--a, var(--c, 9px))\\nbackground-color | blue | var(--not)\\nfont-size | 20px | var(--c)')''')
    assert [(r['status'],r['actual']) for r in rows2]==[('accepted','5px'),('computed-risk','rgba(0, 0, 0, 0)'),('accepted','5px')]
    # Invalid and unsupported input clears previous report and prevents export.
    bad=['--x: url(https://example.com);','--x: red;\n--x: blue;','--x: <script>;','--x: var(--vs-probe);','--x: var(var(--a));','--x: var(--a, initial);','--x: calc(2px;']
    for value in bad:
        page.locator('#vars').fill(value);assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#reset').click()
    with page.expect_download() as info:page.locator('#save').click()
    assert json.loads(Path(info.value.path()).read_text())['rows']==page.evaluate('report.rows')
    page.screenshot(path=str(Path(__file__).with_name('desktop.png')),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(Path(__file__).with_name('mobile.png')),full_page=True)
    assert not errors and not requests,(errors,requests)
    print(f'Chromium {browser.version}: 7 fixed rows, {n} cross-product cases, 3 nested cases, {len(bad)} invalid inputs; download, reset, 390px, no page errors/HTTP requests PASS')
    browser.close()
