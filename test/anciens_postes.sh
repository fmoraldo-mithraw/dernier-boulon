#!/bin/bash
# La partie "postes" avec les cartes installees chez Fabien et les nouveaux scripts, puis le banc est remis en etat.
cd "$(dirname "$0")/.."; G="$(cat work/installe/jeu.txt)/mods/dernier_boulon/maps"
for f in "$G"/*.map; do n=$(basename "$f"); [ -f "test/bench/data/maps/$n" ] && cp "$f" "test/bench/data/maps/$n"; done
bash test/ensemble.sh -j 1 postes
for f in work/game/mods/dernier_boulon/maps/*.map; do n=$(basename "$f"); [ -f "test/bench/data/maps/$n" ] && cp "$f" "test/bench/data/maps/$n"; done
