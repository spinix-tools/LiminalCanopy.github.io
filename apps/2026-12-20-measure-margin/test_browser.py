from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).with_name('index.html')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    try:
        page.goto(p.as_uri()); mode='file URL'
    except Exception:
        page.close(); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
        page.set_content(p.read_text()); mode='HTML insertion'
    assert '比較不能 1' in page.locator('#summary').inner_text()
    assert '測り方が不明' in page.locator('#res3').inner_text()
    page.select_option('#cm3','outer'); assert '許容外' in page.locator('#res3').inner_text()
    page.fill('#ce','-1'); assert page.locator('#save').is_disabled()
    page.click('#sample'); assert page.locator('#save').is_enabled()
    with page.expect_download() as d:page.click('#save')
    assert 'Could you confirm' in Path(d.value.path()).read_text()
    page.click('#clear'); assert '比較不能 4' in page.locator('#summary').inner_text()
    page.click('#sample'); assert '比較不能 1' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not external,(errors,external)
    print(f'Browser PASS ({mode}): sample, method mismatch, invalid error, reset, TXT download, clear, 390px, no page errors/HTTP requests')
    b.close()
