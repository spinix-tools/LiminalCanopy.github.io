from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#fixed').inner_text()=='15.64'
    assert page.locator('#balanced').inner_text()=='5.38'
    assert page.locator('#rows tr').count()==5
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    for mode in ['A','B']:
        page.click('#play'+mode)
        page.wait_for_function(f'document.querySelector("#audio").textContent==="{mode} 再生中"')
        page.click('#stop');assert page.locator('#audio').inner_text()==''
    with page.expect_download() as dl: page.click('#export')
    data=json.loads(Path(dl.value.path()).read_text());assert len(data['chords'])==5 and abs(data['M']-5.37657)<1e-4
    page.fill('#seq','C D');assert not page.locator('#results').is_visible();page.click('#run');assert '共通音がありません' in page.locator('#error').inner_text()
    page.click('#alternate');assert page.locator('#results').is_visible()
    page.click('#reset');assert page.locator('#balanced').inner_text()=='5.38'
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium UI/audio start-stop/JSON/invalid input/mobile width passed; no JS errors or HTTP requests')
