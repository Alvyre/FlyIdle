# FlyIdle 0.1.0 (prototype)

[English version](README.md)

Addon pour WoW Forever (interface 16001) actif pendant les vols taxi : une scène de théâtre de papier
montre le temps restant, et un mini-jeu de course fait patienter.

## Installation

Copie le dossier `FlyIdle` dans `Interface/AddOns/` du client. Le dossier `tools/`
ne sert pas au jeu : tu peux le laisser ou l'enlever.

## Commandes

| Commande | Effet |
|---|---|
| `/flyidle test [scène]` | faux vol de 75 s. Scènes : `hemet`, `leeroy`, `hogger`, `candle`, `murloc`, `sheep`, `peon`, `gnome`, `tauren`, `leg`, `dwarf`, `mage`, plus les 22 scènes de zone listées plus bas |
| `/flyidle stop` | arrête le faux vol |
| `/flyidle jeu` | ouvre ou ferme le mini-jeu (`game`, `spiel` et `juego` marchent aussi) |
| `/flyidle debug` | affiche dans le chat l'estimation et le temps réel de chaque vol |
| `/flyidle config` | ouvre les options (aussi : clic droit sur le bouton de la minimap, ou Échap > Options > AddOns) |
| `/flyidle unlock` / `lock` | déverrouille les fenêtres pour les déplacer, puis les reverrouille |
| `/flyidle reset` | remet les fenêtres à leur place d'origine |

Dans le jeu : Espace ou Haut pour sauter (relâche tôt pour un petit saut), Bas pour te baisser
sous les chauves-souris, Échap pour fermer. Un clic dans le terrain saute aussi.

## Fichiers

