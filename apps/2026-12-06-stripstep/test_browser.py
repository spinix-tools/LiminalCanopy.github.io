from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert '独立方式なら可能' in page.locator('#advice').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#min').fill('1');assert not page.locator('#result').is_visible()
    page.locator('#tick').fill('0.1');page.get_by_role('button',name='計画を比較').click()
    assert '累積方式で全区画' in page.locator('#advice').inner_text()
    with page.expect_download() as d: page.locator('#csv').click()
    data=list(csv.reader(Path(d.value.path()).read_text().splitlines()));assert len(data)==9 and data[3][0]=='1' and data[8][0]=='6' and data[3][4]!=''
    page.locator('#base').fill('0');page.get_by_role('button',name='計画を比較').click();assert not page.locator('#result').is_visible()
    page.locator('#reset').click();assert '独立方式なら可能' in page.locator('#advice').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, edit invalidation, feasible plan, CSV, invalid input, reset, 390px, no errors/HTTP: PASS')
