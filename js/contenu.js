// CONTENUS PÉDAGOGIQUES ET RÉCOMPENSES — modifiables sans toucher au moteur
window.KPA=window.KPA||{};
KPA.VERSION='1.5.0';
KPA.HISTORIQUE=[['1.5.0','29/12/2026',"Mode à deux sur la même tablette : quatre jeux coopératifs, une scène à préparer ensemble et le Grand Concert des Deux Sœurs."],['1.4.0','29/12/2026',"Réfléchir rapporte plus que taper au hasard : on écoute avant de toucher, les réponses changent de place après une erreur, aucune n'est retirée. Œuf magique réchauffé par les réussites du premier coup, 24 bébés et un nid où s'en occuper. Espace parent : temps de jeu détaillé, session par session."],['1.3.0','29/12/2026',"Nouvelles façons de jouer débloquées pendant l'aventure : 7 jeux d'action, pouvoirs magiques, portes au choix, grand défi toutes les 6 missions. Missions plus courtes (5 étapes au lieu de 6)."],['1.2.1','29/12/2026','Nouveau logo (micro-cristal) pour le raccourci et l’écran de chargement.'],['1.2.0','25/12/2026',"48 nouvelles missions dans quatre quartiers (60 au total), deux mini-jeux (objets mystères, mot secret), quatre compagnons et 21 autres récompenses, missions à rejouer."],['1.1.1','25/12/2026',"Lettres dites plus lentement et répétées, sons des consonnes par syllabes (ma, mo, mi), forte baisse de la consommation et de la chauffe, mise en veille sans toucher."],['1.1.0','25/12/2026',"Nouvelles voix naturelles : Soline, Naïa et Luna ont chacune la leur, et le jeu parle avec la voix de l'héroïne choisie."],['1.0.0','24/12/2026',"Première version jouable : monde 1 (Mélodia), 26 lettres, premiers sons, 8 mini-jeux, loge, album, concerts, espace parent."]];
// Ordre d'introduction : voyelles et consonnes « continues » d'abord, pour former vite des syllabes (MA, LI, SO…)
KPA.ORDRE=[...'AOIMLUSERFNPTVDJCBGZHKQYXW'];
KPA.MOTS={A:'avion',B:'ballon',C:'cadeau',D:'domino',E:'melon',F:'fleur',G:'gâteau',H:'hibou',I:'igloo',J:'jupe',K:'kiwi',L:'lune',M:'mouton',N:'nuage',O:'orange',P:'papillon',Q:'quille',R:'robot',S:'soleil',T:'tortue',U:'usine',V:'voiture',W:'wagon',X:'xylophone',Y:'yoyo',Z:'zèbre'};
// Lettres dont le son simple est travaillé dans cette version (h muet, e/k/q/w/x/y : plus tard ; e n'est pas entendu au début d'un mot simple)
KPA.SONS=[...'AOIMLUSRFNPTVDJCBGZ'];
// Lettres qui peuvent faire le même son : jamais proposées comme pièges
KPA.MEME_SON={C:'KQ',S:'CZX',Z:'S',J:'G',G:'J',I:'Y',V:'W',O:'',E:'',F:''};
// Confusions fréquentes (écartées au début, travaillées ensuite)
KPA.PROCHES={maj:{B:'DPR',D:'BOP',P:'BRF',R:'PB',M:'NW',N:'MZH',E:'FL',F:'EPT',O:'QCDG',Q:'OG',C:'GOQ',G:'CQO',U:'VJ',V:'UWY',W:'MV',I:'LJT',J:'IUL',L:'IJE',T:'IFL',Z:'NS',S:'ZG',A:'VH',H:'NA',K:'XR',X:'KY',Y:'VX'},
 min:{b:'dpqh',d:'bqpa',p:'qbd',q:'pdg',m:'nw',n:'muhr',u:'nv',v:'uwy',w:'vm',a:'odeq',e:'ac',o:'ace',c:'eo',i:'lj',l:'it',t:'lf',f:'t',j:'ig',g:'qj',h:'nb',r:'nv',s:'z',z:'s',k:'hx',x:'k',y:'vg'}};
