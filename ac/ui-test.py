"""Padavan jQuery, patched Apply handler and a stateful simulated CGI."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import parse_qs
import os
root=Path(os.environ.get('WEB','optroot/www'))
here=Path(__file__).parent
options=next(x for x in (here/'rq-manager.sh').read_text().splitlines() if x.startswith('defaults=')).split('=')[1]
asp=(root/'Advanced_AiDisk_others.asp').read_text(errors='replace')
handler=asp[asp.index('function applyRule(){'):asp.index('function validForm(){')]
assert handler.count('rqBeforeApply')==2
panel=asp[asp.index('<script src="/storage3.js"'):asp.index('<script src="/rq-manager.js"></script>')+len('<script src="/rq-manager.js"></script>')]
key='a'*32
vol='volume='+key+'|ext4|/media/Transcend\n'
binding=''
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
 p=b.new_page()
 p.set_default_timeout(6000)
 errors=[];sent=[];state=dict(disk='',opts=options,fail=False)
 p.on('pageerror',lambda e: errors.append(str(e)))
 def serve(r):
    global binding
    path=r.request.url.split('/')[-1]
    if path=='storage':return r.fulfill(body='<meta charset=utf-8><script src="/jquery.js"></script><script>var $j=jQuery.noConflict();function login_safe(){return true;}function support_mtd_rwfs(){return true;}</script>'+(here/'storage.html').read_text(),content_type='text/html')
    if path=='qbt.cgi':
        assert r.request.headers.get('x-padavan-qbt')=='1'
        args=parse_qs(r.request.post_data);op=args['op'][0]
        if op=='rq_list' and args.get('value')==['a800']:body='total=85440\nused=8980\nfree=72062\nprofile=150\nsessions='+state.get('size','4')+'\nready=1\ndone=1\n'
        elif op=='rq_status':body='rwfs=1\nrange=192.168.0.0/24\nresult=Folder saved\n'+state.get('running','')+'user=61646d696e\n'+state['disk']+binding+'options='+state['opts']+'\nlan=192.168.0.6\n'
        elif op=='rq_secret':body='test-temporary'
        elif op=='rq_stop':
            state['running']='result=Stopped\n';body='accepted'
        elif op=='rq_start':
            state['running']='running=1\n';body='accepted'
        elif op=='rq_list':
            dest=args['value'][0].split(':')[1]
            body='OK\n'+('646f776e' if not dest else b'rqbit'.hex())+'\n'
        elif op=='rq_folder':
            kind,disk,folder=args['value'][0].split(':')
            assert disk==key
            binding='drive='+key+'\n'
            if kind in ('f','c'):binding+='folder='+folder+'\nready=1\nbound=1\n'
            body='accepted'
        else:
            assert op=='rq_save'
            body='failed' if state['fail'] else 'accepted'
            if not state['fail']:
                sent.append(args['value'][0])
                state['opts']=sent[-1].split(':',4)[-1]
        return r.fulfill(body=body,content_type='text/plain')
    if path=='jquery.js':return r.fulfill(body=(root/path).read_bytes(),content_type='application/javascript')
    if path in ('storage3.js','qbt-manager.js'):return r.fulfill(body=(here/('storage.js' if path=='storage3.js' else path)).read_bytes(),content_type='application/javascript')
    if path=='rq-manager.js':return r.fulfill(body=(here/'rq-manager.js').read_bytes(),content_type='application/javascript')
    if path.endswith('.css'):return r.fulfill(body=(root/'bootstrap/css'/path).read_bytes(),content_type='text/css')
    r.fulfill(body='<meta charset=utf-8><link href="/bootstrap.min.css" rel="stylesheet"><link href="/main.css" rel="stylesheet"><script src="/jquery.js"></script><script>var $j=jQuery.noConflict(),applied=0;function validForm(){return true;}function showLoading(){}'+handler+'</script><form name="form" style="width:725px"><input type=hidden name=action_mode><input type=hidden name=current_page><input type=hidden name=next_page>'+panel+'</form><script>document.form.submit=function(){applied++}</script><button id="apply" onclick="applyRule()">Apply</button>',content_type='text/html')
 p.route('**/*',serve)
 p.goto('http://padavan.test/')
 assert not p.get_by_text('Apply access settings',exact=True).count()
 for sel in ['#rq_random']:
    assert p.locator(sel).evaluate("""box=>{
      const range=document.createRange()
      range.selectNodeContents(box.nextSibling)
      const t=range.getBoundingClientRect(), c=box.getBoundingClientRect()
      return t.left>=c.right && t.top<c.bottom && t.bottom>c.top
    }"""),sel
 p.check('#rq_random')
 p.fill('#rq_0','3300')
 p.fill('#rq_1','4241')
 p.fill('#rq_2','4241')
 p.click('#apply')
 p.wait_for_function('applied===1')
 assert sent[-1].startswith('0::61646d696e:0:3300:4241:4241:')
 p.reload()
 p.wait_for_function("document.getElementById('rq_0').value==='3300'")
 assert not p.locator('#rq_buffers').is_visible()
 assert 'Save a drive' in p.inner_text('#rq_result') and 'Stop rqbit to edit' not in p.inner_text('#rq_panel')
 for client,title in [('rq','rqbit 9.1.0')]:
    h=p.locator('#'+client+'_panel th').first
    assert h.inner_text()==title+' (built into firmware)'
    assert h.evaluate("el=>getComputedStyle(el).backgroundColor")=='rgb(227, 227, 227)'
 p.check('#rq_24')
 assert p.is_visible('#rq_buffers') and p.is_enabled('#rq_26')
 p.select_option('#rq_26','512')
 p.uncheck('#rq_24')
 assert not p.is_visible('#rq_buffers')
 p.check('#rq_24')
 assert p.input_value('#rq_26')=='512'
 p.click('#apply')
 assert 'separate UDP' in p.inner_text('#rq_result') and p.evaluate('applied')==0
 p.fill('#rq_2','23456');p.select_option('#rq_25','128')
 state['fail']=True
 p.click('#apply');p.wait_for_function("document.getElementById('rq_result').textContent.indexOf('Save failed')>=0")
 assert p.evaluate('applied')==0 and len(sent)==1
 state['fail']=False
 p.click('#apply')
 p.wait_for_function('applied===1')
 assert sent[-1].endswith(':1:128:512:1')
 state['disk']=vol
 p.reload()
 def button(op,client='rq'):
    return p.locator(('#rq_panel' if client=='rq' else '#qbt_panel')+' [data-op="'+op+'"]')
 assert not p.locator('#rq_save').count()
 p.select_option('#rq_drive',key)
 button('drive').click()
 button('browse').click()
 p.select_option('#rq_child','646f776e')
 assert '/media/Transcend/down' in button('folder').inner_text()
 button('openfolder').click()
 p.select_option('#rq_child',b'rqbit'.hex())
 assert '/media/Transcend/down/rqbit' in button('folder').inner_text()
 button('folder').click()
 p.wait_for_function("document.getElementById('rq_dest').textContent==='/down/rqbit on the saved drive'")
 p.fill('#rq_0','3301')
 button('rescan').click()
 button('browse').click()
 p.fill('#rq_newdir','Új mappa')
 button('mkdir').click()
 p.wait_for_function("document.getElementById('rq_dest').textContent==='/Új mappa on the saved drive'")
 assert p.input_value('#rq_0')=='3301'
 state['running']='running=1\n'
 p.reload()
 p.wait_for_function("document.getElementById('rq_status').textContent.includes('Running')")
 assert p.is_disabled('#rq_0') and p.is_disabled('#rq_12') and p.is_enabled('#rq_stop')
 p.goto('http://padavan.test/storage')
 p.wait_for_function("document.getElementById('rq_copy').disabled===false")
 assert p.is_disabled('#rq_restore') and '70.37 MiB' in p.inner_text('#rq_space')
 state['size']='32'
 p.click('#rq_check')
 p.wait_for_function("document.getElementById('rq_space').textContent.includes('32 KiB')")
 assert not errors,errors
 print('rqbit WebUI settings, USB picker, runtime lock, storage and refresh passed')
 b.close()
