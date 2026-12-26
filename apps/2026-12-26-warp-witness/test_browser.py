from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['1','2','2']
    assert page.locator('#pstrip .warn').count()==2
    page.locator('#plan').fill('AAA');page.locator('#actual').fill('AA');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert page.locator('#metrics strong').all_text_contents()==['1','3','3']
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['paths']=='3'
    page.locator('#actual').fill('X');page.locator('#run').click();assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#metrics strong').all_text_contents()==['1','2','2']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, ambiguity, invalidation, JSON download, invalid input, reset, 390px, zero JS errors/HTTP requests passed')
