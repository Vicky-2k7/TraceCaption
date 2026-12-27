from playwright.sync_api import sync_playwright
from pathlib import Path as P
import os
tests={'TraceCaption': ('Stale claim', 'ECE leads', 'Review original')}
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--no-sandbox'])
 for n,(initial,value,expected) in tests.items():
  d=P(__file__).resolve().parent
  for width in [1280,375]:
   p=br.new_page(viewport={'width':width,'height':850})
   errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto((d/'index.html').as_uri())
   out=p.locator('output');a=p.locator('input').first
   assert initial in out.inner_text(),(n,out.inner_text(),errors)
   assert p.evaluate('document.body.scrollWidth<=innerWidth'),n
   if n=='EditionRelay':
    p.get_by_text('Confirm reference 15').click();assert 'Approved' in out.inner_text()
   a.fill(value);assert expected in out.inner_text(),(n,out.inner_text())
   a.fill('');assert ('Missing input' if n!='LifeBridge' else 'Ask HR') in out.inner_text()
   p.locator('button').first.click();assert initial in out.inner_text()
   if n!='LifeBridge':
    b=p.locator('textarea').first
    p.locator('#openFile').set_input_files({'name':'cases.csv','mimeType':'text/csv','buffer':b.input_value().encode()})
    with p.expect_download() as download:p.locator('#export').click()
    assert initial in download.value.path().read_text()
    b.fill('');assert 'Missing input' in out.inner_text()
   assert not errors,errors
   p.close()
  print(n,'desktop and mobile passed',flush=True)
 br.close()
