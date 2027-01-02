from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; http=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    page.click('#demo'); assert '110 BPM' in page.locator('#summary').inner_text() and '90 BPM' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.click('#export')
    result=json.loads(Path(d.value.path()).read_text()); assert result['demo'] and result['summary']['contiguous']==90 and len(result['log'])==15
    page.click('#reset'); page.fill('#hi','81'); page.click('#start'); assert page.locator('#message').inner_text()
    for id,val in [('lo','230'),('hi','240'),('step','10'),('need','1'),('beats','1')]: page.fill('#'+id,val)
    page.select_option('#rounds','2'); page.click('#start'); assert page.locator('#good').is_disabled()
    page.click('#play'); page.click('#stop'); assert '中断' in page.locator('#phase').inner_text()
    page.click('#play'); page.wait_for_function("!document.getElementById('good').disabled",timeout=5000); page.click('#good')
    for _ in range(3): page.click('#skip')
    assert page.locator('#trial').is_hidden(); assert '完了' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.click('#export')
    result=json.loads(Path(d.value.path()).read_text()); assert not result['demo'] and len(result['log'])==4 and result['log'][0]['score']==1 and result['summary']['best'] is None
    page.click('#reset'); page.fill('#lo','80'); page.fill('#hi','120'); page.select_option('#rounds','6'); page.click('#start'); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not http,(errors,http)
    b.close(); print('Chromium: demo, JSON downloads, validation, stop/restart, timed completion, scoring, skip, reset, 390px, no errors/HTTP passed')
