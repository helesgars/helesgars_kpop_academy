"""Joue réellement au jeu (souris = doigt). usage : robot.py L H [rapide] ; tests de bout en bout"""
import sys,random,json,time
from playwright.sync_api import sync_playwright
random.seed(5)
INFO="""()=>{const s=KPA.cour,U=KPA.U;if(!s)return{};const q=s.consigne||[],vis=e=>{const b=e.getBoundingClientRect();return b.width?{x:b.left+b.width/2,y:b.top+b.height/2,w:b.width,h:b.height}:null};
const E=[...s.e.querySelectorAll('.zone .choix, .zone .etoile-tombe, .badge')].filter(b=>!b.classList.contains('efface')&&!b.classList.contains('somme')&&!b.classList.contains('pris')&&(!b.classList.contains('gagne')||(q[0]||'').startsWith('voici'))&&!b._f).map(b=>({l:b.getAttribute('aria-label'),...vis(b)})).filter(b=>b.x!==undefined&&b.y>20&&b.w>40);
let L=null;for(const c of q){const m=/^(trouve|touche|chasse|pluie|son|nom|trace|cherche|attrape)_([A-Z])$/.exec(c);if(m)L=m}
const T=[...s.e.querySelectorAll('.tire')].filter(e=>!e._fini&&e.isConnected).map(e=>({l:e._l,...vis(e)})),B=[...s.e.querySelectorAll('.zone .carton')].filter(e=>e._l&&!e._pris).map(e=>({l:e._l,...vis(e)}));
const C=[...s.e.querySelectorAll('.carte')].filter(e=>!e._f&&!e.classList.contains('vue')).map(e=>({l:e._d.l,...vis(e)}));
const bul=[...s.e.querySelectorAll('[aria-label=bulle]')].map(vis);const cof=s.e.querySelector('[aria-label=Coffre]'),go=s.e.querySelector('[aria-label=Continuer]'),mic=s.e.querySelector('.zone .flotte:not(button)');
const tr=s.e.querySelector('.zone .carton svg g.dessus');let pts=null;if(tr&&tr.firstChild){const sv=tr.ownerSVGElement,k=sv.querySelectorAll('.fait path'),f=k[k.length-1],n=f.getTotalLength(),m=sv.getScreenCTM();pts=Array.from({length:30},(_,i)=>{const p=f.getPointAtLength(n*i/29).matrixTransform(m);return[p.x,p.y]})}
const piece=[...s.e.querySelectorAll('.zone .tire')].find(e=>/puz/.test(e.style.background)),tr2=piece?[...s.e.querySelectorAll('.zone div')].filter(e=>e._k!==undefined&&!e._pris).map(e=>({k:e._k,...vis(e)})):[];
let pc=null;if(piece){const m=piece.style.background.match(/(-?[\\d.]+)px (-?[\\d.]+)px/)||piece.style.backgroundPosition.match(/(-?[\\d.]+)px (-?[\\d.]+)px/);const w=parseFloat(piece.style.width),h=parseFloat(piece.style.height);const c=Math.round(-m[1]/w),r=Math.round(-m[2]/h);const cad=piece.parentElement.firstElementChild,b=cad.getBoundingClientRect();pc={x:b.left+(c+.5)*w*U.k,y:b.top+(r+.5)*h*U.k,...{from:vis(piece)}}}
return{q,L:L&&L[2],E,T,B,C,bul,cof:cof&&cof.style.opacity!=='0'?vis(cof):null,go:go?vis(go):null,mic:mic?vis(mic):null,pts,pc,hist:s.e.innerHTML.length}}"""
class Bot:
    def __init__(b,g,rate=.15): b.g=g;b.rate=rate;b.vus=set();b.err=0
    def tap(b,o,dy=0): b.g.mouse.move(o['x'],o['y']+dy);b.g.mouse.down();b.g.mouse.up()
    def glisse(b,o,c):
        b.g.mouse.move(o['x'],o['y']);b.g.mouse.down()
        for i in range(1,7): b.g.mouse.move(o['x']+(c['x']-o['x'])*i/6,o['y']+(c['y']-o['y'])*i/6)
        b.g.mouse.up()
    def pas(b):
        a=b.g.evaluate("()=>{const s=KPA.cour;if(s&&(s.gel||s.e.querySelector('.modele')))return{t:'attend'};if(!s||!s.essai)return null;const a=s.essai();if(!a)return{t:'attend'};const k=KPA.U.k;for(const n of['x','y','x2','y2'])if(n in a)a[n]*=k;return a}")
        if a:
            if a['t']=='attend':return 'attend'
            if a['t']=='tenir':
                if a['on'] and getattr(b,'bas',False) and getattr(b,'k',None)!=a.get('k'):b.g.mouse.up();b.bas=False
                b.k=a.get('k')
                if a['on']!=getattr(b,'bas',False):
                    b.g.mouse.move(a['x'],a['y']);(b.g.mouse.down if a['on'] else b.g.mouse.up)();b.bas=a['on']
                return 'vol'
            if getattr(b,'bas',False):b.g.mouse.up();b.bas=False
            if a['t']=='glisse':b.glisse(a,{'x':a['x2'],'y':a['y2']})
            else:
                if random.random()<b.rate*.5:b.tap({'x':a['x']*random.uniform(.6,1.4),'y':a['y']});b.err+=1
                else:b.tap(a)
            return 'action'
        if getattr(b,'bas',False):b.g.mouse.up();b.bas=False
        i=b.g.evaluate(INFO);q=' '.join(map(str,i.get('q',[])))
        if i.get('go'):return 'fin'
        if i.get('cof') and 'coffre' in q: b.tap(i['cof']);return 'coffre'
        if i.get('bul'): b.tap(i['bul'][0]);return 'bulle'
        if i.get('pts'):
            p=i['pts'];b.g.mouse.move(*p[0]);b.g.mouse.down()
            for x in p[1:]: b.g.mouse.move(*x)
            b.g.mouse.up();return 'trace'
        if i.get('pc'): b.glisse(i['pc']['from'],i['pc']);return 'piece'
        if i.get('C'):
            c=i['C'];a=c[0];b.tap(a);b.g.wait_for_timeout(60);m=[x for x in c[1:] if x['l']==a['l']];b.tap(m[0] if m and random.random()>.2 else c[-1]);b.g.wait_for_timeout(300);return 'memory'
        if i.get('B') and i.get('T'):
            t=i['T'][0];c=[x for x in i['B'] if x['l']==t['l']];w=[x for x in i['B'] if x['l']!=t['l']];b.glisse(t,random.choice(w) if w and random.random()<b.rate else c[0]);return 'paire'
        if i.get('T') and i.get('mic'): b.glisse(i['T'][0],i['mic']);return 'etoile'
        if i.get('E'):
            E=i['E'];L=i.get('L')
            if 'touche_cristal' in q: b.tap(E[0]);return 'cristal'
            for m,v in(('eval_ma','MA'),('eval_li','LI'),('eval_so','SO')):
                if m in q.split():L=v
            good=[e for e in E if e['l'] and L and e['l'].upper()==L] or([E[0]] if (len(E)==1 and 'pluie' not in q and 'chasse' not in q) or 'eval_mot' in q else []);bad=[e for e in E if e not in good]
            if bad and good and random.random()<b.rate: b.tap(random.choice(bad));b.err+=1;return 'erreur'
            if good: b.tap(good[0]);return 'bon'
        return None
    def jusqua(b,js,mx=100,nom=''):
        t=time.time();n={}
        while time.time()-t<mx:
            if b.g.evaluate(js):return n
            r=b.pas();n[r]=n.get(r,0)+1
            if r=='fin' and 'missions' in js:return n
            b.g.wait_for_timeout(110)
        b.g.screenshot(path='/tmp/bloque.png');raise SystemExit(f'BLOQUÉ {nom} {n} '+json.dumps(b.g.evaluate(INFO))[:600])
