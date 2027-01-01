from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['20','2','100%']
    assert page.locator('#notes .note').count()==10
    page.select_option('#jump','2')
    assert page.locator('#stats b').all_text_contents()==['36','1','100%']
    assert page.locator('#notes .note').count()==36
    page.click('#play');page.wait_for_selector('.note.active');assert page.is_enabled('#stop')
    page.click('#stop');assert page.is_disabled('#stop');assert page.locator('.note.active').count()==0
    with page.expect_download() as d:page.click('#export')
    download=d.value;assert download.suggested_filename=='pick-atlas-tab.txt'
    assert 'Loop 1 (36 notes)' in Path(download.path()).read_text()
    for cb in page.locator('#strings input').all()[1:]:cb.uncheck()
    assert page.locator('#stats b').all_text_contents()==['0','0','—'];assert page.is_disabled('#play');assert page.is_disabled('#export')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    assert not external,external
    browser.close()
print('Chromium: initial state, 36-edge loop, playback/stop, TAB download, empty state, 390px layout, no JS errors or HTTP requests passed')
