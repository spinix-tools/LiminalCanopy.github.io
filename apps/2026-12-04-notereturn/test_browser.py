from pathlib import Path
import json, tempfile
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':950}); errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e))); page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows .item').count()==3
    assert page.evaluate('report.rows.map(r=>r.status)')==['完全往復','要確認: 元位置への戻りなし','不一致: 注先IDなし']
    assert page.evaluate('report.rows[1].suggestion')=='text/ch1.xhtml#r2'
    assert len(page.evaluate('report.issues'))==1
    page.locator('#only').check(); assert page.locator('#rows .item').count()==2; page.locator('#only').uncheck()
    cases=page.evaluate('''()=>{const a=(s)=>audit([['a.xhtml',wrap(s)]]);const r=(h,id='r')=>`<a id="${id}" role="doc-noteref" href="${h}">1</a>`;const n=(id,body)=>`<aside id="${id}" epub:type="footnote">${body}</aside>`;return [a(r('#n')+n('n','<a href="#r">back</a>')).rows[0].status,a(r('#n')+n('n','')+n('n','')).rows[0].status,a(r('#n')+r('#n')+n('n','')).rows[0].status,a(r('b.xhtml#n')).rows[0].status,a(r('https://example.com/#n')).rows[0].status,a(r('#n')+'<p id="n">ordinary</p>').rows[0].status,audit([['a.xhtml','<html>']]).parsed,a(r('#%E6%B3%A8')+n('注','<a href="#r">back</a>')).rows[0].status,audit([['a.xhtml','<!DOCTYPE html>'+wrap('')]]).parsed,a(r('#n')+n('n','<a role="doc-noteref" href="#r">back</a>')).rows.length]}''')
    assert cases==['完全往復','不一致: 注先ID重複','不一致: 参照IDなし・重複','未判定: 文書未入力','未判定: 外部・形式外','未判定: 注の明示なし',0,'完全往復',0,1],cases
    # 100 separate cross-file source locations; a shared note has returns for even references only.
    assert page.evaluate('''()=>{const a=Array.from({length:100},(_,i)=>['text/c'+i+'.xhtml',wrap('<a id="r" role="doc-noteref" href="../notes.xhtml#n">1</a>')]);a.push(['notes.xhtml',wrap('<aside role="doc-footnote" id="n">'+Array.from({length:50},(_,i)=>'<a href="text/c'+i*2+'.xhtml#r">back</a>').join('')+'</aside>')]);return audit(a).rows.every((r,i)=>i%2===0?r.status==='完全往復':r.suggestion==='text/c'+i+'.xhtml#r')}''')
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)/'book';(d/'text').mkdir(parents=True)
        for name,content in page.evaluate('demo()'):(d/name).write_text(content)
        page.locator('#folder').set_input_files(str(d));page.wait_for_function("document.getElementById('status').textContent.startsWith('検査完了')")
        assert page.evaluate('report.rows.length')==3
        with page.expect_download() as dl:page.locator('#save').click()
        assert json.loads(Path(dl.value.path()).read_text())['rows'][1]['suggestion']=='text/ch1.xhtml#r2'
        page.locator('#files').set_input_files({'name':'bad.xhtml','mimeType':'application/xhtml+xml','buffer':b'\xff'});page.wait_for_function("document.getElementById('status').textContent !== '読み込み中'")
        assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    b.close()
print('PASS: sample, 10 edge cases, 100 cross-file references, folder upload, JSON download, invalid UTF-8, filter, reset, mobile, no requests or JS errors')
