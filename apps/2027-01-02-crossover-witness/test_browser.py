from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; http=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '-53.48 dB' in page.locator('#metrics').inner_text()
    page.locator('#wet').fill('0'); assert '0.00 dB' in page.locator('#metrics .metric').last.inner_text()
    page.locator('#f2').fill('300');assert page.locator('#csv').is_disabled()
    page.locator('#reset').click();assert page.locator('#csv').is_enabled()
    with page.expect_download() as d:page.locator('#csv').click()
    lines=Path(d.value.path()).read_text().splitlines();assert len(lines)==402
    page.locator('#play').click();page.wait_for_function("document.querySelector('#status').textContent==='再生中'")
    page.locator('#stop').click();assert page.locator('#status').inner_text()=='停止'
    page.locator('#mode').select_option('3');page.locator('#play').click();page.wait_for_function("document.querySelector('#status').textContent==='試聴完了'",timeout=7000)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not http,(errors,http)
    browser.close()
print('Chromium: input, invalidation, reset, CSV (401 data rows), audio stop/end, 390px layout, no HTTP or JS errors: PASS')
