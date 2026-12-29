# -*- coding: utf-8 -*-
# Toutes les phrases dites par le jeu. Modifier ici puis relancer gen_audio.py
# noms des lettres écrits comme ils se prononcent (« heu » : écrit « eu », la voix dirait « u »)
NOM=dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",["a","bé","cé","dé","heu","effe","gé","hache","i","ji","ka","elle","ème","ène","o","pé","ku","erre","esse","té","u","vé","double vé","ixe","i grec","zède"]))
MOT={'A':"avion",'B':"ballon",'C':"cadeau",'D':"domino",'E':"melon",'F':"fleur",'G':"gâteau",'H':"hibou",'I':"igloo",'J':"jupe",'K':"kiwi",'L':"lune",'M':"mouton",'N':"nuage",'O':"orange",'P':"papillon",'Q':"quille",'R':"robot",'S':"soleil",'T':"tortue",'U':"usine",'V':"voiture",'W':"wagon",'X':"xylophone",'Y':"yoyo",'Z':"zèbre"}
L={}
for c,n in NOM.items():
    m=MOT[c]
    L['nom_'+c]=f"{n} !"
    L['mot_'+c]=f"{'une' if c in 'FJLOQTUV' else 'un'} {m}."
    L['trouve_'+c]=f"Peux-tu trouver la lettre, {n} ?"
    L['touche_'+c]=f"Touche la lettre, {n} !"
    L['chasse_'+c]=f"Trouve toutes les lettres, {n}, cachées dans la ville !"
    L['pluie_'+c]=f"Attrape les étoiles avec la lettre, {n} !"
    L['voici_'+c]=f"Voici la lettre, {n} !"
    L['comme_'+c]=(f"{n} ! Comme dans {m} !" if c in 'EHQ' else f"{n} ! Comme {m} !" if c in 'IUKONGX' else f"{n}, comme {m}.")
    L['trace_'+c]=f"Avec ton doigt, trace la lettre, {n}. Suis l'étoile !"
    L['oui_'+c]=f"Oui ! C'est la lettre, {n} !"
    L['ca_'+c]=f"Ça, c'est la lettre, {n}."
    L['dans_'+c]=f"comme dans {m}."
    L['petit_'+c]=f"La lettre {n} s'écrit aussi comme ça, en minuscule."
