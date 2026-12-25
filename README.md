# Dernier Boulon

Un arc de quêtes pour Fallout 2 (avec RPU 2.4.34), en français et en anglais selon la langue du jeu.
Onze cartes au sud de la Fosse, 36 quêtes au Pip-Boy, une compagne (Iris), l'Abri 47, un bunker de la Confrérie de l'Acier et une ville de goules.

Tout le mod est décrit en **texte** (C# et fichiers de dialogue). Les fichiers binaires du jeu
(`.map`, `.int`, `.pro`) sont fabriqués par le code de [SHELTER](https://github.com/fmoraldo-mithraw/SHELTER-Editor) :
on ne les range pas dans git.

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

Aucun fichier de Fallout 2 n'est dans le dépôt. Le mod fabriqué (`work/`) contient des listes tirées du jeu : ne le mets pas dans un dépôt public.
