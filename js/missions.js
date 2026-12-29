// MISSIONS SUPPLÉMENTAIRES (13 à 60) — même niveau que les 12 premières : lettres, écritures, premiers sons.
// Chaque mission : [thème, petite histoire dite par l'héroïne]. Pour en ajouter : compléter ici, puis enregistrer les voix (tools/gen_voix.py).
window.KPA=window.KPA||{};
KPA.QUARTIERS=[
 {id:'ville',nom:'Le centre de Mélodia',teinte:0,ami:'bidouille'},
 {id:'parc',nom:'Le parc des ballons',teinte:-60,ami:'pompon',missions:[
  ['voyelles',"Pompon le lapin a perdu ses ballons ! Attrapons d'abord les voyelles."],
  ['chasse',"Des lettres se cachent derrière les arbres. On les cherche ?"],
  ['mot',"Le vent a mélangé un mot secret. Retrouvons ses lettres !"],
  ['trace',"Le chemin du parc s'est effacé. Trace les lettres pour le dessiner !"],
  ['sons',"Les oiseaux chantent le début des mots. Tends bien l'oreille !"],
  ['pluie',"Des étoiles tombent sur le parc ! Vite, attrapons les bonnes !"],
  ['minuscules',"Les grandes lettres cherchent leurs petites. Aidons-les !"],
  ['objets',"Quel bazar au pique-nique ! Trouvons les bons objets."],
  ['mot',"Un cerf-volant porte un mot secret. Attrapons ses lettres !"],
  ['puzzle',"Le vent a découpé une belle image. On la répare ?"],
  ['jumelles',"Certaines lettres se ressemblent beaucoup. Ouvre bien les yeux !"],
  ['fete',"C'est la fête des ballons ! Un peu de tout, et un concert à la fin !"]]},
 {id:'marche',nom:'Le marché des douceurs',teinte:-25,ami:'praline',missions:[
  ['objets',"Praline le panda ouvre son marché. Aide-le à ranger ses objets !"],
  ['memory',"Les boîtes de bonbons sont toutes mélangées. Trouvons les paires !"],
  ['trace',"Décorons les gâteaux avec de belles lettres en sucre !"],
  ['mot',"Une étiquette a perdu ses lettres. Retrouvons le mot !"],
  ['voyelles',"Les voyelles se cachent dans les sucettes. Miam !"],
  ['sons',"Le marchand chuchote le début des mots. Tu l'entends ?"],
  ['chasse',"Des lettres se sont glissées entre les étals. Cherchons bien !"],
  ['minuscules',"Chaque grande boîte a une petite boîte. Remettons-les ensemble !"],
  ['pluie',"Il pleut des bonbons étoilés ! Attrape les bonnes lettres !"],
  ['mot',"Le livre de recettes cache un mot. On le découvre ?"],
  ['jumelles',"Deux lettres se sont déguisées. Sauras-tu les reconnaître ?"],
  ['fete',"C'est le grand goûter de Praline ! Tout le monde chante !"]]},
 {id:'port',nom:'Le port des lumières',teinte:35,ami:'flammeche',missions:[
  ['pluie',"Le petit dragon Flammèche veut rallumer le phare. Attrapons les étoiles !"],
  ['sons',"Les vagues murmurent des sons. Écoutons-les ensemble !"],
  ['mot',"Une bouteille flotte sur l'eau. Elle contient un mot secret !"],
  ['chasse',"Des lettres se cachent parmi les bateaux. Tu les vois ?"],
  ['objets',"Les marins ont mélangé leurs affaires. Aidons-les !"],
  ['trace',"Dessinons des lettres de lumière pour guider les bateaux !"],
  ['minuscules',"Chaque grand bateau cherche son petit bateau. À toi de jouer !"],
  ['memory',"Le coffre du port est plein de cartes. Trouvons les paires !"],
  ['mot',"Les lanternes forment un mot. Allumons-les une par une !"],
  ['jumelles',"Dans le brouillard, des lettres se ressemblent. Regarde bien !"],
  ['puzzle',"La carte au trésor est en morceaux. On la reconstitue ?"],
  ['fete',"Le phare brille à nouveau ! C'est la fête au port !"]]},
 {id:'jardin',nom:'Le jardin des étoiles',teinte:75,ami:'opale',missions:[
  ['trace',"Opale la petite licorne dessine dans le ciel. Trace les lettres avec elle !"],
  ['mot',"Les étoiles forment un mot secret. Allumons ses lettres !"],
  ['sons',"Les fleurs de lune chantent tout doucement. Écoute bien !"],
  ['chasse',"Des lettres brillent dans la nuit. Trouvons-les toutes !"],
  ['voyelles',"Les voyelles dorment dans les fleurs. Réveillons-les doucement !"],
  ['objets',"Les lucioles éclairent des objets mystères. Lequel est le bon ?"],
  ['minuscules',"Chaque grande étoile a une petite étoile. Retrouvons les familles !"],
  ['pluie',"Une pluie d'étoiles filantes ! Attrape les bonnes lettres !"],
  ['memory',"La lune joue à cache-cache avec les cartes. Trouvons les paires !"],
  ['jumelles',"Les lettres se regardent dans le miroir du lac. Attention aux jumelles !"],
  ['mot',"Voici le dernier mot secret du jardin. Tu es prête ?"],
  ['fete',"Toute la ville est réveillée ! Voici la plus grande des fêtes !"]]}];
KPA.NB_MISSIONS=KPA.QUARTIERS.length*12;
// Mots secrets : une image par mot (mots référents du jeu). La lecture est toujours accompagnée par la voix.
KPA.MOTS_SECRETS=[...'LRKVJYSOTFDUHI'];
// Thèmes : jeux proposés dans l'ordre ; le moteur choisit les lettres selon chaque enfant
KPA.THEMES={
 voyelles:{jeux:['lettre','pluie','chasse','memory','trace'],lettres:'AEIOUY'},
 jumelles:{jeux:['lettre','memory','chasse','lettre','paires'],proches:true},
 minuscules:{jeux:['paires','lettre','memory','paires','lettre'],min:true},
 sons:{jeux:['micro','objets','lettre','micro','pluie']},
 objets:{jeux:['objets','lettre','objets','memory','micro']},
 trace:{jeux:['trace','lettre','trace','chasse','trace']},
 chasse:{jeux:['chasse','lettre','chasse','micro','chasse']},
 pluie:{jeux:['pluie','trace','pluie','objets','pluie']},
 memory:{jeux:['memory','lettre','memory','micro','memory']},
 puzzle:{jeux:['lettre','objets','trace','pluie','puzzle']},
 mot:{jeux:['lettre','chasse','trace','pluie','mot'],mot:true},
 fete:{jeux:['pluie','objets','paires','chasse','puzzle']}};
