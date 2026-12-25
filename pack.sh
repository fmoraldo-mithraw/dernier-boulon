#!/bin/bash
# Fait un zip du mod, pret a installer : ./pack.sh [fichier.zip]
set -e; cd "$(dirname "$0")"; Z="$(realpath -m "${1:-work/dernier_boulon.zip}")"; P=$(mktemp -d); cp -r work/game/mods/dernier_boulon "$P/"; sed 's/$/\r/' LISEZMOI.txt > "$P/LISEZMOI.txt"; cp "$P/LISEZMOI.txt" "$P/dernier_boulon/"
rm -f "$Z"; (cd "$P" && zip -qr "$Z" dernier_boulon LISEZMOI.txt); echo "$Z"
