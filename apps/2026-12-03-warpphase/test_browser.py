from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#mismatch').inner_text()=='0 組'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#candidates button').nth(1).click()
    assert page.locator('#candidates button').nth(1).get_attribute('aria-pressed')=='true'
    with page.expect_download() as event: page.click('#save')
    rows=list(csv.DictReader(Path(event.value.path()).read_text(encoding='utf-8-sig').splitlines()))
    assert sum(int(r['count']) for r in rows)==int(page.locator('#count').inner_text().split()[0])
    page.fill('#pattern','A0');assert page.locator('#result').is_hidden()
    page.click('#run');assert '正の整数' in page.locator('#status').inner_text()
    page.fill('#pattern','A3');page.check('#whole');page.click('#run');assert '候補なし' in page.locator('#status').inner_text()
    page.click('#sample');assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: candidate selection, CSV, invalidation, invalid/no solution, reset, mobile overflow, zero JS errors/network: PASS')
