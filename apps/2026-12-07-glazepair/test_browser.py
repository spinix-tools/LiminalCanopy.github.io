from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#stats strong').all_text_contents()==['0/15','4/15','5枚']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#csv').click()
    csv=Path(d.value.path()).read_text(encoding='utf-8-sig')
    assert 'recommended_tile' in csv and 'A→C' in csv and 'D→A' in csv
    page.locator('#apply').click()
    assert page.locator('#stats strong').first.inner_text()=='4/15'
    page.locator('#sample').click()
    page.get_by_role('button',name='A',exact=True).click()
    assert page.get_by_role('button',name='A',exact=True).get_attribute('aria-pressed')=='false'
    page.locator('#sample').click()
    page.locator('#budget').fill('0')
    assert page.locator('#stats strong').all_text_contents()==['0/15','0/15','0枚']
    assert page.locator('#apply').is_disabled()
    page.locator('#count').select_option('8'); page.locator('#budget').fill('64')
    assert page.locator('#stats strong').all_text_contents()==['0/28','28/28','64枚']
    page.locator('#apply').click(); assert page.locator('#stats strong').all_text_contents()==['28/28','28/28','0枚']
    page.locator('#clear').click(); assert page.locator('#stats strong').first.inner_text()=='0/28'
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#count').select_option('8');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors;assert not external,external
    print('Chromium set_content: sample, download, apply, toggle, zero/max budget, resize, clear, mobile 6/8, no errors/network PASS')
    browser.close()
