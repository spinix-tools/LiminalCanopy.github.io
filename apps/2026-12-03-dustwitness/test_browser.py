from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parent
with TemporaryDirectory() as td, sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':850},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='2'; assert page.locator('#single').inner_text()=='3'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#support').evaluate('(el)=>{el.value=1;el.dispatchEvent(new Event("input"))}')
    assert page.locator('#csv').is_disabled();page.locator('#run').click();assert page.locator('#count').inner_text()=='5'
    with page.expect_download() as d: page.locator('#csv').click()
    assert len(Path(d.value.path()).read_text().splitlines())==6
    page.select_option('#view','0')
    with page.expect_download() as d: page.locator('#png').click()
    assert Image.open(d.value.path()).size==(480,320)
    page.locator('#clear').click();assert page.locator('#count').inner_text()=='—'
    paths=[]
    for k in range(3):
        im=Image.new('RGB',(240,160),(190,190,190));draw=ImageDraw.Draw(im);draw.ellipse((95,65,105,75),fill=(130,130,130));draw.ellipse((35+k*40,105,45+k*40,115),fill=(120,120,120));f=Path(td)/f'{k}.png';im.save(f);paths.append(str(f))
    page.locator('#files').set_input_files(paths);expect(page.locator('#count')).to_have_text('1');assert page.locator('#single').inner_text()=='3'
    page.locator('#files').set_input_files(paths[:1]);expect(page.locator('#status')).to_contain_text('2〜6');assert page.locator('#csv').is_disabled()
    other=Path(td)/'wrong.png';Image.new('RGB',(250,160)).save(other);page.locator('#files').set_input_files([paths[0],str(other)]);expect(page.locator('#status')).to_contain_text('ピクセル寸法')
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors;assert not external,external
    print('Chromium: set_content, demo, threshold invalidation, CSV/PNG downloads, 3 image upload, invalid count/dimensions, mobile, no JS errors or external requests: PASS')
    browser.close()
