"""Tests de non-régression : python3 tests.py  (serveur sur :8123, dossier game/)"""
import json,shutil,os,subprocess,time,wave
from playwright.sync_api import sync_playwright
from robot import RAPIDE,charge
R=[]
def T(n,ok,d=''): R.append(bool(ok));print('OK ' if ok else 'ÉCHEC',n,d)
D='/tmp/navig';shutil.rmtree(D,ignore_errors=True);er=[]
A=['--autoplay-policy=no-user-gesture-required']
def ctx(p,w=1333,h=800,**k):
    c=p.chromium.launch_persistent_context(D,viewport={'width':w,'height':h},args=A,accept_downloads=True,**k);g=c.pages[0];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));return c,g
MK="""async()=>{for(const[h,c,s,n]of[['naia','#22C7C2','lune','Zoé test'],['soline','#FF5FA8','etoile','']]){const p=KPA.nouveauProfil(h,c,s);p.nom=n;p.accueilli=true;KPA.profils.push(p);KPA.etat.profils.push(p.id);await KPA.Sauv.ecrire('profil:'+p.id,p)}await KPA.enregistrerEtat()}"""
with sync_playwright() as p:
    c,g=ctx(p);charge(g);g.mouse.click(700,50)
    # voix réelles
    t=g.evaluate("async()=>{await KPA.Son.reveiller();const t=performance.now();const r=await KPA.Son.dire(['voici_A','comme_A','son_M']);return[r,Math.round(performance.now()-t)]}");T('voix réelles jouées',t[0] and t[1]>2500,t)
    T('tous les clips se décodent',g.evaluate("async()=>{let k=0,n=0;for(const h of['soline','naia','luna'])await KPA.Son.paquet(h);for(const h of['commun','soline','naia','luna']){if(h!=='commun')KPA.Son.parler(h);for(const i in KPA.VOIX[h]){n++;if(await KPA.Son.clip(i))k++}}KPA.Son.parler('soline');return k===n&&k}"))
    T('consigne lente et lettre répétée',(lambda d:d>3000 and d)(g.evaluate("async()=>{const t=performance.now();await KPA.Son.dire('trouve_B');return Math.round(performance.now()-t)}")))
    T('une phrase remplace la précédente',g.evaluate("async()=>{const a=KPA.Son.dire(['histoire1']);await new Promise(r=>setTimeout(r,300));const b=await KPA.Son.dire(['bravo1']);return(await a)===false&&b===true}"))
    T('musique jouée et volume réglable',g.evaluate("async()=>{await KPA.Son.musique('concert1');KPA.Son.regler({musique:0});KPA.Son.regler({musique:.5});return true}"))
    g.evaluate(MK);g.evaluate("async()=>{KPA.choisirProfil(KPA.profils[0]);const p=KPA.profil;KPA.Moteur.noter(p,'nom:A',{ok:true,autonome:true});p.cristaux=100;await KPA.enregistrer()}")
    T('chaque héroïne a sa voix, partout',g.evaluate("()=>{const c=JSON.stringify(Object.keys(KPA.VOIX.soline).sort());const ok=['naia','luna'].every(h=>JSON.stringify(Object.keys(KPA.VOIX[h]).sort())===c);KPA.Son.parler('luna');const s=KPA.Son.source('bravo1');KPA.choisirProfil(KPA.profils[0]);return ok&&s==='luna'&&KPA.Son.source('bravo1')==='naia'&&KPA.Son.source('son_M')==='naia'}"))
    # moteur : pas de maîtrise en un jour
    T('jamais maîtrisé en un seul jour',g.evaluate("()=>{const p=KPA.nouveauProfil('luna','#fff','lune'),n=KPA.Moteur.n(p,'nom:B');for(let i=0;i<30;i++){n.pro=0;KPA.Moteur.noter(p,'nom:B',{ok:true,autonome:true})}return KPA.Moteur.statut(p,'nom:B')==='orange'}"))
    T('maîtrisé après plusieurs jours, puis à réviser',g.evaluate("()=>{const p=KPA.nouveauProfil('luna','#fff','lune'),n=KPA.Moteur.n(p,'nom:B');for(let i=0;i<5;i++){n.pro=0;n.jd='j'+i;KPA.Moteur.noter(p,'nom:B',{ok:true,autonome:true})}const a=KPA.Moteur.statut(p,'nom:B');n.pro=0;return a==='vert'&&KPA.Moteur.statut(p,'nom:B')==='violet'}"))
    T('réussite avec aide ne fait pas progresser',g.evaluate("()=>{const p=KPA.nouveauProfil('luna','#fff','lune');KPA.Moteur.noter(p,'nom:B',{ok:true,autonome:false,erreurs:2,confondu:'D'});const n=p.notions['nom:B'];return n.niv===1&&n.aide===1&&n.conf.D===1}"))
    T('pièges sonores exclus (K,Q pour C)',g.evaluate("()=>{const p=KPA.nouveauProfil('luna','#fff','lune');for(let i=0;i<200;i++)if(KPA.Moteur.pieges(p,'C',4,3,'son').some(x=>'KQ'.includes(x)))return false;return true}"))
    # loge : achat
    g.evaluate("void KPA.X.loge()");g.wait_for_timeout(700);g.click('[aria-label="tenue:neon"]');g.wait_for_timeout(300);g.click('[aria-label=Acheter]',force=True);g.wait_for_timeout(500);g.screenshot(path='/tmp/t_loge.png')
    T('achat avec les cristaux',g.evaluate("KPA.profil.cristaux===10&&KPA.profil.look.tenue==='neon'&&KPA.a(KPA.profil,'tenue:neon')"))
    g.click('[aria-label=Luna]');g.wait_for_timeout(400);T("changer d'héroïne garde les objets",g.evaluate("KPA.profil.look.h==='luna'&&KPA.a(KPA.profil,'tenue:neon')"))
    g.wait_for_timeout(300);c.close()
    # fermeture / réouverture
    c,g=ctx(p);charge(g);T('fermeture puis réouverture',g.evaluate("KPA.profils.length===2&&KPA.profils[0].look.tenue!==undefined&&KPA.profils[0].cristaux===10&&KPA.profils[0].notions['nom:A'].ok===1"))
    T('sauvegardes séparées',g.evaluate("KPA.profils[1].cristaux===0&&!KPA.profils[1].notions['nom:A']&&KPA.Sauv.support==='IndexedDB'"))
    # hors connexion
    g.wait_for_function("navigator.serviceWorker.controller||navigator.serviceWorker.ready.then(()=>true)");g.wait_for_timeout(1500);c.set_offline(True);g.reload();g.wait_for_function('window.KPA&&KPA.pret',timeout=20000);g.mouse.click(700,50)
    T('hors connexion : jeu, voix, musique, images',g.evaluate("async()=>{await KPA.Son.reveiller();const i=await fetch('img/puz3.webp'),m=await fetch('audio/concert2.mp3');return i.ok&&m.ok&&await KPA.Son.dire('bravo1')}"));c.set_offline(False)
    # intégrité
    g.evaluate("""()=>new Promise(r=>{const id='profil:'+KPA.profils[0].id;const q=indexedDB.open('kpa',1);q.onsuccess=()=>{const t=q.result.transaction('saves','readwrite'),s=t.objectStore('saves'),a=s.get(id);a.onsuccess=()=>{const v=a.result;s.put({...v},id+'@2026-12-20');s.put({...v,json:v.json.slice(0,50)},id)};t.oncomplete=()=>{localStorage.removeItem('kpa:'+id);r()}}})""");g.reload();g.wait_for_function('window.KPA&&KPA.pret')
    T('sauvegarde abîmée : copie restaurée',g.evaluate("KPA.profils.length===2&&KPA.profils[0].cristaux===10&&!!KPA.Sauv.alerte"),g.evaluate('KPA.Sauv.alerte'))
    # espace parent
    g.click('[aria-label="Espace parent"]');[g.click(f'[data-n="{x}"]') for x in '1234'];g.wait_for_selector('.abc');g.click('text=Retour au jeu');g.wait_for_timeout(500)
    g.click('[aria-label="Espace parent"]');[g.click(f'[data-n="{x}"]') for x in '9999'];g.wait_for_timeout(300);T('mauvais code refusé',g.locator('.abc').count()==0);g.wait_for_timeout(900);[g.click(f'[data-n="{x}"]') for x in '1234'];g.wait_for_selector('.abc');T('bon code accepté',True)
    g.click('text=Sauvegardes');
    with g.expect_download() as dl:g.click('#parent .ex')
    dl.value.save_as('/tmp/exp.json');ex=json.load(open('/tmp/exp.json'));T('export téléchargé',ex['jeu']=='kpop-academy')
    g.wait_for_timeout(300);g.evaluate("async()=>{KPA.profils[0].cristaux=0;await KPA.Sauv.ecrire('profil:'+KPA.profils[0].id,KPA.profils[0])}");g.set_input_files('#fi','/tmp/exp.json');g.wait_for_timeout(700);T('import restaure la progression',g.evaluate("KPA.profils[0].cristaux===10&&KPA.profils.length===2"))
    bad=json.load(open('/tmp/exp.json'));bad['json']=bad['json'][:-9];json.dump(bad,open('/tmp/bad.json','w'));g.set_input_files('#fi','/tmp/bad.json');g.wait_for_timeout(500);T('import abîmé refusé sans rien changer',g.evaluate("KPA.profils[0].cristaux===10") and 'abîmée' in g.inner_text('.msg'))
    # musique perso
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','sine=440:d=3','/tmp/perso.mp3']);g.click('text=Sons et musiques');g.set_input_files('#fm','/tmp/perso.mp3');g.wait_for_timeout(600);T('musique importée',g.evaluate("KPA.musiques.length===1&&KPA.musiques[0].usages[0]==='concert'"));T('musique importée lisible',g.evaluate("async()=>{await KPA.Son.reveiller();await KPA.Son.musique(KPA.musiques[0]);return true}"))
    # réinitialisation
    g.click('text=Réglages');g.click('.danger');T('réinitialiser demande confirmation',g.evaluate("KPA.profils[0].cristaux===10"));g.click('.danger');g.wait_for_timeout(500);T('réinitialisation du seul profil choisi',g.evaluate("KPA.profils[0].cristaux===0&&KPA.profils[0].nom==='Zoé test'&&KPA.profils.length===2"))
    g.click('text=Sauvegardes');g.wait_for_timeout(500);g.locator('text=Restaurer').first.click();g.locator('text=Confirmer').click();g.wait_for_timeout(600);T('copie de secours restaurée',g.evaluate("KPA.profils[0].cristaux===10"))
    # concert
    g.click('text=Retour au jeu');g.wait_for_timeout(400);g.evaluate(RAPIDE);g.evaluate("()=>{const p=KPA.profils[0];p.missions=7;p.possede.push('ami:plume');p.look.ami='plume';KPA.dureeConcert=5000;KPA.choisirProfil(p);void KPA.X.concert()}");g.wait_for_timeout(900);g.click("[aria-label=\"Inviter l'autre joueuse\"]");g.screenshot(path='/tmp/t_cprep.png');g.click('[aria-label="Commencer le concert"]',force=True);g.wait_for_timeout(1500);g.mouse.click(300,250);g.mouse.click(900,220);g.wait_for_timeout(120);g.screenshot(path='/tmp/t_concert.png');g.wait_for_function('KPA.profil.concerts===1',timeout=20000);T('concert à deux joué en entier',True)
    g.evaluate("()=>{KPA.U.REPOS=1500;void KPA.X.monde()}");g.wait_for_timeout(5000);T('mise en veille sans toucher',g.evaluate("KPA.U.dort&&document.documentElement.classList.contains('dort')"));g.mouse.click(5,400);g.wait_for_timeout(300);T('un toucher réveille',g.evaluate("!KPA.U.dort"));g.evaluate("KPA.U.REPOS=0")
    # œuf : seules les réussites du premier coup le réchauffent ; éclosion et goûter
    T('œuf : premier coup seulement',g.evaluate("()=>{const p=KPA.profil;p.oeuf={n:0};p.bebes=[];const c={p,s:KPA.cour,res:[],gagnes:0,maj(){}};KPA.fini(c,'nom:A',{ok:true,autonome:false,erreurs:1});const a=p.oeuf.n;KPA.fini(c,'nom:A',{ok:true,autonome:true});return a===0&&p.oeuf.n===1}"))
    g.evaluate("KPA.profil.oeuf.n=5;void KPA.X.nid()");g.wait_for_timeout(900)
    for _ in range(4):g.mouse.click(666,400);g.wait_for_timeout(300)
    g.wait_for_selector('.fruit',timeout=9000);g.wait_for_timeout(400);T('bébé éclos',g.evaluate("KPA.profil.bebes.length===1&&KPA.profil.oeuf.n===0"))
    P=g.evaluate("()=>{const r=e=>{const b=e.getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2,b.bottom]};return[r(document.querySelector('.fruit')),r(document.querySelector('[aria-label=\"bébé 1\"]'))]}");g.mouse.move(*P[0][:2]);g.mouse.down();g.mouse.move((P[0][0]+P[1][0])/2,500);g.mouse.move(*P[1][:2]);g.mouse.up();g.wait_for_timeout(200);T('fruit visible et bébé nourri',P[0][2]<800 and g.evaluate("KPA.profil.bebes[0].m===1"))
    # temps de jeu
    g.evaluate("()=>{const p=KPA.profil;p.sessions=[{d:Date.now()-9e6,f:Date.now()-8e6,s:900}]}");g.mouse.click(600,200);g.wait_for_timeout(6500);T('session de jeu enregistrée',g.evaluate("KPA.profil.sessions.length===2&&KPA.profil.sessions[1].s>=5"),g.evaluate("JSON.stringify(KPA.profil.sessions[1])"))
    # mode à deux : les deux profils sont enregistrés et comptent leur temps, l'invitée jamais
    T('à deux : deux sauvegardes',g.evaluate("async()=>{const[a,b]=KPA.profils;KPA.choisirProfil(a);KPA.duo=[a,b];b.cristaux=777;await KPA.enregistrer();return(await KPA.Sauv.lire('profil:'+b.id)).cristaux===777&&(await KPA.Sauv.lire('profil:'+a.id)).cristaux===a.cristaux}"))
    T('à deux : temps compté pour chacune',g.evaluate("async()=>{const q=KPA.duo.map(p=>p.temps);window.dispatchEvent(new PointerEvent('pointerdown'));await new Promise(r=>setTimeout(r,6000));return KPA.duo.every((p,i)=>p.temps>q[i])}"))
    T('à deux : invitée non enregistrée',g.evaluate("async()=>{const i=KPA.nouveauProfil('luna','#fff','lune');i.invite=true;KPA.duo=[KPA.profils[0],i];await KPA.enregistrer();const r=await KPA.Sauv.lire('profil:'+i.id);void KPA.X.monde();return r===null&&KPA.duo===null}"))
    # limite de temps
    g.evaluate("()=>{KPA.profil.reglages.maxJour=10;KPA.Moteur.jour(KPA.profil).s=700;void KPA.X.mission()}");g.wait_for_timeout(500);T('durée maximale respectée',g.locator('.rail').count()==0)
    g.evaluate("()=>{KPA.profil.reglages.maxJour=0}")
    # fluidité avec processeur ralenti 4x
    s=c.new_cdp_session(g);s.send('Emulation.setCPUThrottlingRate',{'rate':4});g.set_viewport_size({'width':1333,'height':800})
    for n,js in(('carte',"void KPA.X.monde()"),('pluie',"void KPA.X.libre('pluie')"),('loge','void KPA.X.loge()')):
        g.evaluate(js);g.wait_for_timeout(1800);print('   images/s (proc. ralenti 4x, sans GPU)',n,g.evaluate("()=>new Promise(r=>{let k=0,t=performance.now();const f=()=>{k++;const d=performance.now()-t;d>2000?r(Math.round(k*1000/d)):requestAnimationFrame(f)};f()})"))
    c.close()
print('erreurs console :',er);print(sum(R),'/',len(R))
