import sys,time,threading,pathlib,types,subprocess
C=pathlib.Path(sys.argv[1]); sys.path.insert(0,str(C/'scripts'))
import edit_server as es
from http.server import ThreadingHTTPServer
srv=ThreadingHTTPServer(('127.0.0.1',4279),es.Handler); threading.Thread(target=srv.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
f=C/'_music/be-still.md'; orig=f.read_text()
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); print('chrome',b.version)
    def cross(ctxargs,label):
        cx=b.new_context(**ctxargs); pg=cx.new_page(); pg.on('console',lambda m:print('  console',m.text[:260]))
        pg.goto('https://example.com/'); f.write_text(orig)
        r=pg.evaluate("""async()=>{const t=setTimeout;return await Promise.race([fetch('http://127.0.0.1:4279/api/section',{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain'},body:JSON.stringify({slug:'be-still',section:'Inspiration',content:'XORIGIN-09'})}).then(r=>'sent '+r.type,e=>'error '+e),new Promise(r=>t(()=>r('timeout'),6000))])}""")
        time.sleep(.3); print(label,'->',r,'| file changed:', 'XORIGIN-09' in f.read_text()); f.write_text(orig); cx.close()
    cross({},'default permissions')
    for perm in ('local-network-access','loopback-network'):
        try: cross({'permissions':[perm]},'granted '+perm)
        except Exception as e: print(perm,'not usable',str(e)[:120])
    # inline editor: page at allowed origin, live HTML + script tag, 4001 forwarded to 4279
    cx=b.new_context(); pg=cx.new_page(); html=pg.request.get('https://jnskm.com/music/be-still/').text()
    print('data-slug present',"data-slug=\"be-still\"" in html)
    html=html.replace('</body>','<script src="/assets/js/inline-edit.js" defer></script></body>')
    pg.on('pageerror',lambda e:print('  pageerror',e))
    def h4000(r):
        u=r.request.url
        if u.endswith('/music/be-still/'): r.fulfill(body=html,content_type='text/html')
        elif 'inline-edit.js' in u: r.fulfill(path=str(C/'assets/js/inline-edit.js'),content_type='text/javascript')
        else: r.fulfill(status=404,body='')
    def h4001(r):
        q=r.request; x=pg.request.fetch(q.url.replace(':4001',':4279'),method=q.method,headers={k:v for k,v in q.headers.items() if k in('origin','content-type')},data=q.post_data)
        r.fulfill(status=x.status,headers=x.headers,body=x.body())
    pg.route('http://localhost:4000/**',h4000); pg.route('http://127.0.0.1:4001/**',h4001)
    pg.goto('http://localhost:4000/music/be-still/'); print('edit buttons',pg.locator('.inline-edit-btn').count())
    h=pg.locator('h2:has-text("Inspiration")'); h.locator('.inline-edit-btn').click(); pg.wait_for_function("!document.querySelector('.inline-edit-area').disabled",timeout=5000)
    pg.fill('.inline-edit-area','EDITOR-09 text'); pg.click('.inline-edit-save'); pg.wait_for_function("/Saved|failed/.test(document.querySelector('.inline-edit-status').textContent)",timeout=5000)
    print('status',pg.inner_text('.inline-edit-status'),'| file has text','EDITOR-09 text' in f.read_text()); 
    print(subprocess.run(['git','-C',str(C),'diff','--stat'],capture_output=True,text=True).stdout); f.write_text(orig); cx.close()
    # HE-2 on live site, moments.json delayed 1.5 s
    cx=b.new_context(); pg=cx.new_page(); pg.route('**/moments.json*',lambda r:(time.sleep(1.5),r.continue_()))
    pg.goto('https://jnskm.com/'); n=pg.evaluate('history.length')
    pg.click('.sam-chip[data-key="weary"]'); pg.evaluate('history.back()'); pg.wait_for_timeout(300)
    v=lambda:{i:pg.locator('#sam-'+i).is_visible() for i in('prompt','result')}
    a=v(); pg.wait_for_timeout(3500); print('HE-2 live: after Back',a,'after load',v(),'state',pg.evaluate('history.state')); b.close()
srv.shutdown()
