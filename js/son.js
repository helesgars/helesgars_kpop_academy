// SON : voix (clips pré-enregistrés), bruitages, musique ; volumes séparés ; la musique baisse quand la voix parle.
(()=>{
let ctx,bus={},packs={},paquets={};const cache=new Map();let courant=null,jeton=0,mus=null,musId=null;const vol={musique:.5,voix:1,bruitages:.7};
const BASE='audio/';
const A=KPA.Son={vol,pret:false,surVoix:()=>{},
 contexte(){if(!ctx){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ctx=new C();const lim=ctx.createDynamicsCompressor();lim.threshold.value=-8;lim.ratio.value=6;lim.connect(ctx.destination);for(const b of['musique','voix','bruitages']){bus[b]=ctx.createGain();bus[b].connect(lim)}bus.duck=ctx.createGain();bus.duck.connect(bus.musique);A.regler(vol)}return ctx},
 // paquets : « commun » (sons des lettres, bruitages, présentations) + un paquet de phrases par héroïne
 heroine:'soline',
 paquet(n,prog){return paquets[n]||(paquets[n]=(async()=>{const r=await fetch(BASE+(n==='commun'?'commun':'voix-'+n)+'.mp3');if(!r.ok)throw Error('voix '+r.status);const tot=KPA.VOIX.tailles[n];if(!r.body||!r.body.getReader)return packs[n]=await r.arrayBuffer();const rd=r.body.getReader(),ps=[];let k=0;for(;;){const{done,value}=await rd.read();if(done)break;ps.push(value);k+=value.length;prog&&prog(Math.min(1,k/tot))}const u=new Uint8Array(k);let o=0;for(const x of ps){u.set(x,o);o+=x.length}return packs[n]=u.buffer})().catch(e=>{delete paquets[n];throw e}))},
 async charger(h,prog){A.heroine=h;let a=0,b=0;const f=()=>prog&&prog((a+3*b)/4);await Promise.all([A.paquet('commun',x=>{a=x;f()}),A.paquet(h,x=>{b=x;f()})]);A.pret=true;
  // les deux autres voix arrivent ensuite, l'une après l'autre, sans ralentir le démarrage
  setTimeout(async()=>{for(const n of['soline','naia','luna'])try{await A.paquet(n)}catch(e){}},2500)},
 parler(h){if(!KPA.VOIX[h])return;A.heroine=h;A.paquet(h).catch(()=>{})},
 // « trouve_B » = consigne, pause, lettre lente, pause, lettre répétée (rythme adapté à 5 ans, réglable ici)
 deplier(id){const m=typeof id==='string'&&/^(trouve|touche|chasse|pluie|voici|trace|oui|ca|attrape|saute|nourris|vise|cherche)_([A-Z])$/.exec(id);if(!m)return[id];const[,k,l]=m,n='nom_'+l,r=['av_'+k,300,n];if(k==='chasse'||k==='trace')r.push(350,'ap_'+k);if(k==='trouve'||k==='touche'||k==='chasse'||k==='pluie'||k==='attrape'||k==='saute'||k==='nourris'||k==='vise'||k==='cherche')r.push(700,n);return r},
 source(id){if(KPA.VOIX.commun[id])return'commun';if(KPA.VOIX[A.heroine][id]&&packs[A.heroine])return A.heroine;return['soline','naia','luna'].find(h=>packs[h]&&KPA.VOIX[h][id])},
 async reveiller(){const c=A.contexte();if(c&&c.state!=='running')try{await c.resume()}catch(e){}},
 regler(v){Object.assign(vol,v);if(!ctx)return;const t=ctx.currentTime;bus.musique.gain.setTargetAtTime(vol.musique*.55,t,.05);bus.voix.gain.setTargetAtTime(vol.voix*1.25,t,.05);bus.bruitages.gain.setTargetAtTime(vol.bruitages*.6,t,.05)},
 async clip(id){const n=A.source(id);if(!n||!packs[n]||!ctx)return null;const c=n+':'+id;if(cache.has(c)){const b=cache.get(c);cache.delete(c);cache.set(c,b);return b}const i=KPA.VOIX[n][id];try{const b=await ctx.decodeAudioData(packs[n].slice(i[0],i[0]+i[1]));cache.set(c,b);if(cache.size>70)cache.delete(cache.keys().next().value);return b}catch(e){return null}},
 // enchaîne des clips ; un nombre = silence en ms. Une nouvelle phrase remplace la précédente (jamais de superposition).
 async dire(ids){ids=[].concat(ids).filter(x=>x!==undefined&&x!==null).flatMap(A.deplier);const j=++jeton;A.taire(false);if(!ids.length)return true;
  const c=ctx;if(c&&A.pret)bus.duck.gain.setTargetAtTime(.22,c.currentTime,.06);A.surVoix(true);let fini=true;
  for(const id of ids){if(j!==jeton){fini=false;break}
   if(typeof id==='number'){await new Promise(r=>setTimeout(r,id));continue}
   const b=await A.clip(id);if(j!==jeton){fini=false;break}
   if(!b||c.state!=='running'){await new Promise(r=>setTimeout(r,700));continue}
   await new Promise(r=>{const s=c.createBufferSource();s.buffer=b;s.connect(bus.voix);courant={s,r};s.onended=r;s.start();setTimeout(r,b.duration*1000+400)});courant=null;if(j===jeton&&A.surClip)A.surClip(id)}
  if(j===jeton){A.surVoix(false);if(c)bus.duck.gain.setTargetAtTime(1,c.currentTime,.35)}return fini&&j===jeton},
 taire(tout=true){if(tout)jeton++;if(courant){try{courant.s.stop()}catch(e){}courant.r();courant=null}if(tout){A.surVoix(false);if(ctx)bus.duck.gain.setTargetAtTime(1,ctx.currentTime,.2)}},
 async fx(id,g=1,taux=1){if(!ctx||ctx.state!=='running')return;const b=await A.clip('fx_'+id);if(!b)return;const s=ctx.createBufferSource(),k=ctx.createGain();k.gain.value=g;s.playbackRate.value=taux;s.buffer=b;s.connect(k);k.connect(bus.bruitages);s.start()},
 // id d'une musique du jeu, ou {id,nom,blob} importée par le parent
 async musique(m){const id=m&&(m.id||m);if(id===musId)return;musId=id;A.finMusique();if(!m||!A.contexte())return;const moi=id;
  try{if(m.blob){const el=new Audio(URL.createObjectURL(m.blob));el.loop=true;const s=ctx.createMediaElementSource(el),g=ctx.createGain();s.connect(g);g.connect(bus.duck);await el.play();if(musId!==moi){el.pause();return}mus={g,stop(){el.pause();URL.revokeObjectURL(el.src)}};return}
   const r=await fetch(BASE+m+'.mp3');const b=await ctx.decodeAudioData(await r.arrayBuffer());if(musId!==moi)return;const s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=b;s.loop=true;s.loopStart=.05;s.loopEnd=Math.min(b.duration,.05+KPA.DUREES[m]);g.gain.value=0;g.gain.linearRampToValueAtTime(1,ctx.currentTime+.8);s.connect(g);g.connect(bus.duck);s.start();mus={g,stop(){s.stop()}}}catch(e){if(musId===moi)musId=null}},
 finMusique(){if(mus){const m=mus;mus=null;m.g.gain.setTargetAtTime(0,ctx.currentTime,.15);setTimeout(()=>{try{m.stop()}catch(e){}},600)}},
 veille(on){if(ctx)on?ctx.suspend():ctx.resume()}
};
document.addEventListener('visibilitychange',()=>A.veille(document.hidden||!!KPA.U.dort));
})();