G={
'bienvenue':"Bienvenue à la Ka-pop Académie !",'touche_jouer':"Touche la grande étoile pour commencer !",
'qui_joue':"Coucou ! Qui joue aujourd'hui ? Touche ton image !",'nouveau_profil':"Bienvenue ! Choisis ta chanteuse préférée !",
'choisis_couleur':"Super choix ! Maintenant, choisis ta couleur préférée !",'choisis_symbole':"Choisis ton symbole magique. Il te servira à te retrouver !",'c_est_parti':"C'est parti !",
'moi_soline':"Coucou ! Moi, c'est Soline ! J'adore chanter au soleil !",'moi_naia':"Salut ! Je suis Naïa ! J'adore danser comme les vagues !",'moi_luna':"Bonjour ! Moi, c'est Luna ! J'adore la musique et les étoiles !",
'histoire1':"À Mélodia, la ville de la musique, tout le monde chante et tout le monde danse.",
'histoire2':"Notre musique vient des cristaux magiques. Dans chaque cristal, il y a une lettre !",
'histoire3':"Mais un matin, un petit monstre très coquin a éternué si fort, que tous les cristaux se sont envolés !",
'histoire4':"Tu veux bien nous aider à les retrouver ? Ensemble, on va préparer un immense concert !",
'eval0':"D'abord, éclate les bulles magiques ! Touche-les avec ton doigt !",'eval1':"Bravo ! Fais glisser l'étoile jusqu'au micro !",'eval2':"Regarde, des cristaux ! Écoute bien, et touche le bon !",
'eval_fin':"Merci ! Tu as réveillé les premiers cristaux ! La ville commence à briller !",'eval_jsp':"Si tu ne sais pas, ce n'est pas grave ! Touche le nuage.",
'eval_min':"Retrouve la petite lettre qui va avec la grande !",'eval_son':"Écoute bien. Quelle lettre entends-tu au début ?",
'eval_ma':"Trouve la syllabe, ma !",'eval_li':"Trouve la syllabe, li !",'eval_so':"Trouve la syllabe, so !",'eval_mot':"Que dit ce mot ? Touche la bonne image !",
'carte':"Voici la carte ! Touche la ville qui brille pour y aller !",'carte_ville':"Mélodia, la ville de la musique !",'bientot':"Ce monde dort encore. Il se réveillera bientôt !",
'ville':"Touche l'étoile qui brille pour commencer ta mission !",'mission_non':"Pas encore ! Commence par l'étoile qui brille.",
'mission_go1':"C'est parti pour une nouvelle mission !",'mission_go2':"On y va ! Les cristaux nous attendent !",'mission_go3':"Prête ? La ville a besoin de toi !",
'libre':"Choisis le jeu que tu préfères !",
'j_lettre':"La lettre magique !",'j_chasse':"La chasse aux lettres !",'j_paires':"Les paires magiques !",'j_memory':"Le mémori !",'j_pluie':"La pluie d'étoiles !",'j_trace':"Le tracé magique !",'j_micro':"Le micro magique !",'j_puzzle':"Le puzzle magique !",
'nouvelle':"Oh ! Un nouveau cristal ! Regarde bien !",'touche_cristal':"Touche le cristal pour le réveiller !",
'paires':"Fais glisser chaque grande lettre vers sa petite lettre !",'paires_im':"Fais glisser chaque lettre vers son image !",
'memory':"Retourne les cartes, et trouve celles qui vont ensemble !",'memory_im':"Retourne les cartes. Trouve la lettre, et l'image qui va avec !",
'micro':"Le micro magique va chanter. Écoute bien le début !",'micro_q':"Quelle lettre entends-tu au début ?",
'puzzle':"Trouve la bonne lettre pour gagner un morceau d'image !",'puzzle_pose':"Super ! Pose le morceau à sa place !",'puzzle_fin':"Waouh ! L'image est terminée !",
'trace_encore':"Repars de l'étoile, tout doucement.",'trace_trait':"Très bien ! Encore un trait !",
'bravo1':"Bravo !",'bravo2':"Super !",'bravo3':"Génial !",'bravo4':"Oui, c'est ça !",'bravo5':"Tu es formidable !",'bravo6':"Magnifique !",'bravo7':"Quelle championne !",'bravo8':"Waouh, bien joué !",'bravo9':"Tu as l'oreille d'une vraie star !",'bravo10':"C'est exactement ça !",'bravo11':"Parfait !",'bravo12':"Tu brilles !",
'effort1':"Tu n'as pas abandonné, bravo !",'effort2':"Bravo, tu as bien cherché !",'effort3':"Tu y es arrivée !",
'presque1':"Presque ! On essaie encore ensemble ?",'presque2':"Bonne idée ! Écoute encore une fois.",'presque3':"Pas tout à fait. Regarde bien !",'presque4':"Essaye encore ! Tu vas y arriver !",
'indice':"Je t'aide un peu. Regarde, le bon cristal brille !",'solution':"Regarde, c'est ici ! Touche avec moi !",'solution_paire':"Regarde ! Ils vont ensemble !",
'plus_facile':"On fait une petite pause rigolote ! Éclate les bulles !",
'cristaux':"Tu as gagné des cristaux !",'coffre':"Touche le coffre pour l'ouvrir !",'gagne_objet':"Regarde ce que tu as gagné ! C'est pour toi !",'gagne_tenue':"Bravo ! Tu as gagné une nouvelle tenue !",'gagne_carte':"Tu as une nouvelle carte de collection !",
'gagne_filou':"Oh ! Un petit renard étoilé ! Il s'appelle Filou, et il veut être ton ami !",'gagne_plume':"Voici Plume, le chat ailé ! Il veut t'accompagner !",'gagne_bidouille':"Le petit monstre s'appelle Bidouille. Il est désolé d'avoir éternué ! Maintenant, c'est ton ami !",
'fin_mission':"Mission réussie ! Grâce à toi, la ville retrouve sa musique !",'fin_pause':"Tu as très bien travaillé. C'est le moment de faire une petite pause !",'fin_temps':"C'est fini pour aujourd'hui ! Tes trésors t'attendent. À bientôt !",'fin_encore':"Touche l'étoile pour continuer, ou la maison pour t'arrêter.",'appris':"Regarde tous les cristaux que tu as fait briller !",
'loge':"Bienvenue dans ta loge ! Touche ce qui te plaît !",'loge_achat':"Tu veux le garder ? Touche les cristaux !",'loge_pas_assez':"Encore quelques cristaux, et il sera à toi ! Joue une mission pour en gagner.",'loge_mission':"Tu le gagneras pendant une mission !",'loge_achete':"C'est à toi ! Ça te va très bien !",'loge_favori':"C'est rangé dans ton armoire !",
'album':"Voici tes cartes ! Touche une carte pour l'écouter.",
'concert_prep':"Prépare ton concert ! Choisis ce que tu aimes.",'concert_go':"Grâce à toi, le concert peut commencer !",'concert_touche':"Touche l'écran pour lancer des étoiles !",'concert_fin':"Merci ! Merci ! Quel concert magnifique !",'concert_non':"La scène ouvrira après quelques missions !",
'finale':"Tous les cristaux de la ville sont réveillés ! C'est l'heure du grand concert !",
'aide':"Touche la grande bulle pour écouter encore la consigne.",'pause':"Tu veux continuer, ou t'arrêter ?",
'chante':"La la la la !",'bidou1':"Atchoum !",'bidou2':"Hi hi hi !",
}
for c in 'YQHD': L['mot_'+c]=f"C'est {'une' if c=='Q' else 'un'} {MOT[c]} !"
# missions supplémentaires : textes lus directement dans le jeu (game/js/missions.js)
import re as _re,os as _os
_q=0
for _l in open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../game/js/missions.js'),encoding='utf8'):
    _m=_re.match(r'''\s+\['(\w+)',"(.+)"\]''',_l)
    if _m: G['m_%d'%(13+_q)]=_m[2];_q+=1
