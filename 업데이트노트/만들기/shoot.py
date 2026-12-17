import json, sys
from playwright.sync_api import sync_playwright
D = json.load(open('/home/claude/shots/dump.json'))
M = '/home/claude/m5/meatball5'
base = f'''<link rel="stylesheet" href="file://{M}/style.css"><link rel="stylesheet" href="file://{M}/win.css"><link rel="stylesheet" href="file:///home/claude/m5/meatball5-game/game.css">
{D['head']}
<style>:root{{--mb4-ink:rgb(43,37,35);--mb4-surface:rgb(255,253,249);--mb4-accent:rgb(226,135,107);--SmartThemeBodyColor:rgb(43,37,35);--mainFontFamily:'Noto Sans CJK KR',sans-serif}}
html,body{{margin:0;background:#f4f1ec;font-family:'Noto Sans CJK KR',sans-serif;color:rgb(43,37,35)}}
#stage{{padding:18px;display:inline-block}}
#mb4-win{{position:relative!important;inset:auto!important;left:auto!important;top:auto!important;right:auto!important;bottom:auto!important;transform:none!important;display:flex!important;opacity:1!important;visibility:visible!important;max-height:none!important;height:auto!important}}
#mb4-win .mb4-body{{max-height:none!important;overflow:visible!important}}
#mb4-panel{{position:relative!important;inset:auto!important;transform:none!important;height:auto!important;max-height:none!important}}
#chat{{width:560px;background:#fffdf9;padding:10px 16px;border-radius:12px}}
.mes{{margin:10px 0}} .mes[is_user="true"] .mes_text{{background:#eef4ff;padding:8px 12px;border-radius:10px}}
.ch_name{{font-weight:700;font-size:13px;opacity:.7;margin-bottom:4px}} .mes_text p{{margin:0;line-height:1.6;font-size:15px}}
</style>'''
def page(body, w):
    return f'<!doctype html><html class="{D["rootClass"]}"><head><meta charset="utf-8">{base}</head><body><div id="stage" style="width:{w}px">{body}</div></body></html>'
which = sys.argv[1:] or ['store','bag','heart','who','world','home','chat','panel']
W = {'loot':600,'apoc':600,'world':400,'store':400,'bag':400,'heart':400,'who':400,'home':400,'chat':600,'panel':340}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width':1000,'height':900}, device_scale_factor=2)
    for k in which:
        open(f'/home/claude/shots/{k}.html','w').write(page(D[k], W[k]))
        pg.goto(f'file:///home/claude/shots/{k}.html'); pg.wait_for_timeout(600)
        pg.locator('#stage').screenshot(path=f'/home/claude/shots/{k}.png')
    b.close()
print('ok')
