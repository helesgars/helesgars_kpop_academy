"""Mesure la charge au repos (cause de chauffe) : % de temps processeur du fil principal et images redessinées, écran par écran.
usage : chauffe.py URL"""
import sys
from playwright.sync_api import sync_playwright
from robot import charge,RAPIDE
from resolutions_setup import SETUP
u=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8123/'
with sync_playwright() as p:
    import psutil,os
    cpu=lambda:sum(sum(q.cpu_times()[:2]) for q in psutil.process_iter() if 'chrom' in (q.name() or '') or 'headless' in (q.name() or ''))
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    m=lambda: {x['name']:x['value'] for x in s.send('Performance.getMetrics')['metrics']}
    for n,js in[('accueil','KPA.X.accueil()'),('monde','KPA.X.monde()'),('ville','KPA.X.ville()'),('lettre',"KPA.X.libre('lettre')"),('micro',"KPA.X.libre('micro')"),('pluie',"KPA.X.libre('pluie')"),('glisse',"KPA.X.libre('glisse')"),('loge','KPA.X.loge()'),('concert',"(KPA.dureeConcert=30000,KPA.X.concert())")]:
        g=b.new_context(viewport={'width':915,'height':412},device_scale_factor=2).new_page();charge(g,u);g.evaluate(RAPIDE);g.evaluate(SETUP);g.evaluate('KPA.choisirProfil(KPA.profils[0])');s=g.context.new_cdp_session(g);s.send('Performance.enable')
        g.evaluate('void '+js);g.wait_for_timeout(1500)
        if n=='concert':g.click('[aria-label="Commencer le concert"]',force=True);g.wait_for_timeout(2500)
        c0=cpu();a=m();ev=[];s.on('Tracing.dataCollected',lambda e:ev.extend(e['value']));fin=[];s.once('Tracing.tracingComplete',lambda e:fin.append(1))
        s.send('Tracing.start',{'categories':'devtools.timeline','transferMode':'ReportEvents'});g.wait_for_timeout(8000);z=m();c1=cpu();s.send('Tracing.end')
        while not fin:g.wait_for_timeout(50)
        s.remove_all_listeners('Tracing.dataCollected') if hasattr(s,'remove_all_listeners') else 0
        dur=lambda *k:sum(e.get('dur',0) for e in ev if e['name'] in k)/8e4
        print(f"{n:8} PROCESSEUR TOTAL {(c1-c0)/8*100:5.0f} %  fil principal {(z['TaskDuration']-a['TaskDuration'])/8*100:5.1f} %  peinture/raster {dur('RasterTask','Paint'):5.1f} %  styles/s {(z['RecalcStyleCount']-a['RecalcStyleCount'])/8:5.1f}  peintures/s {sum(e['name']=='Paint' for e in ev)/8:5.1f}  animations actives {g.evaluate("document.getAnimations().filter(a=>a.playState==='running').length")}",flush=True);g.context.close()
