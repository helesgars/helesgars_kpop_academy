import sys
from playwright.sync_api import sync_playwright
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print('C',m.text))
    g.goto('http://localhost:8123/');g.wait_for_function('KPA.pret',timeout=30000);g.wait_for_timeout(900);s=lambda n:g.screenshot(path=f'/tmp/e_{n}.jpg',type='jpeg',quality=80)
    s('accueil');g.click('[aria-label=Jouer]',force=True);g.wait_for_timeout(1500);s('nouveau')
    g.evaluate("""()=>{const a=KPA.nouveauProfil('naia','#22C7C2','lune'),b=KPA.nouveauProfil('soline','#FF5FA8','etoile');for(const p of[a,b]){p.accueilli=true;KPA.profils.push(p);KPA.etat.profils.push(p.id)}KPA.Moteur.placer(a,[...'AOIMLUSE']);a.album=[...'AOIMLUSE'];a.cristaux=77;a.missions=4;a.look.ami='filou';a.possede.push('ami:filou','meuble:lampe','meuble:peluche');a.places={lampe:{x:.9,y:.85}};KPA.X.profils()}""");g.wait_for_timeout(700);s('profils')
    g.evaluate("KPA.choisirProfil(KPA.profils[0])")
    for n in('monde','ville','jeux','album','loge','concert'):
        g.evaluate(f"void KPA.X.{n}()");g.wait_for_timeout(900);s(n)
    for j in ['lettre','chasse','paires','memory','pluie','trace','micro','puzzle']:
        g.evaluate(f"void KPA.X.libre('{j}')");g.wait_for_timeout(5200 if j=='pluie' else 3300);s('j_'+j)
    b.close()
