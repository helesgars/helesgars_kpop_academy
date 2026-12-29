"""Une partie créée avec l'ancienne version (dossier en argument) doit se retrouver intacte dans la nouvelle"""
import subprocess,shutil,sys,time
from playwright.sync_api import sync_playwright
from robot import charge
shutil.rmtree('/tmp/nav2',ignore_errors=True);sv=lambda d:subprocess.Popen(['python3','-m','http.server','8124','-d',d],stdout=-3,stderr=-3)
with sync_playwright() as p:
    s=sv(sys.argv[1]);time.sleep(1);c=p.chromium.launch_persistent_context('/tmp/nav2');g=c.pages[0];charge(g,'http://localhost:8124/')
    g.evaluate("async()=>{const p=KPA.nouveauProfil('luna','#22C7C2','lune');p.accueilli=true;p.cristaux=123;p.missions=4;p.look.tenue='bonbon';KPA.Moteur.placer(p,['A','O']);KPA.profils.push(p);KPA.etat.profils.push(p.id);KPA.choisirProfil(p);await KPA.enregistrer();await KPA.enregistrerEtat()}");g.evaluate("navigator.serviceWorker.ready.then(()=>1)");g.wait_for_timeout(2500);c.close();s.terminate();s.wait()
    s=sv('../game');time.sleep(1);c=p.chromium.launch_persistent_context('/tmp/nav2');g=c.pages[0];charge(g,'http://localhost:8124/');g.wait_for_timeout(5000);charge(g,'http://localhost:8124/')
    print(g.evaluate("[KPA.VERSION,KPA.profils[0].cristaux,KPA.profils[0].missions,KPA.profils[0].look.tenue,KPA.profils[0].notions['nom:A'].ok,KPA.Son.heroine]"));c.close();s.terminate()
