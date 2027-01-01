from playwright.sync_api import sync_playwright
from pathlib import Path
import csv,io
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; req=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#explain').inner_text().startswith('実在する成分: 280, 420, 560, 700')
    page.select_option('#kind','even');assert '280, 560, 840, 1120' in page.locator('#explain').inner_text()
    page.click('#demo');page.wait_for_function("document.querySelector('#audioStatus').textContent==='再生中…'");page.click('#stop');assert page.locator('#audioStatus').inner_text()=='音声停止'
    page.click('#start');assert page.locator('#chooseA').is_disabled()
    # A full first trial; remaining trials speed up buffer playback while retaining onended events.
    for s in ['target','refA','refB']:
        page.click('#'+s);page.wait_for_function("document.querySelector('#audioStatus').textContent==='再生完了'")
    assert page.locator('#chooseA').is_enabled();page.click('#chooseA')
    page.evaluate("""()=>{const original=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){this.playbackRate.value=16;return original.apply(this,a)}}""")
    for i in range(23):
        for s in ['target','refA','refB']:
            page.click('#'+s);page.wait_for_function("document.querySelector('#audioStatus').textContent==='再生完了'")
        page.click('#chooseA')
    assert page.locator('#report').is_visible();assert page.locator('#rows tr').count()==3
    for row in page.locator('#rows tr').all():assert row.locator('td').all_text_contents()[1:]==['4/8','4/8','0/8']
    with page.expect_download() as d:page.click('#save')
    rows=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())));assert len(rows)==24 and len({(r['condition'],r['f_hz'],r['low_reference']) for r in rows})==24
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#start');assert page.locator('#report').is_hidden() and page.locator('#chooseA').is_disabled()
    assert not errors and not req,(errors,req)
    print('Chromium: 24 trials, 25 CSV lines, audio stop/end, reset, 390px, no errors/requests: PASS');b.close()
