# K-Pop Academy : Les Gardiennes des Lettres — documentation permanente

Version 1.5.0 (29/12/2026). À lire en entier avant toute modification.

## 1. Objectifs
Jeu web éducatif en français pour des enfants dès 5 ans non lecteurs, jouable en autonomie sur tablette Android (Chrome), de l'alphabet à la lecture autonome. Le parent pilote tout depuis un téléphone Android.
Le cahier des charges complet du parent est dans la conversation d'origine ; sa structure est reprise en section 9 (feuille de route). Ne jamais réduire le périmètre sans le dire.

## 2. Décisions à conserver
- **Univers et héroïnes originaux** (Soline, Naïa, Luna, le monstre Bidouille, Filou, Plume). Les personnages, musiques et visuels d'œuvres existantes ne sont ni dessinés ni intégrés. Le parent importe ses propres fichiers audio localement (jamais publiés).
- Aucun compte, publicité, achat, traceur, caméra ni micro. Aucun appel réseau pendant le jeu.
- Aucune perte, aucun classement, aucune comparaison entre les enfants, aucun hasard payant.
- Tout est compris à l'oral : chaque écran a une consigne (`s.annonce`) répétable avec le haut-parleur.

## 3. Architecture (`game/`, JavaScript sans dépendance ni compilation)
| Fichier | Rôle |
|---|---|
| js/contenu.js | contenus pédagogiques, mondes, objets, prix, version, historique |
| js/missions.js | quartiers, missions 13 à 60 (thème + histoire), thèmes, mots secrets |
| js/moteur.js | maîtrise, répétition espacée, pièges, plan de mission, conseils |
| js/sauvegarde.js | IndexedDB + miroir, intégrité, copies datées, migrations, export/import |
| js/son.js | voix, bruitages, musique, baisse automatique pendant la voix |
| js/art-heroines.js, art-amis.js | poupées paramétrables, compagnons, 26 objets, meubles (SVG) |
| js/scene.js | mise à l'échelle, transitions, particules, guide, glisser-déposer |
| js/jeux.js | les 10 mini-jeux (`KPA.jeux.x = async c => …`) |
| js/action.js | jeux d'action, pouvoir, portes, grand défi, ordre de déblocage (`KPA.DEBLOQUE`) et rythme des missions (`KPA.rythme`) |
| js/bebes.js | œuf magique, bébés, nid |
| js/duo.js | mode à deux : jeux coopératifs, scène, grand concert |
| js/ecrans.js | accueil, profils, histoire, découverte, cartes, mission, coffre, album |
| js/loge-concert.js | loge et concerts |
| js/parent.js | espace parent |
| audio/commun.mp3, voix-soline.mp3, voix-naia.mp3, voix-luna.mp3 + js/voix-index.js | clips concaténés et leur position ; `KPA.Son.parler(h)` choisit la voix |
| sw.js, manifest.webmanifest | installation et hors connexion (sw.js est généré) |

Quitter une scène suspend toutes ses promesses : utiliser `s.dire`, `s.attendre`, `s.un`, jamais `setTimeout` pour enchaîner.
Changer de thème : remplacer `KPA.heroine`, `KPA.AMIS`, `img/` et `contenu.js`. Les profils (notions apprises) n'en dépendent pas.
Ajouter une discipline (chiffres…) : nouveaux types de notions `type:valeur` dans `profil.notions`, le moteur est générique.

**Chauffe et batterie** : aucune animation infinie au repos. Gestes brefs `.vie` et `.clin` donnés par scene.js, `.flotte` et `.gros` s'arrêtent seuls, particules à 30 images/s, veille après 75 s sans toucher (sauf `s.occupe`). Mesurer avec `tools/chauffe.py`.

**Ajouter des missions** : compléter `KPA.QUARTIERS` par bloc de 12 (décor `img/<id>.webp`, compagnon dans art-amis.js, phrases `quartier_<id>` et `gagne_<ami>`), adapter le contrôle `_q==48` de voix_textes.py, puis gen_voix.py, pack_voix.py, gen_sw.py. Une mission rejouée ne donne que des cristaux. Les récompenses de missions déjà faites, ajoutées après coup, sont offertes au chargement (main.js). Après la dernière mission, les thèmes tournent sans fin.

