import io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
G='/home/claude/kpa/game/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1200});g.on('pageerror',lambda e:print('ERR',e))
    g.set_content('<style>.h-clos,.h-b-o{display:none}body{margin:0;background:transparent}svg{display:block}</style><div id=x></div>')
    for f in(G+'js/art-heroines.js',G+'js/art-amis.js','decors.js'):g.add_script_tag(path=f)
    for k in g.evaluate('Object.keys(D)'):
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        w,h=(400,400) if k.startswith('ile') else (900,600) if k.startswith('puz') else(1920,1200)
        g.evaluate('k=>{x.innerHTML=D[k]()}',k)
        im=Image.open(io.BytesIO(g.screenshot(clip=dict(x=0,y=0,width=w,height=h),omit_background=True)))
        if w==1920: im=im.resize((1600,1000),Image.LANCZOS)
        im.save(G+f'img/{k}.webp',quality=84,method=4)
