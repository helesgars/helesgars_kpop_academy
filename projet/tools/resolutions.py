"""Captures et contrôle des débordements à chaque résolution"""
import sys
from playwright.sync_api import sync_playwright
from robot import RAPIDE,charge
RES=[(2000,1200,1),(1920,1080,1),(1280,800,1),(1024,600,1),(1333,800,1.5),(800,360,2),(1138,640,1),(400,820,2)]
CHK="""()=>{const o=[];document.querySelectorAll('.scene:not(.sort) button,.scene:not(.sort) .perso,.scene:not(.sort) .carton,.scene:not(.sort) .tire').forEach(e=>{if(e.closest('.defile')||e.classList.contains('etoile-tombe'))return;const b=e.getBoundingClientRect();if(b.width&&(b.left<-14||b.top<-14||b.right>innerWidth+14||b.bottom>innerHeight+14))o.push((e.getAttribute('aria-label')||e.className)+' '+[b.left,b.top,b.right,b.bottom].map(Math.round))});
const B=[...document.querySelectorAll('.scene:not(.sort) .rond,.scene:not(.sort) .choix,.scene:not(.sort) .badge,.scene:not(.sort) .tuile,.scene:not(.sort) .gros,.scene:not(.sort) .tire,.scene:not(.sort) .item')].filter(e=>!e.closest('.defile')).map(e=>[e,e.getBoundingClientRect()]);for(let i=0;i<B.length;i++)for(let j=0;j<i;j++){const[a,x]=B[i],[b,y]=B[j];if(a.contains(b)||b.contains(a))continue;const w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(w>8&&h>8&&w*h>.12*Math.min(x.width*x.height,y.width*y.height))o.push('SUPERPOSE '+a.getAttribute('aria-label')+'/'+b.getAttribute('aria-label'))}return o}"""
SETUP="""()=>{KPA.profils.length=0;const a=KPA.nouveauProfil('naia','#22C7C2','lune'),b=KPA.nouveauProfil('soline','#FF5FA8','etoile');for(const p of[a,b]){p.accueilli=true;KPA.profils.push(p)}KPA.Moteur.placer(a,[...'AOIMLUSERFNPTVDJCB'],[...'AOIMLUS'],[...'AOIMLUS']);a.recent=Array(14).fill(1);a.album=[...'AOIMLUSERFNPTVDJCBGZHKQYXW'];a.cristaux=1277;a.missions=6;a.look.ami='filou';a.possede.push('ami:filou','meuble:lampe','meuble:peluche');a.places={lampe:{x:.9,y:.85}};a.reglages.difficulte=1}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for W,H,d in RES:
        g=b.new_context(viewport={'width':W,'height':H},device_scale_factor=d if len(sys.argv)<2 else 1).new_page();g.on('pageerror',lambda e:print('ERR',e));charge(g);tot=0;g.evaluate(RAPIDE)
        def v(n,ms=800):
            global tot
            g.wait_for_timeout(ms);r=g.evaluate(CHK);g.screenshot(path=f'/tmp/v_{W}_{n}.jpg',type='jpeg',quality=80);
            if r:print(W,H,n,r[:6])
        v('accueil');g.evaluate("void KPA.X.nouveau()");v('nouveau');g.evaluate(SETUP);g.evaluate("KPA.X.profils()");v('profils');g.evaluate("KPA.choisirProfil(KPA.profils[0])")
        for n in('monde','ville','jeux','album','loge','concert'):g.evaluate(f"void KPA.X.{n}()");v(n)
        for j in('lettre','chasse','paires','memory','pluie','trace','micro','puzzle','objets','mot'):g.evaluate(f"void KPA.X.libre('{j}')");v('j_'+j,1400 if j!='pluie' else 5000)
        for q in range(1,5):g.evaluate(f'KPA.profil.missions={q*12+4};void KPA.X.ville({q})');v(f'quartier{q}')
        g.evaluate("void KPA.X.recompense(20,['A','O','I'])");v('recompense',4200);print('fait',W,H)
