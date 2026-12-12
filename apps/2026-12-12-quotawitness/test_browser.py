from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#changed').inner_text()=='2'
    assert page.locator('#lost').inner_text()=='1' and page.locator('#gained').inner_text()=='1'
    page.locator('#filter').select_option('lost');assert page.locator('#witness tr').count()==1
    page.locator('#apply').click();assert page.locator('#newQ').input_value()=='7' and page.locator('#changed').inner_text()=='1'
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['r']==7 and len(data['flips'])==1 and data['flips'][0]['type']=='lost'
    page.locator('#equiv').click();assert page.locator('#changed').inner_text()=='0' and '11〜12' in page.locator('#bounds').inner_text()
    page.locator('#newW').fill('bad');assert page.locator('#results').is_hidden();page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#reset').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('#oldW').fill(','.join(['1000']*16));page.locator('#newW').fill(','.join(['1000']*16));page.locator('#oldQ').fill('8001');page.locator('#newQ').fill('8001');page.locator('#run').click();assert page.locator('#changed').inner_text()=='0' and '65536' in page.locator('#total').inner_text()
    assert not errors and not network,(errors,network)
    browser.close()
print('PASS: Chromium input, filters, threshold repair, download, equivalence, invalidation, 390px, maximum size; zero JS exceptions/external HTTP requests')
