# L'éclairage HD-2D

Lumières, ombres, halos et flou par-dessus le jeu d'origine. Le jeu dessine sa carte comme d'habitude ; un sfall 4.4.8 modifié note à quoi appartient chaque pixel et où il se trouve, puis la carte graphique (DirectX 9) refait l'éclairage. L'interface, les textes, les clics et les sauvegardes ne changent pas.

- **F11** : allumer ou éteindre. **Ctrl + F11** : couper ou remettre le flou (gardé d'une partie à l'autre).
- Réglages : `hd2d.ini`, à côté du jeu (écrit par `installe.py`, avec ses explications).
- Poser : `python3 hd2d/installe.py DOSSIER_DU_JEU` (`install.sh` le fait). Enlever : `--enleve` remet le `ddraw.dll` et les réglages d'avant, gardés dans `_anciens_mods`.
- L'affichage passe du patch haute résolution (`GRAPHICS_MODE=2`) à sfall (`Mode=6`, plein écran sans bordure). La vue garde sa taille : 2560 x 1440 avec `SCALE_2X` devient 1280 x 720 agrandi deux fois.

- Les deux installateurs publics le proposent aussi, décoché : une case sous Windows (`/hd2d`, `/sans-hd2d` sans fenêtre), une ligne du menu sous Linux (`--hd2d`, `--no-hd2d`). Une mise à jour le garde s'il est posé, enlever le mod l'enlève. La logique est dans `installe.py`, que l'installateur Linux embarque, et recopiée en C# dans la classe `Hd` d'`Installateur.cs` : changer les deux.
- Une fenêtre reste une fenêtre (`Mode=5`) ; sinon plein écran. Une vue qui n'a pas la forme de l'écran est remplacée par une qui l'a (960 x 540 sur un écran 1920 x 1080), sinon l'image serait étirée.

## Les fichiers
- `ddraw.dll` : la version compilée. sfall est sous licence GPL v3, donc la source de nos changements l'accompagne : `source/`.
- `source/` : `HD2D.cpp` (accroches, touches, essais), `HD2DLight.inl` (lampes, obstacles, passes), `hd2d.hlsl` (shaders), `sfall.patch` (les quelques lignes changées dans sfall).
- `fabrication/` : pour refaire le `ddraw.dll`. `essais/` : pour le jouer sans fenêtre.

## Refabriquer
L'atelier est `E:\hd2d-essai` (les scripts ont ce chemin) :
1. `git clone https://github.com/sfall-team/sfall.git sfall`, version `v4.4.8`, puis `git apply --ignore-whitespace sfall.patch`.
2. `HD2D.cpp`, `HD2D.h`, `HD2DLight.inl` dans `sfall/sfall/Modules/`, `hd2d.hlsl` dans `sfall/sfall/HLSL/HD2D/`. `compile.sh`, `d3dx9.h`, `essai.targets` dans `compat/`.
3. `bash shaders.sh` puis `bash fab.sh` : Visual Studio et le kit Windows suffisent, pas de SDK DirectX. Le résultat est dans `sortie/`. Le recopier ici, avec la source.

Compiler sans SSE2 (`essai.targets`) : sinon sfall plante dès qu'il prépare les scripts globaux.

