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
   errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('https://app.test/',lambda r:r.fulfill(content_type='text/html',body=(d/'index.html').read_text()));p.goto('https://app.test/')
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
    p.locator('button').first.click();assert initial in out.inner_text()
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
   p.on('dialog',lambda dialog:dialog.accept())
   def click(label):p.get_by_role('button',name=label,exact=True).click(timeout=4000)
   def expect(text):p.get_by_text(text,exact=False).first.wait_for(timeout=4000)
   def fake(route):
    op=route.request.post_data_json['op']
    body=route.request.post_data_json
    if op=='save':
     assert 'values' not in body
     cache['cipher']=body['cipher'];ans={'id':'sample','token':'test'}
    elif op=='read':ans=cache
    elif op=='remove':ans={'removed':True}
    else:ans={'text':'Synthetic draft fixture'}
    route.fulfill(json=ans,headers={'Access-Control-Allow-Origin':'*'})
   cache={}
   p.route('**/api/workspace',fake)
   click('Prepare evidence');assert p.get_by_label('Evidence to send').input_value()
   click('Quick draft');expect('Template ready')
   p.evaluate("Object.defineProperty(window,'LanguageModel',{configurable:true,value:{availability:async()=>'available',create:async()=>({prompt:async()=> 'ECE ranks highest at 86%.',destroy(){}})}})")
   click('Quick draft');expect('On-device AI')
   p.evaluate("void (window.Worker=class {postMessage(){queueMicrotask(()=>this.onmessage({data:{text:'Test worker response'}}))} terminate(){}})")
   click('Generate with free AI');expect('Calculated caption');assert '86%' in p.get_by_label('Editable AI draft').input_value()
   click('Save encrypted copy');expect('Saved. Copy')
   a.fill('');click('Restore cloud copy');expect('Cloud copy restored')
   assert a.input_value()==before
   click('Delete cloud copy');expect('Cloud copy deleted')
   p.route('**/api/workspace',lambda r:r.fulfill(status=503))
   p.reload();p.evaluate("void (window.Worker=class {postMessage(){} terminate(){}})");click('Prepare evidence');click('Generate with free AI');click('Cancel generation');expect('Generation stopped')
   if n=='LifeBridge':
    p.evaluate("window.print=()=>window.printed=true");click('Print summary');assert p.evaluate('window.printed')
    assert p.locator('a[href^="mailto"]').get_attribute('href').startswith('mailto:')
   elif n=='SeatProof':click('Compare reopenings');expect('additional assignments')
   elif n=='GaugeRecall':
    click('Read image');expect('Select a PNG')
    p.get_by_label('OCR transcription').fill('41,G7,8,shaft diameter');click('Use checked rows')
   elif n=='TraceCaption':
    click('Align and verify');expect('Aligned by category')
    p.get_by_label('Current export').fill('XYZ,89');click('Align and verify');expect('Categories changed')
   elif n=='LiftLink':
    click('Apply local closure');expect('Example report valid')
    p.route('**/api/alerts',lambda r:r.fulfill(json={'notices':[],'at':'2026-12-01'}))
    click('Get MBTA notices')
   elif n in ('CiteTriage','LotLens'):
    p.route('**/api/lookup*',lambda r:r.fulfill(json={'text':'sample reference','url':'https://example.org'}))
    click('Search public records')
    if n=='CiteTriage':click('Audit draft')
   elif n=='EditionRelay':
    click('Publish number');expect('Confirm a numeric reference first')
   assert not errors,errors
   p.close()
  print(n,'desktop and mobile passed',flush=True)
 br.close()