// Tracés des capitales (boîte 100x100), dans l'ordre et le sens d'écriture
KPA.TRACES={A:['M50 10L22 90','M50 10L78 90','M32 62H68'],B:['M28 10V90','M28 10H46C72 10 72 48 46 48H28','M28 48H50C80 48 80 90 50 90H28'],C:['M76 26C62 4 22 6 22 50C22 94 62 96 76 74'],D:['M28 10V90','M28 10H42C88 10 88 90 42 90H28'],E:['M30 10V90','M30 10H72','M30 50H64','M30 90H72'],F:['M30 10V90','M30 10H72','M30 50H64'],G:['M76 26C62 4 22 6 22 50C22 96 66 98 77 72V54H54'],H:['M26 10V90','M74 10V90','M26 50H74'],I:['M50 10V90'],J:['M62 10V64C62 94 30 96 27 70'],K:['M28 10V90','M72 10L28 54','M42 42L74 90'],L:['M32 10V90H72'],M:['M18 10V90','M18 10L50 62L82 10','M82 10V90'],N:['M24 10V90','M24 10L76 90','M76 10V90'],O:['M50 10C12 10 12 90 50 90C88 90 88 10 50 10'],P:['M30 10V90','M30 10H48C80 10 80 54 48 54H30'],Q:['M50 10C12 10 12 90 50 90C88 90 88 10 50 10','M56 66L80 94'],R:['M30 10V90','M30 10H48C80 10 80 52 48 52H30','M46 52L74 90'],S:['M72 24C62 4 26 6 28 30C30 52 74 46 74 70C74 94 34 98 24 76'],T:['M20 10H80','M50 10V90'],U:['M24 10V58C24 100 76 100 76 58V10'],V:['M22 10L50 90L78 10'],W:['M12 10L32 90L50 34L68 90L88 10'],X:['M24 10L76 90','M76 10L24 90'],Y:['M24 10L50 48','M76 10L50 48V90'],Z:['M24 10H76L24 90H76']};
KPA.JEUX={lettre:'La lettre magique',chasse:'La chasse aux lettres',paires:'Les paires magiques',memory:'Le memory',pluie:"La pluie d'étoiles",trace:'Le tracé magique',micro:'Le micro magique',puzzle:'Le puzzle magique',objets:'Les objets mystères',mot:'Le mot secret'};
KPA.MONDES=[{id:'ville',nom:'Mélodia, la ville musicale',x:15,y:60,ouvert:true},{id:'foret',nom:'La forêt enchantée',x:30,y:28},{id:'chateau',nom:'Le château de cristal',x:42,y:64},{id:'animaux',nom:"L'île aux animaux",x:53,y:27},{id:'nuages',nom:'Le royaume des nuages',x:66,y:60},{id:'mer',nom:'La cité sous-marine',x:75,y:24},{id:'montagne',nom:'La montagne magique',x:88,y:52},{id:'foire',nom:'La fête foraine',x:92,y:18},{id:'galaxie',nom:'La galaxie musicale',x:28,y:80},{id:'scene',nom:'La grande scène',x:78,y:82}];
// OBJETS : cat = catégorie de la loge ; prix en cristaux, ou mission = gagné à la mission n
KPA.ITEMS=[
 {id:'tenue:soleil',de:'soline',prix:40},{id:'tenue:vague',de:'naia',prix:40},{id:'tenue:lune',de:'luna',prix:40},{id:'tenue:bonbon',mission:4},{id:'tenue:neon',prix:90},{id:'tenue:arcenciel',prix:120},{id:'tenue:papillon',mission:8},{id:'tenue:cristal',prix:150},{id:'tenue:galaxie',prix:200},{id:'tenue:royale',mission:12},
 {id:'chaussures:baskets',base:1},{id:'chaussures:bottes',prix:30},{id:'chaussures:argent',prix:50},{id:'chaussures:or',prix:80},{id:'chaussures:nuit',prix:80},
 {id:'coiffure:ondes',de:'soline',prix:30},{id:'coiffure:boucles',de:'naia',prix:30},{id:'coiffure:carre',de:'luna',prix:30},{id:'coiffure:couettes',prix:45},
 ...['#F0813A','#14A3A0','#2F3F94'].map((c,i)=>({id:'cheveux:'+c,de:['soline','naia','luna'][i],prix:20})),...['#FFD257','#FF7EB6','#8A4B2A','#3BB870','#E8E4F8'].map(c=>({id:'cheveux:'+c,prix:35})),
 {id:'tete:rien',base:1},{id:'tete:etoile',de:'soline',prix:20},{id:'tete:coquillage',de:'naia',prix:20},{id:'tete:lune',de:'luna',prix:20},{id:'tete:noeud',mission:2},{id:'tete:oreilles',mission:5},{id:'tete:fleurs',prix:60},{id:'tete:casque',prix:100},{id:'tete:couronne',mission:10},
 {id:'micro:rose',base:1},{id:'micro:turquoise',base:1},{id:'micro:bleu',base:1},{id:'micro:or',mission:3},{id:'micro:cristal',prix:90},
 {id:'ailes:rien',base:1},{id:'ailes:fee',mission:7},{id:'ailes:papillon',prix:140},{id:'ailes:plumes',mission:11},
 {id:'ami:filou',mission:1},{id:'ami:plume',mission:6},{id:'ami:bidouille',mission:12},
 {id:'mur:rose',base:1},{id:'mur:nuit',prix:40},{id:'mur:menthe',prix:40},{id:'mur:soleil',prix:40},
 {id:'meuble:coussin',prix:20},{id:'meuble:tapis',prix:25},{id:'meuble:plante',prix:30},{id:'meuble:lampe',prix:35},{id:'meuble:enceinte',prix:50},{id:'meuble:guitare',prix:60},{id:'meuble:peluche',mission:9},
 // quartiers 2 à 5
 {id:'tete:beret',mission:14},{id:'meuble:piano',mission:16},{id:'tenue:ballon',mission:18},{id:'chaussures:fraise',mission:20},{id:'micro:menthe',mission:22},{id:'ami:pompon',mission:24},
 {id:'mur:bonbon',mission:26},{id:'tenue:sucre',mission:28},{id:'tete:diademe',mission:30},{id:'cheveux:#5CC8FF',mission:32},{id:'meuble:aquarium',mission:34},{id:'ami:praline',mission:36},
 {id:'tete:marin',mission:38},{id:'tenue:marine',mission:40},{id:'chaussures:nuage',mission:42},{id:'meuble:disco',mission:44},{id:'tenue:lanterne',mission:46},{id:'ami:flammeche',mission:48},
 {id:'tete:antennes',mission:50},{id:'tenue:licorne',mission:52},{id:'micro:lavande',mission:54},{id:'meuble:telescope',mission:56},{id:'tenue:aurore',mission:58},{id:'mur:etoiles',mission:59},{id:'ami:opale',mission:60},
 // cadeaux du mode à deux (nombre de grands concerts donnés ensemble)
 {id:'tenue:duo',duo:1},{id:'ailes:coeurs',duo:2},{id:'tete:duo',duo:3}];
KPA.CATS={tenue:1,coiffure:1,cheveux:1,tete:1,chaussures:1,micro:1,ailes:1,ami:1,mur:1,meuble:1};
KPA.SCENES=[{id:'neon',mission:3},{id:'nuages',mission:6},{id:'galaxie',mission:11}];
KPA.CHANSONS=[{id:'concert1',bpm:126,mission:3,c:'#FF5FA8'},{id:'concert2',bpm:132,mission:6,c:'#5B78F5'},{id:'concert3',bpm:112,mission:9,c:'#FFB02E'}];
KPA.SYMBOLES=['etoile','coeur','lune','fleur','gemme'];
KPA.COULEURS=['#FF5FA8','#8E6BFF','#22C7C2','#FFB02E','#4F8BFF','#5CC96B'];
