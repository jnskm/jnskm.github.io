from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); pg=b.new_page(); held=[]
    pg.route('**/moments.json*',lambda r:held.append(r)); pg.goto('https://jnskm.com/')
    v=lambda:{i:pg.locator('#sam-'+i).is_visible() for i in('prompt','result')}
    pg.click('.sam-chip[data-key="weary"]'); pg.wait_for_timeout(300); print('loading',v(),'held',len(held))
    pg.evaluate('history.back()'); pg.wait_for_timeout(500); print('after Back',v(),pg.evaluate('history.state'))
    [r.continue_() for r in held]; pg.wait_for_timeout(2500); print('after data arrives',v(),pg.evaluate('history.state')); b.close()
