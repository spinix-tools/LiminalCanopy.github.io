from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['2','0','2','2']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#review select').nth(0).select_option('9784101092058')
    page.locator('#review select').nth(1).select_option('9784000000000')
    assert page.locator('#stats strong').all_text_contents()==['2','2','0','0']
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['reviewed']['confirmed'])==2 and not data['reviewed']['missing']
    page.locator('#expected').fill('9784000000000'); assert page.locator('#results').is_hidden()
    page.locator('#observed').fill('9784000000001\n9784000000001');page.locator('#run').click()
    page.locator('#review select').nth(0).select_option('9784000000000')
    assert page.locator('#review select').nth(1).locator('option[value="9784000000000"]').is_disabled()
    page.locator('#review select').nth(0).select_option('')
    assert page.locator('#review select').nth(1).locator('option[value="9784000000000"]').is_enabled()
    page.locator('#observed').fill('<img src=x onerror=alert(1)>');page.locator('#run').click()
    assert page.locator('#review img').count()==0
    page.locator('#expected').fill('bad');page.locator('#run').click();assert page.locator('#results').is_hidden() and page.locator('#error').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('PASS: inline HTML, sample, confirmation, JSON download, capacity, undo, invalidation, injection, error, 390px, zero JS errors/HTTP requests')
