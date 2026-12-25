#!/bin/bash
# Une seule fois : récupère les outils et prépare le dossier de travail à partir d'un Fallout 2 installé avec RPU.
# Usage : ./prepare.sh "/mnt/c/Program Files (x86)/Steam/steamapps/common/Fallout 2"
set -e; cd "$(dirname "$0")"; GAME="${1:-$FALLOUT2_DIR}"
[ -f "$GAME/mods/rpu.dat" ] || { echo "Donne le dossier de Fallout 2 (avec RPU : mods/rpu.dat est introuvable dans \"$GAME\")."; exit 1; }
GAME="$(cd "$GAME" && pwd)"; mkdir -p deps work/game/mods work/game/data work/shots work/tmp work/persist
[ -n "$SHELTER_DIR" ] || [ -d deps/SHELTER-Editor ] || git clone https://github.com/fmoraldo-mithraw/SHELTER-Editor deps/SHELTER-Editor
[ -d deps/Fallout2_Restoration_Project ] || git clone --depth 1 https://github.com/BGforgeNet/Fallout2_Restoration_Project deps/Fallout2_Restoration_Project
if [ ! -d deps/sslc ]; then git clone https://github.com/sfall-team/sslc deps/sslc; cmake -S deps/sslc -B deps/sslc/build -DCMAKE_BUILD_TYPE=Release; cmake --build deps/sslc/build -j; fi
for f in "$GAME"/*.[dD][aA][tT]; do ln -sfn "$f" "work/game/$(basename "$f" | tr A-Z a-z)"; done
for f in "$GAME"/mods/*.dat; do ln -sfn "$f" "work/game/mods/$(basename "$f")"; done
cp "$GAME/fallout2.cfg" "$GAME/fallout2.exe" work/game/ 2>/dev/null || true; chmod -R u+w work
grep -v '^dernier_boulon' "$GAME/mods/mods_order.txt" > work/game/mods/mods_order.txt
echo "Pret. Lance ./build.sh"
