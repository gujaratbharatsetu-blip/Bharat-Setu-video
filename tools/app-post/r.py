from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=p.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport={'width':1080,'height':1350});g.goto('file:///home/claude/promo/p.html');g.wait_for_timeout(900);g.screenshot(path='BharatSetu_App_Post.png')
