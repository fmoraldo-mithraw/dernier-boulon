#!/bin/bash
# Copie le mod dans le jeu. L'ancienne version est gardee a cote, sous un nom date.
# Usage : ./install.sh "/mnt/c/Program Files (x86)/Steam/steamapps/common/Fallout 2"
set -e; cd "$(dirname "$0")"; GAME="${1:-$FALLOUT2_DIR}"; M="$GAME/mods"; [ -f "$M/mods_order.txt" ] || { echo "Dossier de Fallout 2 ?"; exit 1; }
[ -d "$M/dernier_boulon" ] && { mkdir -p "$GAME/_anciens_mods"; mv "$M/dernier_boulon" "$GAME/_anciens_mods/dernier_boulon_$(date +%Y%m%d_%H%M%S)"; }
cp -r work/game/mods/dernier_boulon "$M/"; grep -q '^dernier_boulon' "$M/mods_order.txt" || printf '\r\ndernier_boulon\r\n' >> "$M/mods_order.txt"
echo "Installe."
