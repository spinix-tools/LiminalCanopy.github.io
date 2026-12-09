from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['8','10','10','12','4','1']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#filter','collision');assert page.locator('#body tr').count()==1
    page.select_option('#norm','exact');assert page.locator('#out').is_hidden();page.click('#run');assert page.locator('#stats strong').first.inner_text()=='7'
    page.select_option('#blank','match');page.click('#run');assert page.locator('#stats strong').first.inner_text()=='8'
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']['totals']['inner']==8
    page.fill('#left','a,b\n1');page.click('#run');assert page.locator('#out').is_hidden();assert '列数' in page.locator('#status').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors;assert not network,network
    b.close()
print('Chromium set_content, sample, filters, normalization, blank policy, JSON download, invalidation, reset, 390px, no JS errors/HTTP: passed')
