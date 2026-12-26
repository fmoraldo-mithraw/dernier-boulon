#!/bin/bash
# Joue la partie "vieille" avec les cartes installees chez Fabien et les scripts de la derniere fabrication, puis remet le banc en etat.
cd "$(dirname "$0")/.."; G="$(cat work/installe/jeu.txt)/mods/dernier_boulon/maps"
for m in rivets neufcent zero bunker; do cp "$G/$m.map" test/bench/data/maps/$m.map; done
bash test/ensemble.sh -j 1 vieille
for m in rivets neufcent zero bunker; do cp work/game/mods/dernier_boulon/maps/$m.map test/bench/data/maps/$m.map; done
