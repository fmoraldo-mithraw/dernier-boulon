#!/bin/bash
# Prepare (ou met a jour) le banc d'essai : Fallout 2 CE modifie, avec le mod. A relancer apres chaque ./build.sh.
# Paquets : cmake g++ xvfb xdotool imagemagick et les bibliotheques X11 de developpement (voir fallout2-ce).
set -e; cd "$(dirname "$0")/.."; B=test/bench; G=work/game; mkdir -p $B
if [ ! -d deps/fallout2-ce ]; then git clone https://github.com/alexbatalov/fallout2-ce deps/fallout2-ce; git -C deps/fallout2-ce checkout -q e97087b; git -C deps/fallout2-ce apply "$PWD/test/fallout2-ce.patch"; fi
[ -x deps/fallout2-ce/build/fallout2-ce ] || { cmake -S deps/fallout2-ce -B deps/fallout2-ce/build -DCMAKE_BUILD_TYPE=RelWithDebInfo; cmake --build deps/fallout2-ce/build -j; }
for q in $(pgrep -x fallout2-ce); do [ "$(readlink /proc/$q/cwd)" = "$PWD/$B" ] && kill -9 $q; done; sleep 0.5;   # le notre seulement : une autre copie du depot peut jouer
 cp deps/fallout2-ce/build/fallout2-ce $B/; for f in master critter; do ln -sfn "$(readlink -f $G/$f.dat)" $B/$f.dat; done
[ -f $B/fallout2.cfg ] || { cp test/fallout2.cfg $B/; cp test/ddraw.ini $B/ddraw.ini; cp test/f2_res.ini $B/f2_res.ini; }
if [ ! -d $B/base ]; then for d in rpu rpu_french rpu_enhanced_worldmap; do [ -f $G/mods/$d.dat ] && python3 tools/undat.py $G/mods/$d.dat $B/base; done; rm -f $B/base/scripts/gl_*.int; fi  # ces scripts globaux de sfall plantent Fallout 2 CE
rm -rf $B/data/proto $B/data/maps/*.SAV; mkdir -p $B/data/SAVEGAME; cp -r $B/base/. $B/data/; cp -r $G/mods/dernier_boulon/. $B/data/; chmod -R u+w $B/data; rm -f $B/data/scripts/gl_bocabi.int $B/data/scripts/gl_bokhan.int $B/data/scripts/gl_bovigi.int; cp $B/data/scripts/gl_*.int $B/data/ 2>/dev/null || true   # la cabine (gl_bocabi) ne sert qu'avec sfall : CE n'a pas ces fonctions
#   # CE sous Linux perd le dossier des scripts globaux
python3 tools/mkdat.py $B/data $B/patch000.dat proto; cmp -s $G/mods/dernier_boulon/data/maps.txt $B/data/data/maps.txt && [ "$(grep -c "^lookup_name=\|map_name" $B/data/data/maps.txt)" -gt 180 ] || { echo "BANC INCOMPLET : une fabrication tournait pendant la copie ? relancer test/bench.sh"; exit 1; }   # jamais de build.sh pendant bench.sh
# Le panneau de l'ascenseur du bunker : le fichier du Restoration Project du vrai jeu (lu seulement), plus notre section.
mkdir -p $B/mods; R="$(dirname "$(readlink -f $G/mods/rpu.dat)")/elevators.ini"
{ if [ -f "$R" ]; then cat "$R"; fi; printf "\r\n"; cat work/elevators_boulon.ini; } > $B/mods/elevators.ini; cp $B/mods/elevators.ini $B/elevators.ini
# la reputation de nos villes sur la fiche du personnage (Fame.cs), a la suite de celles du jeu
sed -i "/^CityRepsList=/d" $B/ddraw.ini; sed -i "s/^\[Misc\]/[Misc]\nCityRepsList=0:47,2:48,1:49,4:50,5:51,3:52,8:53,6:54,7:55,13:56,10:57,11:59,14:61,17:63,19:64,18:65,25:66,9:294,20:308,$(cat work/cityreps.txt)/" $B/ddraw.ini
grep -q "^ElevatorsFile" $B/ddraw.ini || sed -i "s/^\[Misc\]/[Misc]\nElevatorsFile=elevators.ini/" $B/ddraw.ini
echo "Banc pret."
