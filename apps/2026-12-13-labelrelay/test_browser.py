from pathlib import Path
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1280,'height':900}, accept_downloads=True)
    errors, remote = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: remote.append(r.url) if r.url.startswith(('http:', 'https:')) else None)
    page.set_content((root/'index.html').read_text())
    def report():
        return page.evaluate('report')
    def fill(k,v):
        page.locator('#'+k).fill(str(v))
    r=report(); print('SAMPLE', [(x['mode'],x['required'],x['fit']) for x in r['rows']])
    assert r['rows'][2]['required'] <= r['rows'][0]['required']
    assert r['rows'][0]['required'] > r['rows'][2]['required']
    page.screenshot(path=str(root/'desktop.png'), full_page=True)
    page.get_by_role('button', name='別々の2枚 / Separate', exact=False).click()
    assert report()['selected']=='split' and page.locator('#stage .paper').count()==2
    with page.expect_download() as event: page.locator('#save').click()
    d=event.value; assert json.loads(Path(d.path()).read_text())==report()
    assert page.locator('#print').is_enabled()==report()['rows'][2]['fit']
    # Same text and formatting: taller board cannot turn a fit into overflow.
    for w in (60,100,160,240):
        fill('w',w); fill('h',40); a=report()['rows']; fill('h',400); b=report()['rows']
        assert [x['required'] for x in a]==[x['required'] for x in b]
        assert all(not x['fit'] or y['fit'] for x,y in zip(a,b))
    # Direct DOM geometry cross-check for each selected mode, using natural-height boxes.
    for mode in ('stack','cols','split'):
        page.evaluate('(m)=>{selected=m;show()}', mode)
        rr=next(x for x in report()['rows'] if x['mode']==mode)
        actual=page.evaluate('''()=>Math.max(...[...document.querySelectorAll('#stage .paper')].map(el=>{el.style.minHeight='0';return el.getBoundingClientRect().height/(96/25.4)}))''')
        assert abs(rr['required']-actual)<0.101
    # Invalid numeric inputs clear previous result; column impossibility is separate.
    fill('w',40); fill('m',20); assert report() is None and page.locator('#save').is_disabled()
    page.locator('#reset').click(); fill('w',40); fill('m',10); fill('g',20)
    assert report()['rows'][1]['available'] is False
    fill('ja',''); assert report() is None and page.locator('#stage .paper').count()==0
    page.locator('#reset').click(); fill('pt',49); assert report() is None
    page.locator('#reset').click(); fill('ja','<img src=x onerror="window.bad=1">'); assert page.locator('#stage img').count()==0 and page.evaluate('window.bad===undefined')
    page.locator('#reset').click(); fill('ja','文字'*1500); fill('en','a'*3000); assert report() is not None and not report()['rows'][0]['fit']
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'), full_page=True)
    assert not errors and not remote, (errors, remote)
    print('PASS: sample, selection, JSON, print gating, 4 height invariance cases, 3 geometry checks, invalid inputs, injection, 3000-character inputs, mobile width; 0 JS errors, 0 HTTP requests')
    browser.close()
