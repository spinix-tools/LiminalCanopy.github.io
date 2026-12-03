from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent

def fixture(path, cps):
    fb=FontBuilder(1000,isTTF=True); names=['.notdef']+[f'g{i}' for i in range(len(cps))]; fb.setupGlyphOrder(names); fb.setupCharacterMap(dict(zip(cps,names[1:])))
    fb.setupGlyf({n:TTGlyphPen(None).glyph() for n in names}); fb.setupHorizontalMetrics({n:(500,0) for n in names}); fb.setupHorizontalHeader(ascent=800,descent=-200); fb.setupNameTable({'familyName':'Synthetic test','styleName':'Regular'}); fb.setupOS2(); fb.setupPost(); fb.save(path)

with TemporaryDirectory() as tmp:
    tmp=Path(tmp); a=tmp/'base.ttf'; b=tmp/'extra.ttf'; fixture(a,[65,66,67,0x65e5]); fixture(b,[0x20ac,0x3a9,0x1f600]); paths=[a,b]; cases=[]
    for path in paths:
        font=TTFont(path); cmap=font.getBestCmap(); samples=set(range(32,256))|set(cmap)|{0x1f600,0x20ac,0x3a9,0x65e5,0x10ffff}; cases.append({'path':str(path),'cases':[[c,c in cmap and cmap[c]!='.notdef'] for c in sorted(samples)]})
    p=tmp/'cases.json'; p.write_text(json.dumps(cases)); subprocess.run(['node',str(ROOT/'test.cjs'),str(p)],check=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True); errors=[]; requests=[]; page.on('pageerror',lambda e:errors.append(str(e))); page.on('request',lambda r:requests.append(r.url))
        page.set_content((ROOT/'index.html').read_text()); assert '330.0 KiB' in page.locator('#metrics').inner_text(); assert '11/12' in page.locator('#metrics').inner_text(); page.screenshot(path=str(ROOT/'desktop.png'),full_page=True)
        page.select_option('#goal','count'); assert page.locator('#result').is_hidden(); page.click('#run'); assert '1000.0 KiB' in page.locator('#metrics').inner_text()
        page.locator('#files').set_input_files([str(a),str(b)]); page.locator("#primary option:nth-child(2)").wait_for(state="attached"); page.fill('#copy','A€😀X'); page.click('#run'); assert '3/4' in page.locator('#metrics').inner_text(); assert '未収録 1種類' in page.locator('#summary').inner_text()
        with page.expect_download() as d: page.click('#save')
        data=json.loads(Path(d.value.path()).read_text()); assert data['count']==2 and data['bytes']==a.stat().st_size+b.stat().st_size; assert next(x for x in data['rows'] if x['ch']=='X')['assigned']==-1
        page.locator('#files').set_input_files({'name':'bad.ttf','mimeType':'application/octet-stream','buffer':b'bad'}); page.locator("#status.error").wait_for(state="visible"); assert page.locator('#result').is_hidden(); assert page.locator('#run').is_disabled()
        page.click('#demo'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(ROOT/'mobile.png'),full_page=True); assert not errors,errors; assert not [r for r in requests if r.startswith(('http:','https:'))],requests; browser.close()
    print('Chromium: set_content (file URL blocked), real synthetic TTF upload, goal switch, invalidation, JSON download, bad font, 390px width, no errors or HTTP requests passed')