assert _q==48,_q
G.update({'j_objets':"Les objets mystères !",'j_mot':"Le mot secret !",'objets':"Quelle image commence comme ça ? Écoute bien !",'objets_q':"Quelle image commence pareil ?",
'mot_go':"Touche chaque lettre qui brille, pour réveiller le mot !",'mot_fin':"Et tous ensemble, ça fait :",
'quartier_parc':"Bienvenue au parc des ballons ! Pompon le lapin a besoin de toi !",'quartier_marche':"Bienvenue au marché des douceurs ! Praline le panda t'attend !",'quartier_port':"Bienvenue au port des lumières ! Le petit dragon Flammèche a besoin d'aide !",'quartier_jardin':"Bienvenue au jardin des étoiles ! Opale la licorne est si contente de te voir !",
'j_glisse':"La glisse des étoiles !",'j_nuages':"Le saut des nuages !",'j_gourmand':"Le monstre gourmand !",'j_canon':"Le lance-étoiles !",'j_piano':"Le piano magique !",'j_lampe':"La lampe magique !",'j_vol':"Le vol en ballon !",'j_defi':"Le grand défi !",
'glisse':"Touche le chemin où tu veux glisser !",'nuages':"Saute de nuage en nuage, jusqu'à la lune !",'nuages_fin':"Youpi ! On a touché la lune !",'gourmand':"Il a très faim ! Fais glisser les bonnes lettres dans sa bouche !",'gourmand_beurk':"Beurk ! Il n'aime pas celle-là !",'gourmand_fin':"Miam ! Il a le ventre bien rond !",'canon':"Touche une bulle pour tirer une étoile !",'piano':"Écoute la musique, puis rejoue-la !",'piano_toi':"À toi de jouer !",'piano_encore':"On écoute encore une fois.",'lampe':"Il fait tout noir ! Promène ton doigt pour éclairer.",'vol':"Garde ton doigt appuyé pour monter. Lâche pour descendre !",
'defi1':"Oh ! Coquillon l'escargot géant est si timide qu'il se cache ! Attrape les bonnes bulles pour le rassurer !",'defi2':"Regarde ! Il sort le bout de ses yeux !",'defi3':"Il a presque envie de sortir ! Chatouille sa coquille ! Touche-la partout !",'defi_fin':"Ha ha ha ! Coquillon est sorti, et il danse avec nous !",'defi_pluie':"Attrape tous les cristaux !",
'temps1':"Prends ton temps. Écoute, regarde, puis touche !",'temps2':"Doucement ! On écoute encore une fois.",'temps3':"Hop, on respire ! On cherche avec les yeux d'abord.",'change':"Les lettres ont changé de place ! Cherche bien !",'retiens':"Regarde bien, et retiens !",
'premier1':"Du premier coup ! L'œuf se réchauffe !",'premier2':"Tu as bien réfléchi !",'premier3':"Tu as bien écouté, bravo !",
'oeuf_neuf':"Oh, un œuf magique ! Il se réchauffe chaque fois que tu trouves du premier coup. Alors, écoute bien !",'oeuf_pret':"L'œuf bouge ! Touche-le pour l'aider à éclore !",'oeuf_eclot':"Oh ! Un bébé tout mignon ! Il va vivre dans ton nid !",'nid':"Voici ton nid ! Donne à manger à tes bébés, et fais-leur des câlins !",'nid_vide':"Ton nid attend son premier bébé. Trouve du premier coup pour réchauffer l'œuf !",'miam':"Miam miam !",'grandi':"Regarde, il a grandi !",
'duo':"On joue à deux ! Ensemble, préparons le grand concert des deux sœurs !",'duo_go':"Touchez la grande étoile pour jouer ensemble !",'duo_toi':"À toi !",'duo_bravo1':"Quelle équipe !",'duo_bravo2':"Vous êtes super fortes, ensemble !",'duo_bravo3':"Bravo toutes les deux !",'duo_invite':"Avec qui veux-tu jouer ?",
'j_pont':"Le pont arc-en-ciel !",'pont':"Chacune son tour, trouvez vos lettres pour construire le pont !",'pont_fin':"Youpi ! On s'est retrouvées !",
'j_cadenas':"Les bulles magiques !",'cadenas':"L'une cherche la lettre, l'autre cherche l'image ! Il faut les deux pour ouvrir la bulle !",'cadenas_change':"On échange !",'cadenas_fin':"Tout le monde est libre ! Merci à vous deux !",
'j_panier':"Le grand panier !",'panier':"Appuyez chacune sur votre bouton pour pousser le panier ! Attrapez les bonnes lettres !",
'j_duopiano':"Le duo musical !",'duopiano':"Écoutez bien, puis rejouez la musique ensemble !",
'duo_piece1':"Regardez ! Les projecteurs sont installés !",'duo_piece2':"Regardez ! Les rideaux brillants sont prêts !",'duo_piece3':"Regardez ! Les ballons sont accrochés !",'duo_piece4':"Regardez ! Les instruments sont arrivés !",'duo_piece5':"La scène est prête ! C'est l'heure du grand concert des deux sœurs !",
'duo_fin':"Merci à vous deux ! Quelle équipe de stars !",'duo_cadeau':"Voici un cadeau pour chacune de vous !",'loge_duo':"Tu le gagneras en jouant à deux !",
'nouveau_jeu':"Surprise ! Tu as débloqué un nouveau jeu !",'pouvoir_neuf':"J'ai retrouvé mon pouvoir magique ! Quand le bouton brille, touche-le !",'pouvoir':"Pouvoir magique !",'choix':"Deux portes magiques ! Laquelle veux-tu ouvrir ?",'combo3':"Trois à la suite ! Génial !",'combo5':"Cinq à la suite ! Incroyable !",'jeu_ferme':"Ce jeu s'ouvrira pendant une prochaine mission !",
'quartier_ouvre':"Un nouveau quartier vient de s'ouvrir ! On y va ?",'quartier_non':"Ce quartier s'ouvrira bientôt. Termine d'abord les missions d'ici !",'rejouer':"On rejoue cette mission ? Super idée !",
'gagne_pompon':"Regarde ! C'est Pompon le lapin ! Il veut être ton ami !",'gagne_praline':"Praline le panda veut danser avec toi ! C'est ton nouvel ami !",'gagne_flammeche':"Le petit dragon Flammèche t'adore ! C'est ton nouvel ami !",'gagne_opale':"Opale la petite licorne veut rester avec toi ! C'est ton amie !",
'finale_quartier':"Tu as réussi toutes les missions du quartier ! C'est l'heure du concert !",'finale_totale':"Incroyable ! Tu as réussi toutes les missions de la ville ! Quelle star !"})
L.update(G)
# mots pour l'évaluation
