// OUTILS DE SCÈNE : mise à l'échelle, transitions, particules, héroïne guide, glisser-déposer
(()=>{
const jeu=document.getElementById('jeu'),fxc=document.getElementById('fx'),cx=fxc.getContext('2d');
const U=KPA.U={W:1280,H:800,B:800,k:1,
 el(h,p){const t=document.createElement('template');t.innerHTML=h.trim();const e=t.content.firstElementChild;if(p)p.append(e);return e},
 pos(e){const b=e.getBoundingClientRect();return{x:(b.left+b.width/2)/U.k,y:(b.top+b.height/2)/U.k,w:b.width/U.k,h:b.height/U.k}},
 al:(a,b)=>a+Math.random()*(b-a),un:a=>a[Math.random()*a.length|0],
 taille(){const w=innerWidth,h=innerHeight;U.k=Math.min(w/960,h/720);U.W=w/U.k;U.H=h/U.k;U.B=Math.min(U.H,U.W*.7);jeu.style.cssText=`width:${U.W}px;height:${U.H}px;transform:scale(${U.k})`;const q=U.reduit()?.5:Math.min(1,1100/w);fxc.width=w*q;fxc.height=h*q;fxc.style.width=U.W+'px';fxc.style.height=U.H+'px';fxc._q=U.k*q},
 reduit:()=>!!(KPA.etat&&KPA.etat.reglages.calme)};
const ic=(b)=>`<svg viewBox="0 0 60 60" aria-hidden="true">${b}</svg>`,V='#6B3FD0',P='#FF5FA8',E=KPA.formes.etoile;
KPA.IC={maison:ic(`<path d="M8 30L30 9L52 30V52H36V38H24V52H8Z" fill="${V}" stroke="${V}" stroke-width="5" stroke-linejoin="round"/>`),son:ic(`<path d="M8 23H18L32 11V49L18 37H8Z" fill="${V}" stroke="${V}" stroke-width="4" stroke-linejoin="round"/><path d="M40 21Q46 30 40 39M47 14Q58 30 47 46" stroke="${P}" stroke-width="5" fill="none" stroke-linecap="round"/>`),aide:ic(`<path d="M30 6C16 6 12 18 15 27C17 33 22 35 23 42H37C38 35 43 33 45 27C48 18 44 6 30 6Z" fill="#FFC93C"/><rect x="23" y="45" width="14" height="9" rx="4" fill="${V}"/><path d="M24 24L30 30L36 24" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>`),retour:ic(`<path d="M36 12L18 30L36 48" stroke="${V}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`),jouer:ic(`<path d="M20 11L48 30L20 49Z" fill="#fff" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>`),etoile:ic(E(30,32,24,'#fff')),ok:ic(`<path d="M14 32L26 44L48 18" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`),cadenas:ic(`<rect x="12" y="27" width="36" height="26" rx="8" fill="${V}"/><path d="M20 27V19C20 6 40 6 40 19V27" stroke="${V}" stroke-width="6" fill="none"/><circle cx="30" cy="39" r="4.500" fill="#fff"/>`),parent:ic(`<circle cx="22" cy="18" r="10" fill="${V}"/><path d="M4 52C4 30 40 30 40 52Z" fill="${V}"/><circle cx="44" cy="29" r="7" fill="${P}"/><path d="M32 52C32 37 56 37 56 52Z" fill="${P}"/>`),
 main:`<svg class="main" viewBox="0 0 60 60"><path d="M22 6C17 6 16 10 17 14L23 32L16 29C10 27 7 33 11 36L26 52C32 58 46 56 48 46L51 32C52 26 45 25 44 28C43 23 37 23 36 26C35 21 29 21 28 24L25 11C24 8 23 6 22 6Z" fill="#fff" stroke="#2B1B5A" stroke-width="3" stroke-linejoin="round"/></svg>`,
 coeur:ic(KPA.formes.coeur(30,30,18,P)),nuage:ic(`<circle cx="20" cy="34" r="12" fill="#fff"/><circle cx="33" cy="26" r="15" fill="#fff"/><circle cx="45" cy="35" r="10" fill="#fff"/><rect x="9" y="33" width="46" height="13" rx="6.500" fill="#fff"/>`),plus:ic(`<path d="M30 12V48M12 30H48" stroke="${P}" stroke-width="10" stroke-linecap="round"/>`),micro:ic(`<circle cx="24" cy="20" r="14" fill="${P}"/><path d="M32 30L48 50" stroke="${V}" stroke-width="9" stroke-linecap="round"/><path d="M14 14Q24 22 34 14M13 24Q24 32 35 24M24 6V34" stroke="#FFC6E2" stroke-width="2.600" fill="none"/>`)};
KPA.gem=`<svg viewBox="0 0 40 46"><path d="M20 1L38 13V33L20 45L2 33V13Z" fill="#22C7C2"/><path d="M20 1L38 13L20 21L2 13Z" fill="#9FF3EC"/><path d="M20 21V45L2 33V13Z" fill="#5CE0D8"/></svg>`;
KPA.symb=(s,c='#fff',t=60)=>`<svg viewBox="0 0 60 60" width="${t}" height="${t}">${KPA.formes[s](30,31,s==='fleur'?21:22,c)}</svg>`;
// ---- particules
let ps=[],tour=0;const PAL=['#FFE36B','#FF7EC4','#7FF0E8','#C9B0FF','#fff'];
let der=0;function boucle(h){tour=0;if(h-der<30){tour=requestAnimationFrame(boucle);return}der=h;const q=fxc._q;cx.setTransform(q,0,0,q,0,0);cx.clearRect(0,0,U.W,U.H);const t=performance.now();ps=ps.filter(p=>t<p.f);for(const p of ps){const d=Math.min(.05,(t-p.t)/1000);p.t=t;p.vy+=p.g*d;p.x+=p.vx*d;p.y+=p.vy*d;p.a+=p.va*d;const r=(p.f-t)/p.v;cx.globalAlpha=Math.min(1,r*2.2);cx.fillStyle=p.c;cx.save();cx.translate(p.x,p.y);cx.rotate(p.a);const s=p.s*(p.k===2?1:.4+.6*r);if(p.k===2)cx.fillRect(-s/2,-s/4,s,s/2);else if(p.k===1){cx.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5,z=i%2?s*.42:s;cx.lineTo(Math.sin(a)*z,-Math.cos(a)*z)}cx.fill()}else{cx.beginPath();cx.arc(0,0,s*.45,0,7);cx.fill()}cx.restore()}cx.globalAlpha=1;if(ps.length)tour=requestAnimationFrame(boucle)}
const aj=o=>{const t=performance.now();if(ps.length>260)return;ps.push({t,f:t+o.v,a:0,va:U.al(-5,5),g:0,k:0,...o});if(!tour)tour=requestAnimationFrame(boucle)};
U.eclat=(x,y,n=22,c=PAL,f=1)=>{if(U.reduit())n=Math.min(n,6);for(let i=0;i<n;i++){const a=U.al(0,6.28),v=U.al(80,360)*f;aj({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-60,g:320,v:U.al(500,1100),s:U.al(8,20),c:U.un(c),k:Math.random()<.6?1:0})}};
U.confettis=(n=90)=>{if(U.reduit())n=16;for(let i=0;i<n;i++)aj({x:U.al(0,U.W),y:U.al(-260,-10),vx:U.al(-40,40),vy:U.al(120,260),g:60,v:U.al(2200,3800),s:U.al(12,22),c:U.un(['#FF5FA8','#FFD257','#22C7C2','#8E6BFF','#fff']),k:2})};
U.trainee=(x,y)=>aj({x:x+U.al(-10,10),y:y+U.al(-10,10),vx:U.al(-30,30),vy:U.al(-30,30),v:600,s:U.al(7,15),c:U.un(PAL),k:1});
U.viderFx=()=>{ps=[]};
// ---- scène : toute promesse issue d'une scène quittée reste en suspens, le déroulé s'arrête donc proprement
let cour=null;
KPA.scene=(fond,o={})=>{const old=cour,e=U.el(`<div class="scene ${o.cl||''}"><div class="fond" style="${fond&&(fond.startsWith('#')||fond.includes('gradient'))?'background:'+fond:`background-image:url(img/${fond}.webp)`}"></div></div>`,jeu);
 const tm=new Set(),s={e,vivante:true,fin:[],garde:p=>new Promise((r,j)=>p.then(v=>s.vivante&&r(v),x=>s.vivante&&j(x))),
  attendre:ms=>new Promise(r=>{const t=setTimeout(()=>{tm.delete(t);r()},ms);tm.add(t)}),
  dire(ids){s.derniere=[].concat(ids);return s.garde(KPA.Son.dire(ids))},
  annonce(ids){s.consigne=[].concat(ids);return s.dire(ids)},
  un:(el,ev='pointerdown')=>new Promise(r=>el.addEventListener(ev,x=>{x.preventDefault();r(x)},{once:true})),
  tous(ms,f){const t=setInterval(()=>U.dort||document.hidden||f(),ms);s.fin.push(()=>clearInterval(t))},
  quitter(){s.vivante=false;tm.forEach(clearTimeout);s.fin.forEach(f=>f());e.classList.add('sort');setTimeout(()=>e.remove(),300)}};
 if(old){old.quitter();KPA.Son.taire()}U.viderFx();cour=s;KPA.cour=s;return s};
// bouton rond ; réagit au toucher (pointerup dans le bouton)
U.toucher=(b,f)=>{let bas=0;b.addEventListener('pointerdown',()=>{bas=1});b.addEventListener('pointercancel',()=>{bas=0});b.addEventListener('click',x=>{x.stopPropagation();const t=Date.now();if(b._t&&t-b._t<350)return;b._t=t;KPA.Son.fx('touche');f(x)});return b};
U.rond=(s,i,css,f,nom)=>U.toucher(U.el(`<button class="rond" aria-label="${nom||i}" style="${css}">${KPA.IC[i]}</button>`,s.e),f);
// héroïne guide : parle quand la voix parle
KPA.guide=(s,css,look,ami)=>{const p=KPA.profil,e=U.el(`<div class="perso guide" style="${css}">${KPA.heroine(look||p.look)}</div>`,s.e);if(ami&&p&&p.look.ami)U.el(`<div class="perso-ami" style="position:absolute;right:-24%;bottom:-3%;width:52%">${KPA.ami(p.look.ami)}</div>`,e);
 const g={e,joie(){e.classList.remove('joie');void e.offsetWidth;e.classList.add('joie');const a=e.querySelector('.ami');if(a){a.classList.remove('saut');void a.getBoundingClientRect();a.classList.add('saut')}setTimeout(()=>e.classList.remove('joie'),1300)},pense(on=true){e.classList.toggle('pense',on)},salut(){e.classList.add('salut');setTimeout(()=>e.classList.remove('salut'),2500)}};
 U.toucher(e,()=>{g.joie();const b=U.pos(e);U.eclat(b.x,b.y-60,8)});return g};
KPA.Son.surVoix=on=>document.querySelectorAll('.scene:not(.sort) .guide .heroine').forEach(h=>h.classList.toggle('parle',on));
// glisser-déposer tolérant ; un simple toucher sélectionne aussi (depose(cible) renvoie true si accepté)
U.glisser=(s,e,cibles,depose,pris)=>{let o=null;e.classList.add('tire');e.addEventListener('pointerdown',x=>{if(e._fini||o)return;x.preventDefault();try{e.setPointerCapture(x.pointerId)}catch(z){}o={x:x.clientX,y:x.clientY,id:x.pointerId};e.classList.add('pris');pris&&pris();KPA.Son.fx('touche')});
 e.addEventListener('pointermove',x=>{if(!o||x.pointerId!==o.id)return;const dx=(x.clientX-o.x)/U.k,dy=(x.clientY-o.y)/U.k;e.style.translate=`${dx}px ${dy}px`;if(Math.random()<.4)U.trainee(x.clientX/U.k,x.clientY/U.k)});
 const lache=x=>{if(!o||x.pointerId!==o.id)return;o=null;e.classList.remove('pris');const a=U.pos(e);let b=null,m=1e9;for(const c of cibles()){const q=U.pos(c),d=Math.hypot(q.x-a.x,q.y-a.y);if(d<m&&d<Math.max(q.w,q.h)*.5+80){m=d;b=c}}
  if(!b||!depose(b)){e.style.transition='translate .3s';e.style.translate='0 0';setTimeout(()=>e.style.transition='',320)}};
 e.addEventListener('pointerup',lache);e.addEventListener('pointercancel',lache)};
U.caler=(e,c)=>{const a=U.pos(e),b=U.pos(c),t=(e.style.translate||'0px 0px').split(' ').map(parseFloat);e.style.transition='translate .2s';e.style.translate=`${(t[0]||0)+b.x-a.x}px ${(t[1]||0)+b.y-a.y}px`;e._fini=true};
// ---- gestes ponctuels : un seul personnage bouge à la fois, puis l'écran redevient immobile
const visibles=()=>[...document.querySelectorAll('.scene:not(.sort) .heroine:not(.fige),.scene:not(.sort) .ami')].filter(e=>!e.closest('.dc')&&!e.closest('.gris'));
setInterval(()=>{if(document.hidden||U.dort||U.reduit())return;const v=visibles();if(!v.length)return;const a=U.un(v),b=U.un(v);b.classList.add('clin');setTimeout(()=>b.classList.remove('clin'),150);if(!a.classList.contains('vie')){a.classList.add('vie');setTimeout(()=>a.classList.remove('vie'),1850)}},4200);
// ---- sommeil : sans toucher pendant 75 s (hors concert et histoire), tout s'arrête, son compris ; un toucher réveille
let dt=Date.now();const REPOS=75e3;addEventListener('pointerdown',()=>{dt=Date.now();if(U.dort){U.dort=false;document.documentElement.classList.remove('dort');KPA.Son.veille(false)}},true);
setInterval(()=>{if(cour&&cour.occupe)dt=Date.now();if(!U.dort&&Date.now()-dt>(U.REPOS||REPOS)&&!document.getElementById('parent')){U.dort=true;document.documentElement.classList.add('dort');KPA.Son.taire();KPA.Son.veille(true)}},2000);
addEventListener('resize',()=>{U.taille()});U.taille();
})();
