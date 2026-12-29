from playwright.sync_api import sync_playwright
from robot import charge
with sync_playwright() as p:
    b=p.chromium.launch()
    for W,H in((1333,800),(400,820)):
        g=b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',e));charge(g)
        g.evaluate("""()=>{const J=864e5,a=KPA.nouveauProfil('naia','#22C7C2','lune');a.nom='Exemple';a.cree=Date.now()-20*J;KPA.profils.push(a);const s=[...'AOIMLUSERFNP'];s.forEach((l,i)=>{for(const t of['nom','min','son','trace'])if(Math.random()<.8||t==='nom')a.notions[t+':'+l]={...KPA.Moteur.vide(),vu:9,ok:7,aide:1,ko:i%4,niv:i<5?4:i<9?3:1,pro:Date.now()+(i%3?J:-J),jours:3,conf:i===3?{N:3}:{}}});for(let d=0;d<14;d++)if(d%3)a.jours[KPA.Sauv.jour(Date.now()-d*J)]={s:300+d*60,q:24,ok:18,sess:1,jeux:{lettre:2,puzzle:1},lettres:[]};a.missions=5;a.temps=6*3600;a.sessions=[1,1,2,3,4,6].map((d,i)=>({d:Date.now()-d*J-i*7e5,f:Date.now()-d*J-i*7e5+1e6,s:600+i*90}))}""")
        g.click('[aria-label="Espace parent"]');[g.click(f'[data-n="{x}"]') for x in '1234'];g.wait_for_selector('.abc');g.wait_for_timeout(300);g.screenshot(path=f'/tmp/p_{W}.png',full_page=False)
        g.evaluate("document.getElementById('parent').scrollTop=600");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/p2_{W}.png');g.click('text=Réglages');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/p3_{W}.png')
        print(W,g.evaluate("document.getElementById('parent').scrollWidth<=innerWidth"))
