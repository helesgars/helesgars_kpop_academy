import os,hashlib
G='/home/claude/kpa/game/';fs=sorted(os.path.relpath(os.path.join(d,f),G) for d,_,n in os.walk(G) for f in n if f!='sw.js')
h=hashlib.sha1(b''.join(open(G+f,'rb').read() for f in fs)).hexdigest()[:10]
open(G+'sw.js','w').write(f"""// généré par tools/gen_sw.py : jeu complet disponible hors connexion
const C='kpa-{h}',F={['./']+fs!r};
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('kpa-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method==='GET'&&new URL(e.request.url).origin===location.origin)e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request)))}});
""");print(h,len(fs))
