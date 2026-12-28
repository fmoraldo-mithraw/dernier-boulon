#!/bin/bash
# Fabrique le mod : work/game/mods/dernier_boulon (les sources .ssl des scripts sont dans work/game/scripts_src).
set -e; cd "$(dirname "$0")"; mkdir -p work/shots work/tmp work/persist; ln -sfn work/shots shots
dotnet build -v q -nologo dernier-boulon.csproj
./bin/Debug/net8.0/town "${@:-make}"
# les combinaisons de l'Abri 47, dessinees a partir des fichiers du joueur (douze secondes, puis gardees dans work/combi47 tant que l'outil ne change pas)
if [ "${1:-make}" = make ]; then
 h=$(md5sum < tools/combinaison.py | cut -c1-8); [ -f "work/combi47/$h" ] || { rm -rf work/combi47; python3 tools/combinaison.py work/combi47 && touch "work/combi47/$h"; }
 mkdir -p work/game/mods/dernier_boulon/art/critters; cp work/combi47/*.fr? work/game/mods/dernier_boulon/art/critters/; echo "combinaisons du 47 : $(ls work/combi47 | grep -c nm) fichiers"
 # Blandine court les bras leves dans chaque armure (meme principe)
 h=$(cat tools/bras_leves.py tools/squelettes.json | md5sum | cut -c1-8); [ -f "work/bras_leves/$h" ] || { rm -rf work/bras_leves; python3 tools/bras_leves.py work/bras_leves && touch "work/bras_leves/$h"; }
 cp work/bras_leves/*.fr? work/game/mods/dernier_boulon/art/critters/; echo "armures aux bras leves : $(ls work/bras_leves | grep -c nm) fichiers"
fi
