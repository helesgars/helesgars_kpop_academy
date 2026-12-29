"""Captures des jeux d'action en cours de partie, joués par le robot : jeux_shot.py L H"""
import sys
from playwright.sync_api import sync_playwright
from robot import charge,RAPIDE,Bot
from resolutions_setup import SETUP
from PIL import Image
W,H=int(sys.argv[1]),int(sys.argv[2]);js=['glisse','nuages','gourmand','canon','piano','lampe','vol','defi']
with sync_playwright() as p:
    g=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']).new_page(viewport={'width':W,'height':H});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));charge(g);g.evaluate(RAPIDE);g.evaluate(SETUP)
    g.evaluate("()=>{const p=KPA.profils[0];p.missions=16;p.intro=KPA.DEBLOQUE.map(d=>d.id);p.reglages.difficulte=0;p.charge=4;KPA.choisirProfil(p)}")
    fs=[]
    for i,j in enumerate(js):
        g.evaluate(f"void KPA.X.libre('{j}')");B=Bot(g,.1);g.wait_for_timeout(900)
        for _ in range({'nuages':7,'gourmand':3,'canon':3,'piano':3,'defi':8,'glisse':22,'vol':22}.get(j,2)):B.pas();g.wait_for_timeout(130)
        g.wait_for_timeout(1300 if j in('canon','defi') else 250);f=f'/tmp/a_{j}.jpg';g.screenshot(path=f,type='jpeg',quality=85);fs.append(f)
        r=B.jusqua("()=>!!KPA.cour.e.querySelector('.tuile')",90,j);print(j,r)
    g.evaluate("void KPA.portes(KPA.cadreJeu(()=>0),['canon','vol'])");g.wait_for_timeout(900);g.screenshot(path='/tmp/a_porte.jpg',type='jpeg');fs.append('/tmp/a_porte.jpg')
    print(er);m=Image.new('RGB',(1800,3*int(600*H/W)))
    for i,f in enumerate(fs):x=Image.open(f);x.thumbnail((600,900));m.paste(x,(i%3*600,i//3*int(600*H/W)))
    m.save('/tmp/a.jpg')
