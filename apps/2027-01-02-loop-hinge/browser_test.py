from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#base').inner_text()=='2 st' and page.locator('#loss').inner_text()=='0 st'
    page.locator('[data-cut="0"]').click();assert page.locator('#loss').inner_text()=='2 st'
    page.locator('#clip').click();page.wait_for_function("document.querySelector('#audio').textContent.includes('再生中')")
    page.locator('#stop').click();assert page.locator('#audio').inner_text()=='停止中'
    page.locator('#carry').click();page.wait_for_function("document.querySelector('#audio').textContent.includes('再生中')")
    page.locator('#stop').click()
    for id,header in [('save','cut,loss_steps,cut_notes,selected'),('rot','pitch,start,length,velocity')]:
        with page.expect_download() as d:page.locator('#'+id).click()
        content=Path(d.value.path()).read_text();assert content.startswith(header)
    page.locator('#notes').fill('60,0,0,90');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '1行目' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#loss').inner_text()=='0 st'
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    assert not remote,remote
    print('Chromium: ranking, selection, audio start/stop, 2 CSV downloads, invalidation, error/reset, mobile width, no JS errors/HTTP requests passed')
    browser.close()