**Contre les réponses au hasard (ne pas défaire)** : les réponses restent inactives jusqu'à ce que la lettre ait été dite une fois ; après une erreur, pause d'écoute (`KPA.ecoute`, plus longue si les touchers sont rapides), réponses mélangées (`KPA.melanger`), **aucune mauvaise réponse n'est retirée** ; 2e erreur : la réponse est montrée puis à retrouver de mémoire ; 3e : elle brille. Premier coup = 3 cristaux et chaleur pour l'œuf, sinon 1 cristal et fête discrète. Mesure : `hasard.py URL` (1.3.0 : 23 cristaux au hasard contre 50 en réfléchissant ; 1.4.0 : 5 contre 44). Les touchers rapides et faux sont comptés dans `jours[j].pif`.

**Règles de plaisir de jeu** : une seule nouveauté par mission, annoncée par `annonceJeu` ; `profil.intro` garde ce qui a été présenté (une ancienne partie reçoit donc les nouveautés une par une). Action et apprentissage alternés, jeux les moins récents d'abord, grand défi toutes les 6 missions. On ne perd jamais. Tout nouveau jeu d'action doit : utiliser `cible`/`note` pour nourrir le moteur, `boucle` (40 images/s, arrêt automatique), fournir `s.essai` pour le robot et `c.aider`. Le pouvoir compte comme une aide. Vérifier avec `jeux_shot.py L H`.

**Mode à deux** : `KPA.duo=[profil1,profil2]` tant qu'il dure (remis à null par accueil, profils et carte) ; sauvegarde et temps de jeu comptés pour les deux. Jamais de score individuel affiché. Une seule consigne vocale à la fois, dite par l'héroïne de l'enfant concernée. Chacune travaille ses propres lettres. Sans deuxième profil, une invitée (`p.invite`) joue sans être enregistrée. État commun : `etat.duo` (e = éléments installés 0 à 5, n = concerts donnés). Objets `duo:n` = cadeaux du n-ième concert. Vérifier avec `duo_test.py L H`. Tablettes séparées : demanderait une synchronisation, non faite.

