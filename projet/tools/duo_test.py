"""Mode à deux joué par le robot, du premier jeu au grand concert : duo_test.py L H"""
import sys,time
from playwright.sync_api import sync_playwright
from robot import charge,RAPIDE,Bot
from resolutions_setup import SETUP
from PIL import Image
W,H=int(sys.argv[1]),int(sys.argv[2]);er=[];fs=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_context(viewport={'width':W,'height':H},has_touch=True).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));charge(g);g.evaluate(RAPIDE);g.evaluate(SETUP)
    def v(n):f=f'/tmp/d_{n}.jpg';g.screenshot(path=f,type='jpeg',quality=85);fs.append(f)
    g.evaluate("()=>{KPA.etat.profils=KPA.profils.map(p=>p.id);KPA.X.profils()}");g.wait_for_timeout(900);v('profils');g.click('[aria-label="Jouer à deux"]',force=True);g.wait_for_timeout(1200);v('hub0')
    B=Bot(g,.1)
    for j in('pont','cadenas','panier','duopiano','pont'):
        e=g.evaluate('KPA.etat.duo.e');g.evaluate(f"void KPA.Duo.jouer('{j}')");t=time.time();n={};ph=False
        while g.evaluate('KPA.etat.duo.e')==e:
            r=B.pas();n[r]=n.get(r,0)+1;g.wait_for_timeout(110)
            if not ph and time.time()-t>{'pont':9,'cadenas':0,'panier':5,'duopiano':3}[j] and e<4:v(j);ph=True
            if time.time()-t>120:g.screenshot(path='/tmp/bloque.png');raise SystemExit(f'BLOQUÉ {j} {n} {er}')
        print(j,round(time.time()-t),'s',n,flush=True);g.wait_for_timeout(2200)
    v('hub5');g.evaluate("KPA.dureeConcert=6000");g.click('[aria-label="Jouer ensemble"]',force=True);g.wait_for_timeout(3500);v('concert')
    g.wait_for_function('KPA.etat.duo.n===1',timeout=40000);print('grand concert :',g.evaluate("KPA.duo.map(p=>[p.concerts,KPA.a(p,'tenue:duo'),p.cristaux>0])"));g.wait_for_timeout(700);v('cadeau')
    # deux doigts en même temps sur les deux boutons du panier, puis un seul relâché
    g.wait_for_timeout(5000);g.evaluate("void KPA.Duo.jouer('panier')");g.wait_for_selector('[aria-label="Bouton 2"]');g.wait_for_timeout(700)
    P=g.evaluate("['Bouton 1','Bouton 2'].map(n=>{const r=document.querySelector(`[aria-label=\"${n}\"]`).getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2}})");s=g.context.new_cdp_session(g)
    X="(()=>{const e=[...document.querySelectorAll('.scene:not(.sort) div')].find(d=>/translate3d/.test(d.style.transform)&&/rotate/.test(d.style.transform));return parseFloat(e.style.transform.slice(12))})()"
    a=g.evaluate(X);s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{**P[1],'id':2}]});g.wait_for_timeout(500);c=g.evaluate(X)
    s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{**P[1],'id':2},{**P[0],'id':1}]});g.wait_for_timeout(700);d=g.evaluate(X);g.wait_for_timeout(500);f=g.evaluate(X);s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    print('un doigt pousse, deux doigts équilibrent :',c-a>40,abs(f-d)<8)
    g.evaluate("KPA.X.monde()");g.wait_for_timeout(900);v('monde');print('sortie propre',g.evaluate('KPA.duo===null'),er)
    n=(len(fs)+2)//3;h=int(600*H/W);m=Image.new('RGB',(1800,h*n))
    for i,f in enumerate(fs):x=Image.open(f);x.thumbnail((600,h));m.paste(x,(i%3*600,i//3*h))
    m.save('/tmp/d.jpg')
