# Dernier Boulon

Une suite de quêtes pour Fallout 2 (avec RPU 2.4.34), en français et en anglais selon la langue du jeu : 42 cartes, 77 quêtes, quatre compagnons.

- **Première partie, Dernier Boulon** : une vallée au sud de la Fosse, l'Abri 47, un bunker de la Confrérie de l'Acier, une ville de goules et des pillards. À jouer dès le début.
- **Deuxième partie, Dépôtville** : la ville de Fallout 1, devenue une ville de la RNC, et son eau. Pour un personnage de niveau 10 au moins.

Tout le mod est décrit en **texte** (C# et fichiers de dialogue). Les fichiers binaires du jeu
(`.map`, `.int`, `.pro`) sont fabriqués par le code de [SHELTER](https://github.com/fmoraldo-mithraw/SHELTER-Editor) :
on ne les range pas dans git.

Coincé dans une quête ? **[Le wiki des quêtes](wiki/README.md)** : les quêtes, étape par étape, avec une image de chaque personne et de chaque objet à cliquer (aussi [en anglais](wiki/en/README.md)).

## Installer

[Les deux installateurs](https://github.com/fmoraldo-mithraw/dernier-boulon/releases/tag/alpha-2) trouvent Fallout 2, vérifient que le
[Restoration Project](https://github.com/BGforgeNet/Fallout2_Restoration_Project) (RPU 2.4.34, qui apporte sfall) est là, proposent de le télécharger s'il manque, puis posent le mod.
Ils ne suppriment rien : l'ancienne version et les réglages modifiés sont gardés dans `_anciens_mods`. Leur interface existe en dix langues.

- **Windows 10 ou 11** : `Dernier-Boulon-alpha-2.exe`.
- **Linux et Steam Deck** : `Dernier-Boulon-alpha-2-linux.run`, qui demande Python 3. `chmod +x`, puis un double clic (fenêtres de zenity ou de kdialog) ou le terminal (`--help` pour les options).
  Fallout 2 y tourne avec Proton ou Wine, qui ne chargent sfall que si on le leur dit : l'installateur propose de faire ce réglage, sinon il faut mettre `WINEDLLOVERRIDES="ddraw=n,b" %command%` dans les options de lancement. Fallout 2 CE ne suffit pas : le mod a besoin de sfall.

### Fabriquer les installateurs

1. Dans WSL : `./installateur/paquet.sh`. Il fabrique le mod **sans** le dessin tiré de Fallout 1 et range tout dans `work/installateur/`.
2. Linux : `./installateur/paquet_linux.sh Dernier-Boulon-alpha-2-linux.run`.
3. Windows : copier `work/installateur/` et `installateur/` dans un dossier de Windows, puis `powershell -ExecutionPolicy Bypass -File compile.ps1 -Paquet <dossier> -Sortie Dernier-Boulon-alpha-2.exe` (compilateur livré avec Windows).
4. Refaire `./build.sh` pour retrouver sa propre version.

## Fabriquer

Sous Linux ou WSL2/Ubuntu : `git`, `cmake`, `gcc-multilib g++-multilib` (le compilateur de scripts est en 32 bits), `dotnet-sdk-8.0`.

```bash
./prepare.sh "/mnt/c/Program Files (x86)/Steam/steamapps/common/Fallout 2"   # une seule fois
./build.sh                                                                  # fabrique le mod
./install.sh "/mnt/c/Program Files (x86)/Steam/steamapps/common/Fallout 2"   # le copie dans le jeu
```

`prepare.sh` ne modifie pas le jeu : il fait des liens vers ses archives dans `work/`.
Pour utiliser une copie de SHELTER déjà présente : `export SHELTER_DIR=/mnt/e/gitroot/SHELTER-Editor-fmo` avant les deux scripts.

## Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `content/` | les dialogues, français et anglais sur la même ligne |
| `src/` | les cartes, les personnages, les quêtes, les scripts et les fins |
| `art/` | plans de ville et étiquettes de la carte du monde, faits par `tools/townmap.py` |
| `stub/` | le peu d'Unity dont SHELTER a besoin pour tourner sans Unity |
| `test/` | `verifie.py` relit les dialogues sans le jeu ; `parties/` : des parties jouées toutes seules dans Fallout 2 CE |

Aucun fichier de Fallout 2 n'est dans le dépôt. Le mod fabriqué (`work/`) contient des listes tirées du jeu : ne le mets pas dans un dépôt public. L'installateur, qui le contient, non plus.

## Remerciements

L'armure des Rangers de la RNC utilise les dessins de **Goat_Boy11**, avec son accord : [Fallout Et Tu - Tycho as an NCR Ranger](https://www.nexusmods.com/fallout2/mods/161), faits à l'origine pour **Fallout Yesterday** (PJ et son équipe), et [Desert Rangers of Sonora](https://www.nma-fallout.com/threads/f-i-s-s-i-o-n-fallout-sonora-mods.223302/). Le modèle de l'armure vient de Fallout: New Vegas (Obsidian, Bethesda). Le fichier [thanks to Goat_Boy11.txt](thanks%20to%20Goat_Boy11.txt), livré avec le mod, le dit aussi. Pour fabriquer le mod, dépaqueter les deux dans `../rangers/tycho` et `../rangers/sonora`.