## Essayer
`essai.sh nom partie controle photos "ms:geste"` lance une copie du jeu (`essai_jeu`) qui charge une vraie sauvegarde, se photographie et se ferme. Aucune fenêtre, ni souris ni clavier pris : on peut jouer à côté. Variables : `CARTE`, `CASE` (`y * 200 + 199 - x`, avec les x,y de `town at`), `ETAGE`, `DLL` (une autre version, pour comparer avant et après), `BETE` (prototype qui refait un geste, 1 pour le joueur), `BETEARME`, `GESTE` (1 marcher, 2 courir, 45 tirer, 46 rafale : les six directions à la suite, une photo `300 + direction` par tir), `SEUL` (cacher les autres), `ENNEMI` et `PRES` (qui attaque, et à quelle distance), `GLISSE` (pousser la vue pendant les animations, comme la souris au bord de l'écran), `BRUT` (sans conversion en PNG), `HEURE`, `ACTIF`, `FIN`, `FLOU`, `COMBAT` (arme du joueur), `SUITE` (une arme par tour), `MAX` (secondes). Gestes : code DirectInput, 0 allumer ou éteindre, 900 parler au plus proche, 901 couper le flou. `controle` 1 colorie la nature de chaque pixel. Le journal compte les « images sans lumière » : il en faut **zéro**, avec `GLISSE=1` en combat. `RATTRAPER=0` et `CANON=0` redonnent les deux anciens défauts. `canon.py hapowrhj ...` dessine le bout du canon dans les six directions sans lancer le jeu (dessins et `color.pal` dans `torches/`), `GLISSE=2` arrête un combat quand lasers et plasmas sont photographiés en vol (`vol.py`), `six.py` et `film.py` mettent les photos en planche. `gl_hd2d.sh` fabrique le script qui emmène le joueur sur la carte.

## Pièges
- **Touches** : `fo2tweaks`, livré avec le Restoration Project, donne F5, F8 et F9 à la sauvegarde rapide, au chargement rapide et à l'écran de chargement (`[keymap]` de `mods/fo2tweaks.ini`, écrit `NOUVELLE=ANCIENNE`). Seule F11 est libre chez tout le monde.
- **Wine** répond « présent » quand sfall cherche `wrapper\ddraw.dll`, qui n'existe pas, et sfall renonce alors à DirectX 9 : notre `main.cpp` vérifie que le fichier est là. Essai : `essais/wine.sh`.
- Pendant un chargement, le jeu rafraîchit l'écran : ne lire **aucun** dessin à ce moment-là (`reading`, `loading`), sinon il plante dans `obj_insert`, une fois sur trois. Un essai doit dessiner comme une vraie partie, pas attendre la carte.
- La liste des objets repart à zéro à chaque image complète. Quand elle s'accumulait, elle débordait au bazar de la RNC et tout scintillait.
- Le défilement montre une image à moitié faite : `Hold` et le quart de carte non reconnu gardent la précédente.
- Pas de halo autour d'une source invisible : on ne verrait qu'un globe qui flotte.
- **Une ombre striée** vient d'un trou dans le plan des obstacles : le bord en biais d'un meuble sautait des cases, et la lumière passait entre. Chaque colonne est maintenant reliée à la précédente (`Survey`).
- **Le dinosaure du motel** est trop haut (le plan s'arrête à 127) et trop découpé pour être étiré depuis le sol : il est décrit en boules (`python3 tools/dinosaure.py boules`), posées au sol selon le soleil (`Statue`). Marque `.02` de `GlowOf` : pas d'ombre de lui sur lui. Si on change son volume, refaire la liste.
- Une personne est un corps rond pour les ombres, jamais la largeur de son dessin (l'arme tendue faisait une plaque).
- Un comptoir est fait de morceaux de mur : `LowWall` l'éclaire par le dessus.
- Une torche murale touche sa propre flamme : sans la marque `.1` de `GlowOf`, sa tête devient une boule blanche. La flamme part des braises du dessin (couleurs 229 à 254), pas d'une hauteur devinée. Juger sa force sur un mur clair (Abri 15, temple d'Arroyo) autant que dans une grotte.
- Les profondeurs sont négatives dans la moitié haute d'une carte : ne jamais les comparer à 0 (le sol y effaçait les flammes).
- **En combat, le jeu ne repasse pas par la boucle du clavier** pendant le tour des autres, parfois plusieurs secondes, mais la souris au bord de l'écran y pousse toujours la vue. Le rattrapage doit donc se faire juste avant d'afficher (`Hold`), pas seulement dans `EachLoop` : sinon tout l'écran perd sa lumière, sauf le rectangle du personnage animé.
- Un vrai curseur (en combat) découpe l'envoi à l'écran en morceaux : l'écran peut avoir une image de retard sur la carte. On éclaire la carte neuve, et seul le dessin du curseur reste brut (`Arrow`).
- **Le bout du canon** ne se lit que de profil (`GunOf`) : de biais, le pixel brillant le plus en avant est un pied ou une épaule éclairés par le tir.
- L'éclair du canon prend la couleur de l'arme (`FlashColor`, selon le type de dégâts) : avec l'éclair de poudre jaune pour tout le monde, il noyait le rouge du laser et le vert du plasma.
