#!/bin/bash
# Le dossier data du jeu de Fabien passe devant les mods : joue une partie avec ses fichiers par-dessus ceux du mod. "ancien" prend le mod installe au lieu de la fabrication.
cd "$(dirname "$0")/.."; GAME="$(cat work/installe/jeu.txt)"; B=test/bench; bash test/bench.sh > /dev/null
cp -r $B/data/proto /dev/null 2>/dev/null; P=$(mktemp -d); mkdir -p $P/proto; cp -r $B/base/proto/. $P/proto/ 2>/dev/null
if [ "$1" = ancien ]; then S="$GAME/mods/dernier_boulon"; cp -r "$S/scripts/." $B/data/scripts/; cp -r "$S/maps/." $B/data/maps/; cp -r "$S/text/." $B/data/text/; else S=work/game/mods/dernier_boulon; fi
cp -r "$S/proto/." $P/proto/; cp "$GAME/data/proto/critters/"*.{pro,lst} $P/proto/critters/; chmod -R u+w $P; cp -r "$GAME/data/text/." $B/data/text/
rm -rf $B/data/proto; cp -r $P/proto $B/data/proto; python3 tools/mkdat.py $B/data $B/patch000.dat proto; rm -rf $P
bash test/ensemble.sh -j 1 entrees; cp test/parties/entrees.out test/parties/entrees_${1:-neuf}.out
