"""Compare une enfant qui réfléchit et une qui tape au hasard (vraies voix, 75 s de « lettre magique »). usage : hasard.py URL"""
import sys,random,time
from playwright.sync_api import sync_playwright
from robot import charge
from resolutions_setup import SETUP
random.seed(4)
with sync_playwright() as p:
    for mode in('réfléchit','hasard'):
        g=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']).new_page(viewport={'width':1333,'height':800});charge(g,sys.argv[1]);g.mouse.click(600,40);g.evaluate(SETUP)
        g.evaluate("()=>{const p=KPA.profils[0];p.cristaux=0;p.reglages.difficulte=-2;KPA.choisirProfil(p);KPA._l=KPA._b=0;const f=KPA.Moteur.noter;KPA.Moteur.noter=(p,k,r)=>{KPA._l++;if(r.autonome)KPA._b++;f(p,k,r)};const go=()=>{const c=KPA.cadreJeu(()=>0);c.d=1;(async()=>{for(;;)await KPA.jeux.lettre(c)})()};go()}")
        t=time.time();n=0
        while time.time()-t<75:
            r=g.evaluate("""m=>{const s=KPA.cour,q=(s.consigne||[]).join(' ').match(/_([A-Z])\\b/),E=[...s.e.querySelectorAll('.zone .choix')].filter(b=>!b.classList.contains('efface')&&!b.classList.contains('gagne'));if(!E.length||s.gel)return null;let b;if(m){b=E[Math.random()*E.length|0]}else{if(E.some(x=>x.classList.contains('somme')))return null;b=E.find(x=>x.getAttribute('aria-label').toUpperCase()===(q&&q[1]))}if(!b)return null;const r=b.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}""",mode=='hasard')
            if r:g.mouse.click(*r);n+=1
            g.wait_for_timeout(350 if mode=='hasard' else 1200)
        print(f"{mode:10}",g.evaluate("({questions:KPA._l,premierCoup:KPA._b,cristaux:KPA.profil.cristaux,oeuf:KPA.profil.oeuf?KPA.profil.oeuf.n:'-'})"),'touchers',n,flush=True)
