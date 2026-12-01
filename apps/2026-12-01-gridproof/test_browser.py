from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert 'アフィン' in page.locator('#status').inner_text()
    for id,suffix in [('base','.svg'),('correct','.svg'),('report','.json')]:
        with page.expect_download() as d: page.locator('#'+id).click()
        assert d.value.suggested_filename.endswith(suffix)
        data=Path(d.value.path()).read_text()
        if id=='report': assert json.loads(data)['selected']==2
        else: assert '210mm' in data and '<svg' in data
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#x4').fill('20');assert page.locator('#correct').is_disabled()
    page.locator('#run').click();assert '適合モデルなし' in page.locator('#status').inner_text()
    page.locator('#x4').fill('');page.locator('#run').click();assert '入力エラー' in page.locator('#status').inner_text()
    page.locator('#zero').click();assert '平行移動' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: model selection, 3 downloads, stale results, holdout, invalid input, mobile, no JS errors/network PASS')
