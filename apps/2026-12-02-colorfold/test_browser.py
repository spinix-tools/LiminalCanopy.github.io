from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert '19 / 29' in page.locator('#metrics').inner_text()
    assert '18,000' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#budget').fill('0');assert not page.locator('#result').is_visible();page.locator('#run').click();assert '成立不能' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.locator('#mode').select_option('sheet');page.locator('#budget').fill('2');page.locator('#run').click();assert page.locator('#result').is_visible()
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['mode']=='sheet' and data['used']==2 and 1 in data['kept']
    page.locator('#tokens').fill('<script>bad</script>');page.locator('#run').click();assert not page.locator('#result').is_visible()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium HTML:  sample, invalidation, infeasible, sheet mode, JSON download, invalid input, 390px, no external HTTP or JS errors: PASS')
