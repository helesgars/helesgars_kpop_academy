from playwright.sync_api import sync_playwright
G='/home/claude/kpa/game/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':512,'height':512});g.set_content('<style>body{margin:0}.h-clos,.h-b-o{display:none}</style><div id=x></div>')
    for f in('js/art-heroines.js','js/art-amis.js'):g.add_script_tag(path=G+f)
    g.evaluate("""()=>{x.innerHTML='<div style="width:512px;height:512px;overflow:hidden;background:radial-gradient(circle at 50% 40%,#FF9CD6,#7B3FD0 75%);position:relative"><svg viewBox="0 0 512 512" style="position:absolute;inset:0">'+KPA.formes.etoile(256,250,225,'#FFD93B')+'</svg><div style="position:absolute;left:86px;top:62px;width:340px">'+KPA.heroine(KPA.lookBase('soline'),{sansOmbre:1})+'</div></div>'}""")
    for s in(512,192):
        g.screenshot(path='/tmp/i.png');from PIL import Image;Image.open('/tmp/i.png').convert('RGB').resize((s,s),Image.LANCZOS).save(G+f'img/icone-{s}.png')
