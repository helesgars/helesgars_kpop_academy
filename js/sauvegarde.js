// SAUVEGARDES : IndexedDB + miroir localStorage, empreinte d'intégrité, copies datées, migrations de format.
// Une sauvegarde par enfant (« profil:ID ») + un état général (« etat »). Rien ne quitte l'appareil.
(()=>{
const SCHEMA=1,PRE='kpa:';let db=null;const mem={};
const hash=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0).toString(16)};
const ouvrir=()=>new Promise(r=>{try{const q=indexedDB.open('kpa',1);q.onupgradeneeded=()=>{q.result.createObjectStore('saves');q.result.createObjectStore('musiques',{keyPath:'id'})};q.onsuccess=()=>r(q.result);q.onerror=q.onblocked=()=>r(null)}catch(e){r(null)}});
const tx=(st,mode,f)=>new Promise((r,j)=>{if(!db)return r(undefined);try{const t=db.transaction(st,mode),q=f(t.objectStore(st));let v;if(q)q.onsuccess=()=>v=q.result;t.oncomplete=()=>r(v);t.onerror=t.onabort=()=>j(t.error)}catch(e){j(e)}});
const brutLire=async k=>{let a;try{a=await tx('saves','readonly',s=>s.get(k))}catch(e){}if(a)return a;try{const l=localStorage.getItem(PRE+k);if(l)return JSON.parse(l)}catch(e){}return mem[k]};
const brutEcrire=async(k,v,miroir=true)=>{mem[k]=v;let ok=false;try{await tx('saves','readwrite',s=>s.put(v,k));ok=!!db}catch(e){}if(miroir)try{localStorage.setItem(PRE+k,JSON.stringify(v));ok=true}catch(e){}return ok};
// migrations[n] transforme une donnée du format n vers n+1. Ne jamais supprimer une migration.
const MIGRATIONS={/* 1:d=>({...d,nouveauChamp:…}) */};
const ouvrirPaquet=p=>{if(!p||typeof p.json!=='string'||hash(p.json)!==p.h)return null;let d;try{d=JSON.parse(p.json)}catch(e){return null}
 for(let v=p.schema;v<SCHEMA;v++)if(MIGRATIONS[v])d=MIGRATIONS[v](d);return d};
const paquet=d=>{const json=JSON.stringify(d);return{schema:SCHEMA,version:KPA.VERSION,date:Date.now(),json,h:hash(json)}};
const jour=(t=Date.now())=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const file={};
const S=KPA.Sauv={SCHEMA,jour,alerte:null,persistant:false,ouvrirPaquet,paquet,
 async init(){db=await ouvrir();try{S.persistant=!!(navigator.storage&&navigator.storage.persist&&await navigator.storage.persist())}catch(e){}S.support=db?'IndexedDB':'secours'},
 async lire(k){
  const p=await brutLire(k);let d=ouvrirPaquet(p);if(d)return d;
  let l;try{l=JSON.parse(localStorage.getItem(PRE+k)||'null')}catch(e){}if(d=ouvrirPaquet(l))return d;
  for(const c of await S.copies(k)){if(d=ouvrirPaquet(await brutLire(c))){S.alerte=`Une sauvegarde (${k}) était abîmée : la copie du ${c.split('@')[1]} a été restaurée.`;return d}}
  if(p){S.alerte=`Sauvegarde illisible conservée sous « ${k}!illisible ».`;await brutEcrire(k+'!illisible',p,false)}
  return null},
 // les écritures d'une même clé sont mises en file pour ne jamais se croiser
 ecrire(k,d){const p=paquet(d);return file[k]=(file[k]||Promise.resolve()).then(async()=>{const a=await brutLire(k);if(a&&ouvrirPaquet(a)&&jour(a.date)!==jour()){await brutEcrire(k+'@'+jour(a.date),a,false);for(const c of (await S.copies(k)).slice(7))await tx('saves','readwrite',s=>s.delete(c)).catch(()=>{})}return brutEcrire(k,p)})},
 async copies(k){let ks=[];try{ks=await tx('saves','readonly',s=>s.getAllKeys())||[]}catch(e){}return ks.filter(x=>x.startsWith(k+'@')).sort().reverse()},
 lireCopie:async c=>ouvrirPaquet(await brutLire(c)),
 musiques:()=>tx('musiques','readonly',s=>s.getAll()).then(r=>r||[]).catch(()=>[]),
 ajouterMusique:m=>tx('musiques','readwrite',s=>s.put(m)),oterMusique:id=>tx('musiques','readwrite',s=>s.delete(id)),
 exporter(etat,profils){return JSON.stringify({jeu:'kpop-academy',...paquet({etat,profils})})},
 importer(txt){let p;try{p=JSON.parse(txt)}catch(e){throw Error("Ce fichier n'est pas une sauvegarde du jeu.")}if(p.jeu!=='kpop-academy')throw Error("Ce fichier n'est pas une sauvegarde du jeu.");if(p.schema>SCHEMA)throw Error('Sauvegarde créée par une version plus récente du jeu : mettez d’abord le jeu à jour.');const d=ouvrirPaquet(p);if(!d||!d.etat||!Array.isArray(d.profils))throw Error('La sauvegarde est incomplète ou abîmée. Rien n’a été modifié.');return d}};
})();