- `Locale.lua` : textes en anglais, français, allemand et espagnol (langue du client, repli sur l'anglais).
- `Core.lua` : base sauvegardée `FlyIdleDB`, événements, `/flyidle`.
- `Flight.lua` : détection du vol, chrono, estimation et apprentissage des durées.
- `Anim.lua` : la fenêtre de vol en théâtre de papier.
- `Options.lua` : page d'options, bouton de la minimap, intégration au mode Édition.
- `Social.lua` : records partagés avec la guilde et les amis, et classement.
- `Game.lua` : le mini-jeu "Raptor Run". Son décor suit la zone de destination (forêt, désert, neige, jungle, peste), avec des obstacles propres à chaque décor. Sprites et décors : `tools/game_sprites.py`.
- `Media/*.tga` : figurines en 128x128, dessinées par les scripts de `tools/` : `duo2.py` et `duo3.py` (paysan, voleur de bougie, mouton, mage et ses sorts, jambe), `kodo2.py`, et `characters_v2.py` pour les figurines redessinées d'après les modèles du jeu (Hemet, raptor, Lardeur, kobold, murloc aux jambes resserrées, Nat Pagle, dragonnet, sanglier, gobelin, réprouvé, tauren, gnome, péon, grunt, nain, ours, loup, Leeroy). `zones_a.py` et `zones_b.py` dessinent les 26 figurines des scènes de zone. `cutout.py` transforme une image quelconque en figurine de papier, et `plank.py` dessine la planche en bois.

## Scènes

À chaque vol, FlyIdle tire une scène. Si ta destination est dans les zones d'un duo (Hogger pour Elwynn, le kodo pour Mulgore...), ce duo a 2 chances sur 3 de sortir. Sinon le tirage se fait parmi toutes les scènes, sans répéter la précédente. La scène du mage est à part : il avance avec le vol et abat un mob tous les 2 à 4 sorts.

Scènes de zone (clé pour `/flyidle test`) :

| Zone | Scène | Clé |
|---|---|---|
| Bois de la Pénombre | Recousu poursuit un garde | `stitches` |
| Les Carmines | Gueule-de-panse charge un garde | `bellygrub` |
| Marche de l'Ouest | un voleur défias file avec son sac de cuivre | `defias` |
| Les Paluns | un crocilisque poursuit un nain | `croco` |
| Contreforts de Hautebrande | un grunt de Moulin-de-Tarren poursuit un garde d'Austrivage | `tarren` |
| Montagnes d'Alterac | un yéti poursuit un ogre | `yeti` |
| Les Hinterlands | un griffon fond sur un troll | `gryphon` |
| Terres ingrates | un trogg poursuit un nain | `trogg` |
| Terres foudroyées | un infernal de la Légion poursuit un garde | `infernal` |
| Strangleronce | Mandokir sur son raptor (Zul'Gurub) | `mandokir` |
| Maleterres de l'Ouest et de l'Est | deux goules poursuivent un paysan | `ghoul` |
| Tarides | Mankrik demande si quelqu'un a vu sa femme | `mankrik` |
| Mille Pointes | course du Mirage, gnome contre gobelin | `race` |
| Cratère d'Un'Goro | un diablosaure chasse Hemet | `devilsaur` |
| Orneval | une sentinelle poursuit un péon bûcheron | `sentinel` |
| Les Serres-Rocheuses | un déchiqueteur de la KapitalRisk poursuit un druide | `shredder` |
| Féralas | un ogre Gordunni poursuit un druide | `gordunni` |
| Silithus | un silithide poursuit un druide | `silithid` |
| Gangrebois | un satyre poursuit un furbolg | `satyr` |
| Berceau-de-l'Hiver | un sabre-de-givre poursuit un gobelin de Long-Guet | `frostsaber` |
| Teldrassil, Darnassus | deux araignées poursuivent un elfe | `spiders` |
| Orgrimmar | un client furieux de l'hôtel des ventes poursuit un gobelin | `auction` |

## Options et fenêtres

- Les fenêtres sont verrouillées par défaut. Ouvre le mode Édition du jeu : la scène de vol et le mini-jeu s'y affichent en bleu et se déplacent à la souris. Sans mode Édition, `/flyidle unlock` puis `/flyidle lock`.
- Bouton de la minimap : clic gauche pour le mini-jeu, clic droit pour les options, glisser pour le déplacer autour de la minimap.
- Scènes de vol : mélange (2 sur 3 liées à la destination), toujours liées à la destination quand une scène existe, ou aléatoires.
- Coureur : automatique (tauren si ton personnage est tauren), raptor ou tauren. Avec le tauren, le jeu devient « Tauren Run ».
- Raptor Run : cycle jour et nuit, et changement de région tous les 400 points (décor et obstacles en fondu). Les deux se coupent dans les options.

La barre sous la planche reprend la barre d'incantation du jeu (textures du client lues à l'exécution, rien n'est copié dans l'addon). Quand la durée du vol est inconnue, elle reste grise et affiche le temps de vol écoulé.

Les vols lancés par un dialogue, sans carte des vols (le druide de Havre-de-Nuit vers Rut'theran ou les Pitons-du-Tonnerre), sont reconnus par leur zone de départ.

## Classement

Le bouton « Classement » de la fenêtre du mini-jeu affiche les records, avec trois onglets : Tous, Guilde et Amis. Ton record est surligné. Si tu n'es pas dans les 8 premiers, la dernière ligne montre ton rang. La lettre G marque un membre de la guilde, A un ami. Un joueur peut porter les deux.

- À la connexion, FlyIdle envoie ton record à la guilde et demande ceux de la guilde et de tes amis en ligne (liste d'amis et Battle.net). Seuls les joueurs qui ont FlyIdle répondent.
- À chaque nouveau record, FlyIdle l'envoie à la guilde et aux amis qui ont l'addon.
- Un ami qui est aussi dans ta guilde reçoit tout par le canal de guilde : pas de chuchotement en double.
- Un message d'un joueur qui n'est ni dans ta guilde ni dans tes amis est ignoré. Rien ne part en instance, et les envois passent par une file à un message par seconde.
- Les records reçus sont gardés 60 jours (500 joueurs au plus).
- Deux cases dans les options coupent le partage avec la guilde ou avec les amis.

## Licence et crédits

FlyIdle est distribué sous GNU GPL v3 ou ultérieure (fichier `LICENSE`).

`Flight.lua` reprend la logique d'estimation et de détection de Frequent Flyer 1.5
(Copyright (c) 2026 ForeverAppalachia, licence MIT). La licence d'origine est dans
`LICENSE-FrequentFlyer.txt` et doit rester avec l'addon.

`DefaultTimes.lua` contient les durées de vol de l'addon InFlight (table Classic Era et corrections
Forever), et `Flight.lua` reprend son calcul du perk « Frequent Flier » (vols 20 % plus rapides).
InFlight : Copyright (c) 2009-2024 TotalPackage, 2022 Deranjata, 2025-2026 LudiusMaximus, licence MIT,
texte dans `LICENSE-InFlight.txt`. `tools/times.py` régénère `DefaultTimes.lua` depuis le `Defaults.lua` d'InFlight.

`Social.lua` reprend en le simplifiant le module `Comm.lua` d'UsedIn (même auteur, GPL v3) : amis en ligne
et Battle.net, roster de guilde, noms « Nom-Royaume » normalisés, distinction guilde/ami.

## À vérifier en jeu

1. L'icône `INV_Misc_Map_01` (drapeau d'arrivée) existe dans le client Forever. Un carré vert = texture absente.
2. `SetRotation` sur les figurines et `SetClipsChildren` sur la scène et le terrain.
3. L'estimation : la table d'InFlight couvre 882 trajets Classic Era. Un trajet absent (nouveau point
   de vol Forever) part de la distance au premier vol, puis FlyIdle le connaît.
4. La capture clavier : pendant le jeu, les touches hors Espace/Haut/Bas/Échap doivent continuer
   à marcher (chat, sorts, carte).
5. Le perk Frequent Flier : avec `/flyidle debug`, l'estimation d'un personnage qui l'a doit être 20 % plus courte.
6. Les identifiants de zones (uiMapID) des duos dans `Anim.lua` : `/dump C_Map.GetBestMapForUnit("player")` dans chaque zone.
7. Le classement : avec un ami et un membre de la guilde qui ont FlyIdle, chacun doit voir le record de l'autre dans le bon onglet après un `/reload` (compter 15 secondes).
