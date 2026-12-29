"""Logo de l'application : micro magique à tête de cristal. logo-*.png (coins arrondis) et logo-masque-512.png (plein cadre, Android découpe la forme)"""
import io,base64
from playwright.sync_api import sync_playwright
from PIL import Image
G='/home/claude/kpa/game/'
F=base64.b64encode(open(G+'fonts/andika-latin-700-normal.woff2','rb').read()).decode()
JS="""plein=>{const {etoile,coeur}=KPA.formes,k=plein?.92:.96,t=256*(1-k);
const note=(x,y,s,f)=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse rx="13" ry="10" transform="rotate(-18)" fill="${f}"/><path d="M11 -3V-52Q30 -46 32 -24Q24 -36 11 -36" fill="${f}" stroke="${f}" stroke-width="5" stroke-linejoin="round"/></g>`;
return `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><defs>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6FB5"/><stop offset=".5" stop-color="#9A4FE8"/><stop offset="1" stop-color="#4A2BC0"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A8FFF4"/><stop offset="1" stop-color="#12B5C4"/></linearGradient>
<linearGradient id="m" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE88A"/><stop offset="1" stop-color="#FF9A2E"/></linearGradient>
<filter id="o" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#23104F" flood-opacity=".5"/></filter></defs>
<rect width="512" height="512" rx="${plein?0:112}" fill="url(#f)"/><circle cx="256" cy="215" r="250" fill="url(#h)"/>
<g transform="translate(${t} ${t}) scale(${k})">
<g filter="url(#o)"><g transform="rotate(20 256 230)"><path d="M222 330H290L280 462Q278 482 256 482Q234 482 232 462Z" fill="url(#m)"/><path d="M236 344L242 456" stroke="#FFF7D0" stroke-width="10" stroke-linecap="round" opacity=".8"/><rect x="204" y="318" width="104" height="36" rx="18" fill="#FF5FA8"/><rect x="216" y="325" width="60" height="8" rx="4" fill="#fff" opacity=".55"/></g>
<g transform="translate(-6 -8)"><path d="M256 36L392 116V256L256 336L120 256V116Z" fill="url(#c)" stroke="#fff" stroke-width="16" stroke-linejoin="round"/><path d="M256 36L392 116L346 142L256 90L166 142L120 116Z" fill="#fff" opacity=".55"/><path d="M120 256L166 230L256 282L346 230L392 256L256 336Z" fill="#0A7E9C" opacity=".4"/><path d="M256 88L348 141V231L256 284L164 231V141Z" fill="#fff"/>
<text x="256" y="244" font-family="A" font-weight="700" font-size="168" text-anchor="middle" fill="#3B1E9A">A</text></g></g>
${etoile(414,318,46,'#FFD93B')}${etoile(414,316,20,'#FFF6C2')}${etoile(84,322,25,'#fff')}${note(74,196,1.25,'#fff')}${etoile(432,72,20,'#fff')}${coeur(392,420,24,'#FF9CCB')}</g></svg>`}"""
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':512,'height':512});g.set_content(f"<style>@font-face{{font-family:A;font-weight:700;src:url(data:font/woff2;base64,{F})}}body{{margin:0;background:transparent}}svg{{display:block}}</style><p style='font:700 9px A;position:absolute;opacity:0'>A</p><div id=x></div>")
    g.add_script_tag(path=G+'js/art-heroines.js');g.evaluate('document.fonts.ready')
    for plein,l in((False,[('logo-192',192),('logo-512',512)]),(True,[('logo-masque-512',512)])):
        g.evaluate('([f,p])=>{x.innerHTML=eval(f)(p)}',[JS,plein]);g.wait_for_timeout(200);im=Image.open(io.BytesIO(g.screenshot(omit_background=True)))
        for n,s in l:im.resize((s,s),Image.LANCZOS).save(G+f'img/{n}.png')