## 4. Règles pédagogiques
- Appuis : ressources Éduscol (correspondances graphèmes-phonèmes, régularité d'abord, consonnes prolongeables d'abord ; trois écritures en fin de GS ; les occlusives ne sont pas isolées à l'oral en GS).
- Ordre : A O I M L U S E R F N P T V D J C B G Z H K Q Y X W. Il permet MA, LI, SO dès les premières semaines.
- Notions séparées : `nom` (nom → capitale), `min` (capitale ↔ minuscule), `son` (son → lettre), `trace`.
- Un son n'est proposé qu'une fois la lettre reconnue. Retour du parent : les consonnes isolées de synthèse étaient mauvaises. Un son = trois syllabes naturelles (« ma, mo, mi ») + le mot, et la question « Quelle lettre entends-tu au début ? ». Ne pas réintroduire de consonne isolée de synthèse. Le son de E est reporté.
- Rythme : consigne, 0,3 s, lettre lente, 0,7 s, lettre répétée (`KPA.Son.deplier`).
- Niveaux 0 à 7, révisions à 8 min, 20 h, 3 j, 7 j, 21 j, 45 j. « Maîtrisé » = niveau 4 et réussites sans aide sur au moins deux jours. Aide ou erreur : la notion revient plus tôt.
- Nouveautés par mission : 0 à 3 selon les fragilités. Lettres proches (b/d, m/n…) écartées au début, travaillées ensuite.
- Memory et temps de réponse ne comptent jamais comme preuve de maîtrise.

## 5. Règles de sauvegarde
- Clés : `etat` (réglages, PIN haché, liste) et `profil:ID` (une par enfant). Paquet `{schema, version, date, json, h}`.
- Une copie par jour (7 gardées), copies de secours avant import, restauration et réinitialisation.
- Pour changer le format : augmenter `SCHEMA` et ajouter `MIGRATIONS[n]`. Ne jamais supprimer une migration ni renommer une clé.
- Les sauvegardes sont **locales à l'appareil et à l'adresse du jeu**. Pas de synchronisation dans cette version.

## 6. Ressources
- Décors, îles, puzzles, icônes : `tools/decors.js` → `gen_decors.py`, `gen_icone.py`.
- Musiques (6) et bruitages (14) originaux : `tools/gen_musique.py`.
- Voix des héroïnes : `tools/voix_textes.py` → `gen_voix.py 0 1` (Supertonic 3 via sherpa-onnx, voix 1 Soline, 0 Naïa, 3 Luna ; relecture automatique par Whisper) → `pack_voix.py`. Choix du parent : style de la voix 1, une voix par héroïne.
- Lettre E : écrire « heu » dans les textes (« eu » est lu « u »).
- Ordre : `gen_voix.py`, `gen_lettres.py`, `gen_syllabes.py soline naia luna`, `pack_voix.py`. (`gen_audio.py` ne sert plus que pour l'historique.)
- Chaque phrase nouvelle doit être enregistrée pour les trois héroïnes.
- Polices Andika et Fredoka (OFL).
- Après toute modification de `game/` : `python3 tools/gen_sw.py`.

## 7. Non-régression (avant chaque livraison)
Servir `game/` sur le port 8123 puis :
- `robot.py L H N DEPART` : joue N missions à partir de DEPART+1.
- `robot.py 1280 800 13` : crée un profil, passe la découverte et joue 13 missions avec erreurs volontaires.
- `tests.py` : voix, moteur, achats, sauvegardes, hors connexion, export/import, PIN, musiques, concert.
- `resolutions.py` : débordements et chevauchements à 8 tailles.
Puis : augmenter `KPA.VERSION`, compléter `KPA.HISTORIQUE`, relancer `gen_sw.py`, tester une ancienne sauvegarde.

## 8. Limites connues
- Testé dans Chromium (tailles et processeur ralenti simulés), pas sur une vraie tablette.
- Voix de synthèse : les sons isolés sont à valider à l'oreille par le parent.
- Version hébergée sur Claude : ni hors connexion ni installation PWA complète. Elles demandent l'hébergement du dossier `game/`.
- Mode portrait jouable mais moins confortable.

## 9. Feuille de route
| Version | Contenu |
|---|---|
| À venir | Enregistreur de voix parental, posters de la loge importés localement (proposés, à confirmer), Grand Concert des Deux Sœurs (objectif commun, activités à deux), retours d'usage, objets mystères, roue des lettres |
| 1.3 | Monde 2 (forêt) : syllabes MA LI SO, machine à syllabes, pouvoir des syllabes, karaoké, conscience phonologique (rimes, syllabes orales) |
| 1.4 | Monde 3 (château) : premiers mots, bon dessin, lettre disparue, mots mélangés ; cursive progressive |
| 1.5 | Mondes 4 et 5 : sons complexes (ou, on, an, ch, oi…), recette magique, sauvetage des animaux, évolution des compagnons |
| 1.6 | Mondes 6 et 7 : mots longs, lettres muettes, train des mots, phrases |
| 1.7 | Mondes 8 à 10 : compréhension, histoires à choix, petits livres, grande scène |
| Plus tard | synchronisation privée entre appareils et suivi depuis le téléphone, autres thèmes, chiffres, calcul, anglais |

## 10. Hébergement
GitHub Pages : dépôt `helesgars/helesgars_kpop_academy`, branche `main`, racine. Le contenu de `game/` est à la racine du dépôt ; `tools/` et `docs/` sont dans `projet/`. Adresse : https://helesgars.github.io/helesgars_kpop_academy/ (ne pas renommer le dépôt). Mise à jour : copier `game/` à la racine, valider, pousser.
Le dossier `game/` est un site statique : n'importe quel serveur HTTPS convient.
Serveur personnel (VMware ou Proxmox) : conteneur Debian, `apt install nginx`, copier `game/` dans `/var/www/kpop`, déclarer le site et ajouter un certificat (Let's Encrypt). HTTPS est indispensable pour l'installation et le hors connexion.
Avant de changer d'adresse : exporter les sauvegardes dans l'espace parent, puis les importer à la nouvelle adresse.

## 11. Historique
- **1.5.0** (29/12/2026) : mode à deux (4 jeux coopératifs, scène à préparer, Grand Concert des Deux Sœurs, 3 cadeaux communs).
- **1.4.0** (29/12/2026) : règle « écouter avant de toucher », œuf magique, 24 bébés et nid, temps de jeu par session. Motif : les enfants tapaient au hasard jusqu'à trouver.
- **1.3.0** (29/12/2026) : 7 jeux d'action, pouvoirs, portes, grand défi (Coquillon), missions raccourcies à 5 étapes. Motif : les enfants se lassaient après les premières missions.
- **1.2.1** (29/12/2026) : logo de l'application (`gen_icone.py`). Pour changer l'icône d'une appli installée, changer aussi le nom du fichier.
- **1.2.0** (25/12/2026) : quartiers 2 à 5 (missions 13 à 60), objets mystères, mot secret, 25 récompenses, missions à rejouer.
- **1.1.1** (25/12/2026) : consignes de lettres lentes et répétées, sons par syllabes, animations à la demande et mise en veille (chauffe).
- **1.1.0** (25/12/2026) : voix naturelles, une par héroïne.
- **1.0.0** (24/12/2026) : première version jouable.
