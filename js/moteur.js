// MOTEUR PÉDAGOGIQUE : maîtrise par notion, répétition espacée, confusions, planification d'une mission.
// Notions : nom:A (nom -> capitale) · min:A (capitale <-> minuscule) · son:A (son -> lettre) · trace:A
(()=>{
const MIN=6e4,J=864e5,PAUSE=[0,0,8*MIN,20*36e5,3*J,7*J,21*J,45*J]; // délai avant révision selon le niveau 0..7
const mel=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const M=KPA.Moteur={mel,PAUSE,
 vide:()=>({vu:0,ok:0,aide:0,ko:0,suite:0,indices:0,niv:0,der:0,pro:0,conf:{},jours:0,jd:''}),
 n(p,k){return p.notions[k]||(p.notions[k]=M.vide())},
 lire:(p,k)=>p.notions[k],
 presenter(p,k){const n=M.n(p,k);n.vu++;n.der=Date.now();if(!n.niv)n.niv=1},
 // res : {ok, autonome, confondu, indices}
 noter(p,k,res){const n=M.n(p,k),t=Date.now(),j=KPA.Sauv.jour();n.vu++;n.der=t;n.indices+=res.indices||0;
  if(res.confondu)n.conf[res.confondu]=(n.conf[res.confondu]||0)+1;
  if(res.autonome){n.ok++;n.suite++;if(n.jd!==j){n.jours++;n.jd=j}
   // le niveau ne monte que si la révision était due : une seule bonne réponse ne suffit jamais
   if(t>=n.pro||n.niv<2){n.niv=Math.min(7,Math.max(1,n.niv)+1);if(n.niv>=4&&n.jours<2)n.niv=3;if(n.niv>=3&&n.suite<2)n.niv=2;n.pro=t+PAUSE[n.niv]*(.9+Math.random()*.2)}}
  else{n.suite=0;if(res.ok)n.aide++;n.ko+=res.erreurs||0;n.niv=Math.max(1,n.niv-(n.niv>3?2:n.niv>1?1:0));n.pro=t}
  p.recent=(p.recent||[]).concat(res.autonome?1:0).slice(-14);const jr=M.jour(p);jr.q++;if(res.autonome)jr.ok++},
 jour(p){const j=KPA.Sauv.jour();return p.jours[j]||(p.jours[j]={s:0,q:0,ok:0,sess:0,jeux:{},lettres:[]})},
 connu:(p,k)=>{const n=p.notions[k];return !!n&&n.niv>=2},
 introduites:p=>KPA.ORDRE.filter(l=>p.notions['nom:'+l]&&p.notions['nom:'+l].vu),
 taux(p){const r=p.recent||[];return r.length<5?.75:r.reduce((a,b)=>a+b,0)/r.length},
 // difficulté 0 (très facile) à 3
 diff(p){const t=M.taux(p),b=M.introduites(p).filter(l=>M.connu(p,'nom:'+l)).length;let d=b<4?0:b<9?1:b<18?2:3;if(t<.55)d--;if(t<.35)d--;if(t>.92&&b>=3)d++;return Math.max(0,Math.min(3,d+(p.reglages.difficulte||0)))},
 statut(p,k){const n=p.notions[k];if(!n||!n.vu)return'gris';if(n.niv>=4)return Date.now()>n.pro?'violet':'vert';if(n.niv<=1&&n.ko<2)return'bleu';return'orange'},
 poids(p,k){const n=p.notions[k];if(!n)return 0;const t=Date.now();return(t>=n.pro?4:.6)+(n.niv<=2?3:0)+Math.min(3,n.ko*.4)+(p.reglages.focus.includes(k[k.length-1])?6:0)},
 // choisit n lettres à travailler pour un type de notion
 choisir(p,type,n,prior=[]){let c=M.introduites(p);if(type==='son')c=c.filter(l=>KPA.SONS.includes(l)&&(M.connu(p,'nom:'+l)||p.notions['son:'+l]));if(type==='min')c=c.filter(l=>M.connu(p,'nom:'+l)||p.notions['min:'+l]);
  const out=prior.filter(l=>type!=='son'||KPA.SONS.includes(l)).slice(0,n);c=c.filter(l=>!out.includes(l)).map(l=>({l,w:(p.notions[type+':'+l]?M.poids(p,type+':'+l):4)*(.5+Math.random())})).sort((a,b)=>b.w-a.w);
  while(out.length<n&&c.length)out.push(c.shift().l);const base=out.length?out:['A','O','I'];let i=0;while(out.length<n&&base.length)out.push(base[i++%base.length]);return out},
 // pièges : éloignés visuellement au début, proches ou déjà confondus ensuite
 pieges(p,l,n,d,type='nom'){const pr=KPA.PROCHES.maj[l]||'',mn=KPA.PROCHES.min[l.toLowerCase()]||'',memes=type==='son'?(KPA.MEME_SON[l]||''):'';
  const pool=KPA.ORDRE.filter(x=>x!==l&&!memes.includes(x)&&(type!=='son'||KPA.SONS.includes(x))),intro=M.introduites(p);
  const proche=x=>type==='min'?mn.includes(x.toLowerCase()):pr.includes(x),conf=(p.notions[type+':'+l]||{}).conf||{};
  const sc=x=>(proche(x)?(d<2?-6:2.5):0)+(conf[x]?(d<1?-3:3):0)+(intro.includes(x)?1.2:0)+Math.random()*3;
  return pool.map(x=>({x,s:sc(x)})).sort((a,b)=>b.s-a.s).slice(0,n).map(o=>o.x)},
 nbChoix:d=>[3,3,4,5][d],
 nouvelles(p){const it=M.introduites(p),fr=it.filter(l=>p.notions['nom:'+l].niv<2).length,mi=it.filter(l=>p.notions['nom:'+l].niv<3).length,reste=KPA.ORDRE.filter(l=>!it.includes(l)),t=M.taux(p);let n=fr>=5||mi>=14?0:fr>=3||mi>=9?1:t<.5?1:t>.85?3:2;if(!it.length)n=3;
  const f=(p.reglages.focus||[]).filter(l=>reste.includes(l));return[...f,...reste.filter(l=>!f.includes(l))].slice(0,n)},
 // une mission = révision, découverte, jeux variés, final
 plan(p){const off=p.reglages.jeuxOff||[],n=p.reglages.exercices||6,nv=M.nouvelles(p),it=M.introduites(p).length,ok=j=>!off.includes(j),P=[];
  const sons=M.introduites(p).some(l=>KPA.SONS.includes(l)&&M.connu(p,'nom:'+l)),mins=M.introduites(p).filter(l=>M.connu(p,'nom:'+l)).length>=3;
  if(it>=3)P.push({j:['lettre','pluie','chasse'].filter(ok)[Math.random()*3|0]||'lettre',rev:1});
  if(nv.length)P.push({j:'decouverte',l:nv});if(nv.length&&ok('lettre'))P.push({j:'lettre',l:nv});if(ok('trace'))P.push({j:'trace',l:nv.slice(0,2)});
  const der=p.derniersJeux||[],pool=['chasse','pluie','memory',...(mins?['paires']:[]),...(sons?['micro','objets']:[]),'puzzle','lettre'].filter(ok);
  let suite=mel(pool).sort((a,b)=>der.lastIndexOf(a)-der.lastIndexOf(b)).filter((x,i,a)=>a.indexOf(x)===i);
  if(sons&&ok('micro')&&!der.slice(-6).includes('micro'))suite=['micro',...suite.filter(x=>x!=='micro')];
  for(const j of suite){if(P.length>=n)break;if(P.length&&P[P.length-1].j===j)continue;P.push({j,l:j==='micro'||j==='paires'?[]:nv.slice(0,1)})}
  let k=0;while(P.length<n&&suite.length)P.push({j:suite[k++%suite.length],l:[]});
  const z=P.findIndex(x=>x.j==='puzzle');if(z>=0&&z<P.length-1)P.push(P.splice(z,1)[0]);
  return P.length?P:[{j:'lettre',l:nv}]},
 // mission à thème (13 et suivantes) : le thème fixe les jeux, le moteur choisit les lettres pour cette enfant
 planMission(p,n){const Q=KPA.QUARTIERS;if(n<=12)return{etapes:M.plan(p),q:0};const i=n>KPA.NB_MISSIONS?12+(n-13)%(KPA.NB_MISSIONS-12):n-1,q=i/12|0,[th]=Q[q].missions[i%12],T=KPA.THEMES[th],it=M.introduites(p),off=p.reglages.jeuxOff||[],N=p.reglages.exercices||6,P=[],o={q,theme:th,min:!!T.min,proches:!!T.proches};
  const nv=M.nouvelles(p),sons=it.some(l=>KPA.SONS.includes(l)&&M.connu(p,'nom:'+l)),mins=it.filter(l=>M.connu(p,'nom:'+l)).length>=3;
  let ls=it;if(T.lettres)ls=it.filter(l=>T.lettres.includes(l));
  if(T.proches){const pr=['BD','MN','OQ','EF','PR','UV','CG','IJ','SZ','PB'].filter(x=>it.includes(x[0])&&it.includes(x[1])),cf=x=>[0,1].reduce((a,k)=>a+['nom:','min:'].reduce((b,t)=>b+(((p.notions[t+x[k]]||{}).conf||{})[x[1-k]]||0),0),0);ls=pr.map(x=>({x,w:cf(x)+Math.random()})).sort((a,b)=>b.w-a.w).slice(0,2).flatMap(z=>[...z.x])}
  if(T.mot){const ms=KPA.MOTS_SECRETS;o.mot=ms[Q.slice(1,q).reduce((a,z)=>a+z.missions.filter(m=>m[0]==='mot').length,Q[q].missions.slice(0,i%12).filter(m=>m[0]==='mot').length)%ms.length];ls=[...new Set(KPA.MOTS[o.mot].toUpperCase())].filter(l=>it.includes(l))}
  if(!ls.length)ls=it;ls=[...new Set(ls)].map(l=>({l,w:M.poids(p,'nom:'+l)*(.5+Math.random())})).sort((a,b)=>b.w-a.w).map(z=>z.l);
  if(nv.length){P.push({j:'decouverte',l:nv});if(!off.includes('lettre'))P.push({j:'lettre',l:nv})}
  const jx=T.jeux.map(j=>(j==='micro'||j==='objets')&&!sons?'lettre':j==='paires'&&!mins?'memory':j).filter(j=>!off.includes(j)),der=['mot','puzzle'].includes(jx[jx.length-1])?jx.pop():null,NN=Math.max(P.length+2,N)-(der?1:0);let k=0,r=0;
  const base=jx.length?jx:['lettre'];while(P.length<NN&&k<30){const j=base[k++%base.length];if(P.length&&P[P.length-1].j===j&&base.some(x=>x!==j))continue;const dec=ls.length?r++%ls.length:0;P.push({j,l:['micro','objets','paires'].includes(j)?(T.lettres?ls.filter(l=>KPA.SONS.includes(l)):[]):[...ls.slice(dec),...ls.slice(0,dec)]})}
  if(der)P.push({j:der,l:ls});return{...o,etapes:P}},
 // placement après l'aventure de découverte ou par le parent
 placer(p,noms=[],sons=[],mins=[]){const t=Date.now(),f=(k)=>{const n=M.n(p,k);n.vu++;n.ok++;n.suite=1;n.niv=Math.max(n.niv,2);n.jours=1;n.jd=KPA.Sauv.jour();n.pro=t};noms.forEach(l=>f('nom:'+l));sons.forEach(l=>f('son:'+l));mins.forEach(l=>f('min:'+l))},
 etape(p){const c=t=>KPA.ORDRE.filter(l=>['vert','violet'].includes(M.statut(p,t+':'+l))).length,i=M.introduites(p).length;
  if(i<26)return{niv:1,nom:'Découverte des lettres',suite:'Prochaines lettres : '+KPA.ORDRE.filter(l=>!M.introduites(p).includes(l)).slice(0,3).join(', ')};if(c('nom')<22)return{niv:1,nom:'Consolidation des 26 capitales',suite:'Réviser les lettres orange et violettes'};if(c('min')<20)return{niv:2,nom:'Les différentes écritures',suite:'Associer capitales et minuscules'};if(c('son')<14)return{niv:3,nom:'Les premiers sons',suite:'Relier chaque lettre à son son'};return{niv:4,nom:'Prête pour les syllabes',suite:'Le monde 2 (forêt enchantée) ouvrira les syllabes'}},
 conseils(p){const o=[],conf=[];for(const k in p.notions){const n=p.notions[k];for(const c in n.conf)if(n.conf[c]>=2)conf.push([k,c,n.conf[c]])}conf.sort((a,b)=>b[2]-a[2]);
  const dif=KPA.ORDRE.filter(l=>{const n=p.notions['nom:'+l];return n&&n.ko>=3&&n.niv<4});
  if(dif.length)o.push(`Lettres à revoir ensemble : ${dif.slice(0,5).join(', ')}. Cherchez-les sur les emballages ou dans un livre.`);
  if(conf[0]){const[k,c]=conf[0],l=k.slice(-1);o.push(k.startsWith('son')?`Les sons de ${l} et ${c} sont parfois confondus : dites-les en allongeant le son, l'un après l'autre.`:`${l} et ${c} sont parfois confondues : tracez-les côte à côte avec le doigt en nommant la différence.`)}
  const due=Object.keys(p.notions).filter(k=>p.notions[k].niv>=3&&Date.now()>p.notions[k].pro).length;if(due)o.push(`${due} notion${due>1?'s':''} à réviser : une mission courte suffit, le jeu les choisit tout seul.`);
  if(M.taux(p)<.5&&(p.recent||[]).length>8)o.push('Les derniers exercices étaient difficiles : le jeu a réduit les nouveautés. Vous pouvez aussi baisser la difficulté.');
  const pj=Object.keys(p.jours).sort().slice(-3).reduce((a,k)=>[a[0]+(p.jours[k].pif||0),a[1]+(p.jours[k].q||0)],[0,0]);if(pj[1]>=12&&pj[0]/pj[1]>.2)o.push('Beaucoup de réponses très rapides et fausses ces derniers jours : elle tape sans doute au hasard. Le jeu ralentit alors le rythme. Jouer cinq minutes à côté d’elle en demandant « tu entends quelle lettre ? » aide beaucoup.');
  if(!o.length)o.push('Tout va bien : deux ou trois petites missions par semaine suffisent pour ancrer les acquis.');return{textes:o,conf}}
};
})();
