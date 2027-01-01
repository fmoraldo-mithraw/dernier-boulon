# Dernier Boulon : conventions du projet

*Working conventions for Last Bolt, a Fallout 2 mod. They are written for the AI assistant (Claude) used for the code, the texts and the art. Direction, decisions, proofreading and playtesting: Fabien.*

Conventions de travail du mod, à l'usage de l'assistant IA (Claude) employé pour le code, les textes et les dessins. Direction, choix, relecture et essais en jeu : Fabien. Les échanges se font en français ; le mod est bilingue, et tout texte ajouté l'est en français **et** en anglais.

Le détail est dans `notes/`, une fiche par sujet : **la lire avant d'y toucher**, elle garde les décisions déjà prises et leurs raisons.

| Avant de... | Lire |
|---|---|
| dessiner ou changer un lieu, un meuble, un panneau, une sortie, la voiture | [notes/decors.md](notes/decors.md) |
| poser, habiller, déplacer ou faire apparaître quelqu'un | [notes/personnages.md](notes/personnages.md) |
| toucher à un combat, une bande, une arme, une tourelle | [notes/combats.md](notes/combats.md) |
| faire un dessin (décor, objet, personnage, enseigne, plan) | [notes/dessins.md](notes/dessins.md) |
| écrire une réplique | [notes/ecriture.md](notes/ecriture.md) |
| écrire ou changer une quête, une récompense, un jet | [notes/quetes.md](notes/quetes.md) |
| toucher à la première partie (abri, bunker, Kermesse, 47-B) | [notes/histoire-1.md](notes/histoire-1.md) |
| toucher à la suite (Dépôtville, La Soif, chasse, Veilleur, Docteur) | [notes/histoire-2.md](notes/histoire-2.md) |
| écrire un script, ajouter un objet, une carte, une variable, chercher un plantage | [notes/moteur.md](notes/moteur.md) |
| fabriquer, essayer, installer, publier, tenir le wiki | [notes/outils.md](notes/outils.md) |

Une décision nouvelle va dans la fiche de son sujet. Cette page ne garde que ce qui sert à chaque fois.

## Exigences de qualité
- **Tout est contrôlé en jeu avant d'être présenté** : chaque image vue de près, toits compris, puis des captures de chaque zone changée. Une étape sautée est signalée, jamais donnée pour vérifiée. La liste complète est dans `notes/outils.md` (« Revue complète »).
- **Les retours de jeu passent en premier** : ils sont pris en compte dans la passe en cours.
- **Essais proportionnés** : on rejoue les parties que le changement touche, pas toutes.
- **Des lieux crédibles** : perspective du jeu, volume, usure, échelle d'un personnage (60 pixels).
- **Des lieux habités** : chacun a une histoire, chacun est à son poste et regarde ce qu'il fait, personne d'important n'est caché derrière un mur, ce qu'un dialogue montre existe sur la carte.
- **Des quêtes qui font voyager**, avec un vrai obstacle cohérent et plusieurs issues. Le jeu ne se dévoile pas (jamais la solution au Pip-Boy), et le Discours n'est jamais la voie la plus facile.
- **Des choix qui comptent** : leurs conséquences se voient tout de suite ; un délai qui a un prix est large.
- **Un défaut qui revient devient un contrôle automatique** : une ligne `!!!` de la fabrication, une commande `town`, ou un essai sans le jeu.

## Ton
Humour noir et sec, des gens poussés par leur intérêt, jamais de leçon de morale. Le comique vient du sérieux des gens. La suite (Dépôtville) est **moins absurde**. Tout colle à Fallout 2, Californie du Nord, 2241. Le narrateur tutoie. Du français suivi, jamais télégraphique. Les actions décrites vont entre astérisques, les actions du joueur entre crochets.

## Le code en une minute
- `content/NN_nom.txt` : les dialogues, lus par `src/Dsl.cs`. `postes.txt` : la place de chacun et de chaque décor ajouté. `appels.txt`, `reputation.txt`, `chaleur.txt`, `noms_decors.txt` : de même, à la racine.
- `src/Make.cs` : point d'entrée (`All`), cartes, carte du monde, Pip-Boy. Le reste de la classe `Make` est rangé par sujet : `Texts` (français et anglais), `Items` (objets, Iris), `Talk` (comportements `Acts`, listes de ceux qui parlent), `Crowds` puis `Late` (foules et scripts, **dans l'ordre de leurs numéros**), `Things`, `Station`, `Bottom` (47-B), `Begun` (ce qu'une partie commencée reçoit), `Checks` (ce que la fabrication mesure), `MapScripts`, `Story` (holodisques, fins), `Folk` (qui est posé où).
- `src/Presence.cs` : **qui est où**. Quelqu'un qu'on peut rencontrer à plusieurs endroits y a une ligne par endroit, et nulle part ailleurs.
- Une histoire ou un système par fichier : `Soif`, `Hunt`, `Watch`, `Doctor`, `Siege`, `Fair`, `Trials` (bandes), `Khans`, `Courage` (comportements de combat), `Mates` (compagnons), `Echo` (suites différées), `Fame` (réputation), `Journal` (étapes du Pip-Boy).

## Règles à ne pas enfreindre
- Ne pas changer l'ordre d'une liste enregistrée (scripts, objets, cartes, comportements, dessins) ni réutiliser une GVAR : les sauvegardes en dépendent. **Tout ajout va à la fin.**
- Ne pas créer de prototype de personnage, ni donner à un figurant celui d'un compagnon du jeu.
- Ne rien ajouter à une carte ancienne sans prévoir aussi les parties déjà commencées.
- Ne pas écrire d'action de combat dans `critter_p_proc` : il ne tourne pas pendant un combat.
- Ne pas mettre dans git un dessin tiré d'un jeu ou d'un autre mod, ni l'image du casque.
- Faire les essais sur une copie, jamais sur le jeu installé ni sur de vraies sauvegardes. N'installer que si le jeu est fermé.
- Ne rien publier sans l'accord de Fabien.

## Les commandes de tous les jours
| Commande | Effet |
|---|---|
| `./build.sh` | fabrique tout. Lire les `!!!` |
| `./build.sh ssl` | sans le jeu : écrit et compile tous les scripts |
| `python3 test/verifie.py` | sans le jeu : relit tous les dialogues et joue au hasard |
| `python3 test/savoir.py` | sans le jeu : le joueur cite-t-il ce qu'il ne sait pas ? |
| `python3 test/presence.py` | sans le jeu : quelqu'un est-il à deux endroits à la fois ? |
| `python3 test/enchaine.py --neuf` | sans le jeu : les fiches à relire après un nouveau dialogue |
| `python3 wiki/outils/wiki.py` | le wiki, et les citations périmées |
| `town shot`, `town vignettes`, `town enfouis`, `town ecart` | regarder une carte, et ce que les murs cachent |
| `test/bench.sh` puis `test/ensemble.sh -j 4 partie ...` | jouer des parties d'essai |
