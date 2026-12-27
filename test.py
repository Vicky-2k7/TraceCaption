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
   p.get_by_text('Save on device',exact=True).click(timeout=4000)
   with p.expect_download(timeout=4000) as saved:p.get_by_text('Backup JSON',exact=True).click(timeout=4000)
   before=a.input_value()
   p.reload()
   a.fill('')
   picker=p.get_by_label('Import review backup')
   picker.set_input_files(saved.value.path())
   p.wait_for_function("document.querySelector('input').value!==''",timeout=3000)
   assert a.input_value()==before
   picker.set_input_files({'name':'bad.json','mimeType':'application/json','buffer':b'{"app":"other"}'})
   p.get_by_text('Invalid backup.',exact=False).wait_for(timeout=3000)
   assert a.input_value()==before
   p.get_by_text('Delete',exact=True).click()
   p.get_by_text('Backup JSON',exact=True).wait_for(state='detached',timeout=3000)
   if n=='LifeBridge':
    for sample,expected_text in [('coverage begins on 1 July','Possible start'),('last working day','Employment date'),('cover ends on 1 May','Possible end'),('coverage may start','Ask HR')]:
     p.get_by_label('HR sentence').fill(sample)
     p.get_by_text('Review wording',exact=True).click()
     p.get_by_text(expected_text,exact=False).first.wait_for(timeout=2000)
     assert a.input_value()==before
   assert not errors,errors
   p.close()
  print(n,'desktop and mobile passed',flush=True)
 br.close()
