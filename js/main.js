// DÉMARRAGE
(async()=>{
const S=KPA.Sauv,b=document.getElementById('charge'),j=b.querySelector('i');
KPA.appliquerCalme=()=>{document.documentElement.classList.toggle('calme-anim',!!KPA.etat.reglages.calme);KPA.U.taille()};
await S.init();
const def={profils:[],pin:null,dernier:null,reglages:{son:{musique:.5,voix:1,bruitages:.7},calme:matchMedia('(prefers-reduced-motion:reduce)').matches}};
const e=await S.lire('etat');KPA.etat=e?{...def,...e,reglages:{...def.reglages,...e.reglages,son:{...def.reglages.son,...(e.reglages||{}).son}}}:def;
KPA.profils=[];for(const id of KPA.etat.profils){const p=await S.lire('profil:'+id);if(p){const v=KPA.nouveauProfil((p.look&&KPA.HEROINES[p.look.h])?p.look.h:'soline',p.couleur,p.symbole);KPA.profils.push({...v,...p,look:{...v.look,...p.look},reglages:{...v.reglages,...p.reglages}});
 // récompenses de missions déjà terminées mais ajoutées par une mise à jour : offertes, jamais retirées
 const z=KPA.profils[KPA.profils.length-1];if(!z.court){z.court=1;if(z.reglages.exercices===6)z.reglages.exercices=5}KPA.ITEMS.forEach(i=>{if((i.base||i.mission<=z.missions)&&!z.possede.includes(i.id))z.possede.push(i.id)})}}
KPA.appliquerCalme();Object.assign(KPA.Son.vol,KPA.etat.reglages.son);KPA.musiques=await S.musiques();
const imgs=['accueil','calme','carte','ville'].map(n=>new Promise(r=>{const i=new Image();i.onload=i.onerror=r;i.src=`img/${n}.webp`}));
try{const dp=KPA.profils.find(p=>p.id===KPA.etat.dernier);await KPA.Son.charger(dp?dp.look.h:'soline',p=>j.style.width=10+p*88+'%')}catch(x){document.getElementById('avis').textContent="Les voix n'ont pas pu être chargées. Vérifiez la connexion puis rouvrez le jeu."}
await Promise.all([...imgs,document.fonts&&document.fonts.ready]);j.style.width='100%';
addEventListener('pointerdown',()=>{KPA.reveille=true;KPA.Son.reveiller()},true);
KPA.X.accueil();b.style.opacity=0;setTimeout(()=>b.remove(),500);
// temps de jeu réel (écran visible, joueuse choisie, activité récente)
let act=Date.now();addEventListener('pointerdown',()=>act=Date.now(),true);setInterval(()=>{if(document.hidden||Date.now()-act>9e4)return;for(const p of KPA.duo||(KPA.profil?[KPA.profil]:[])){KPA.Moteur.jour(p).s+=5;p.temps+=5;const t=Date.now(),z=p.sessions||(p.sessions=[]),d=z[z.length-1];if(d&&t-d.f<6e5){d.s+=5;d.f=t}else z.push({d:t-5e3,f:t,s:5});if(z.length>120)z.splice(0,z.length-120)}},5000);
document.addEventListener('visibilitychange',()=>{if(document.hidden)KPA.enregistrer()});
document.addEventListener('contextmenu',e=>e.preventDefault());addEventListener('dragstart',e=>e.preventDefault());
KPA.pret=true;
if('serviceWorker'in navigator&&!window.claude&&(location.protocol==='https:'||location.hostname==='localhost'))navigator.serviceWorker.register('sw.js').catch(()=>{});
})();
