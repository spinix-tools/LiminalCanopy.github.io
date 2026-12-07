from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1050},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['8','6','2']
    assert page.locator('#boards tr').count()==2
    assert page.locator('#boards tr').nth(1).locator('td').all_text_contents()==['Board B','4/4','2/4','2']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.check('#blank'); assert page.locator('#export').is_disabled(); assert page.locator('#results').is_hidden()
    page.click('#run'); assert page.locator('#metrics strong').all_text_contents()==['8','7','1']
    with page.expect_download() as info: page.click('#export')
    data=json.loads(Path(info.value.path()).read_text()); assert data['filled']==7 and data['missing'][0]['legend']=='Shift'
    page.fill('#demand','bad'); page.click('#run'); assert page.locator('#error').inner_text() and page.locator('#export').is_disabled()
    page.fill('#demand','<img src=x onerror=alert(1)>,X,1,R4,1'); page.fill('#stock',''); page.click('#run'); assert page.locator('#boards img').count()==0 and '<img' in page.locator('#boards').inner_text()
    page.click('#sample'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content: sample, blank substitution, invalidation, JSON download, invalid input, literal HTML, reset, 390px, no JS errors/HTTP requests passed')
