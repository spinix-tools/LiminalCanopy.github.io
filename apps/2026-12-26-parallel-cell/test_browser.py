from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#out').is_visible()
    assert page.locator('#out .metric strong').all_text_contents()==['3','6','4','32','2','4','4','32']
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['A']['alignedLines']==6
    page.locator('#wa').fill('10');assert page.locator('#out').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert '配置不能' in page.locator('#out').inner_text()
    page.locator('#data').fill('1,2\n3');page.locator('#run').click();assert page.locator('#out').is_hidden()
    page.locator('#reset').click();assert page.locator('#out').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium inline: sample, export, invalidation, impossible, invalid input, reset, 390px, zero HTTP and JS errors passed')
