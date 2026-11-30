from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#verdict').inner_text()=='開始行ベースの差分 3件'
    assert '列数不一致 0件' in page.locator('#stats').inner_text()
    assert page.locator('#diff tr').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#multi'); assert '境界変更' in page.locator('#diff').inner_text(); assert 'Bのみ' in page.locator('#diff').inner_text()
    with page.expect_download() as d: page.click('#save')
    obj=json.loads(Path(d.value.path()).read_text());assert obj['A']['rows'][1]['cells'][1]=='一行目\n二行目';assert obj['changed']==3
    page.fill('#source','"a"x,b');assert page.locator('#save').is_disabled();assert page.locator('#results').is_hidden()
    page.click('#run');assert '比較不能' in page.locator('#verdict').inner_text()
    page.fill('#expected','0');page.click('#run');assert '整数' in page.locator('#error').inner_text()
    page.click('#sample');page.select_option('#db',';');page.click('#run');assert '差分 0件' in page.locator('#verdict').inner_text();assert page.locator('#diff tr').count()==0
    page.uncheck('#only');assert page.locator('#diff tr').count()==3
    page.fill('#source','<img src=x onerror=alert(1)>;x,y');page.click('#run');assert page.locator('img').count()==0
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('Chromium UI, download, invalidation, parse error, filters, inert text, mobile, no HTTP / JS exceptions: passed')
