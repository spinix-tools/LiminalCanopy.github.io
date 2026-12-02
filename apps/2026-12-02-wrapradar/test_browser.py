from pathlib import Path
import json, os
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    initial=page.evaluate('report')
    assert len(initial['rows'])==16 and len(initial['config']['texts'])==3
    assert any(i['changed'] for r in initial['rows'] for i in r['items'])
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    # Same font: identical metrics for every width and text.
    page.fill('#b','serif'); assert not page.locator('#result').is_visible(); page.click('#run')
    assert all(not i['changed'] for r in page.evaluate('report')['rows'] for i in r['items'])
    # Independent DOM height/overflow: visible element, same CSS, all sample cases.
    checks=page.evaluate('''() => {const c=report.config;let n=0;for(const r of report.rows)for(let i=0;i<c.texts.length;i++)for(const k of ['a','b']){const d=document.createElement('div');Object.assign(d.style,{width:r.w+'px',fontFamily:c[k],fontSize:c.size+'px',lineHeight:(c.size*1.5)+'px',whiteSpace:'pre-wrap',wordBreak:'normal',overflowWrap:'normal',lineBreak:'strict',direction:'ltr',boxSizing:'content-box',position:'absolute',left:'0',top:'0'});d.textContent=c.texts[i];document.body.append(d);const m=r.items[i][k];if(m.height!==d.offsetHeight||m.overflow!==(d.scrollWidth>d.clientWidth))throw Error('reference mismatch');d.remove();n++}return n}''')
    assert checks==96
    # Width endpoint, overflow and validation.
    page.fill('#samples','WWWWWWWWWWWWWWWWWWWW');page.fill('#min','40');page.fill('#max','85');page.fill('#step','20');page.click('#run')
    assert page.evaluate('report.config.widths')==[40,60,80,85]
    assert page.evaluate('report.rows.every(r=>r.items[0].a.overflow)')
    page.fill('#step','0');page.click('#run');assert not page.locator('#result').is_visible()
    page.click('#reset');page.click('#swap');assert page.evaluate('report.config.a')=='monospace'
    page.click('#reset');assert page.evaluate('report')==initial
    page.locator('#rows button').last.click();assert page.locator('#at').inner_text().startswith('480px')
    page.select_option('#pick','2');assert page.locator('#pa .spec').inner_text()==initial['config']['texts'][2]
    with page.expect_download() as info:page.click('#export')
    assert json.loads(Path(info.value.path()).read_text())==initial
    page.fill('#samples','<img src=x onerror=alert(1)>');page.click('#run');assert page.locator('#pa img').count()==0
    page.click('#reset');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: sample 48 pairs; same-font identity; 96 independent DOM metrics; endpoints, overflow, invalidation, swap/reset, details, JSON, literal text, mobile; 0 errors/HTTP requests')
    print('sample:',len([r for r in initial['rows'] if any(i['changed'] for i in r['items'])]),sum(i['changed'] for r in initial['rows'] for i in r['items']),max(i['height'] for r in initial['rows'] for i in r['items']))
    browser.close()
