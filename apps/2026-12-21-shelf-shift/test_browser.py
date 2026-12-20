from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    import shutil
    b=p.chromium.launch(headless=True,executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#moves').inner_text()=='2'
    assert page.locator('#kept').inner_text()=='4'
    assert 'B07' in page.locator('#exceptions').inner_text() and 'X99' in page.locator('#exceptions').inner_text()
    page.locator('#next').click(); page.locator('#next').click()
    assert page.locator('#books span').all_inner_texts()==['B01','B02','B03','B04','B05','B06']
    assert page.locator('#next').is_disabled()
    page.locator('#prev').click(); assert page.locator('#progress').inner_text().startswith('1/2')
    page.locator('#reset').click(); assert page.locator('#progress').inner_text().startswith('0/2')
    with page.expect_download() as d: page.locator('#download').click()
    assert len(json.loads(Path(d.value.path()).read_text())['steps'])==2
    page.locator('#observed').fill('A\nA'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '重複' in page.locator('#error').inner_text()
    page.locator('#sample').click(); assert page.locator('#result').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#clear').click(); assert page.locator('#result').is_hidden()
    assert not errors and not external,(errors,external)
    b.close()
print('Chromium HTML insertion UI, navigation, download, validation, reset, 390px and no external requests: PASS')