RAPIDE="""()=>{const S=KPA.Son;S._d=S.dire;let j=0;S.dire=async ids=>{const k=++j;ids=[].concat(ids);for(const i of ids)if(typeof i==='string'&&S.deplier(i).some(z=>typeof z==='string'&&!S.source(z)))console.error('voix absente '+i);S.surVoix(true);await new Promise(r=>setTimeout(r,60));if(k===j)S.surVoix(false);return k===j};S.taire=()=>{j++};KPA.dureeConcert=1500}"""
def ouvre(p,W,H,erreurs,tactile=False,**k):
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':W,'height':H},**k);g=c.new_page()
    g.on('pageerror',lambda e:erreurs.append(str(e)));g.on('console',lambda m:m.type in('error','warning') and erreurs.append(m.text));return b,c,g
def charge(g,u='http://localhost:8123/'): g.goto(u);g.wait_for_function('window.KPA&&KPA.pret',timeout=40000);g.wait_for_timeout(500)
if __name__=='__main__':
    W,H=int(sys.argv[1]),int(sys.argv[2]);N=int(sys.argv[3]) if len(sys.argv)>3 else 3;er=[]
    with sync_playwright() as p:
        b,c,g=ouvre(p,W,H,er);charge(g);g.evaluate(RAPIDE);g.click('[aria-label=Jouer]',force=True);g.wait_for_timeout(600)
        g.click('[aria-label=Luna]',force=True);g.wait_for_timeout(700);g.click('[aria-label=couleur] >> nth=2',force=True);g.wait_for_timeout(500);g.click('[aria-label=coeur]',force=True)
        B=Bot(g,.12);print('découverte',B.jusqua("()=>KPA.profil&&KPA.profil.accueilli",120,'découverte'),g.evaluate('KPA.profil.evaluation'));g.wait_for_timeout(1500);g.screenshot(path='/tmp/r_monde.png')
        D0=int(sys.argv[4]) if len(sys.argv)>4 else 0
        if D0:g.evaluate("d=>{const p=KPA.profil;p.missions=d;const k=Math.min(26,10+Math.round(d/3));KPA.Moteur.placer(p,KPA.ORDRE.slice(0,k),KPA.ORDRE.slice(0,k-6),KPA.ORDRE.slice(0,k-6));KPA.ITEMS.forEach(i=>i.mission<=d&&!p.possede.includes(i.id)&&p.possede.push(i.id))}",D0)
        for m in range(D0,D0+N):
            g.evaluate("""()=>{for(const k in KPA.profil.notions){KPA.profil.notions[k].pro-=30*36e5}if(%d%%2){KPA.profil.jours}}"""%m)
            pl=g.evaluate("()=>{const f=KPA._r||(KPA._r=KPA.rythme);KPA.rythme=(p,n,o)=>KPA._pm=f(p,n,o);void KPA.X.mission();return KPA._pm.etapes.map(x=>x.j+':'+(x.l||[]).join(''))}")
            t=time.time();r=B.jusqua(f"()=>KPA.profil.missions>{m}&&!KPA.cour.e.querySelector('[aria-label=Coffre]')&&!KPA.cour.e.querySelector('.rail')",150,f'mission {m+1}')
            print('mission',m+1,pl,r,round(time.time()-t),'s');g.wait_for_timeout(2500 if m in(2,5,8,11) else 900);g.screenshot(path=f'/tmp/r_m{m+1}.png')
        print(g.evaluate("()=>({missions:KPA.profil.missions,cristaux:KPA.profil.cristaux,album:KPA.profil.album.length,ami:KPA.profil.look.ami,diff:KPA.Moteur.diff(KPA.profil),objets:KPA.profil.possede.length,intro:KPA.Moteur.introduites(KPA.profil).length})"),'erreurs volontaires',B.err);print('CONSOLE',er);b.close()
