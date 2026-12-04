from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert page.locator('#metrics strong').all_text_contents()==['3','2','1','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#filter').select_option('unknown');assert page.locator('#rows tr').count()==1
    with page.expect_download() as info:page.locator('#download').click()
    saved=Path(info.value.path()).read_text();assert len(saved.splitlines())==8 and 'unknown,0.5,3,0.5,2,10' in saved
    page.locator('#age').fill('20');assert page.locator('#download').is_disabled();assert page.locator('#results').is_hidden()
    page.locator('#run').click();assert page.locator('#metrics strong').all_text_contents()==['4','2','1','0']
    page.locator('#surfaceFile').set_input_files({'name':'surface.csv','mimeType':'text/csv','buffer':b'minute,surface\n0,20\n1,20'})
    page.wait_for_function("document.querySelector('#surface').value==='minute,surface\\n0,20\\n1,20'")
    page.locator('#run').click();page.locator('#filter').select_option('all');assert page.locator('#rows tr').count()==2
    page.locator('#air').fill('bad');page.locator('#run').click();assert page.locator('#download').is_disabled();assert page.locator('#message').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, filter, download, invalidation, file import, errors, mobile overflow, zero HTTP requests passed')
