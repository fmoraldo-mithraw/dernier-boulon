#!/bin/bash
# Copie le mod dans le jeu. L'ancienne version est gardee a cote, sous un nom date.
# Usage : ./install.sh "/mnt/c/Program Files (x86)/Steam/steamapps/common/Fallout 2"
set -e; cd "$(dirname "$0")"; GAME="${1:-$FALLOUT2_DIR}"; M="$GAME/mods"; [ -f "$M/mods_order.txt" ] || { echo "Dossier de Fallout 2 ?"; exit 1; }
# Les meubles deplaces a la main dans SHELTER (cartes du dossier mods) sont d'abord releves dans retouches/ : s'il y en a, refabriquer avant d'installer.
if [ -d work/installe ] && [ -d "$M/dernier_boulon/maps" ]; then n=$(./bin/Debug/net8.0/town retouches "$M/dernier_boulon/maps" | tee /dev/stderr | grep -o '^[0-9]* retouche' | grep -o '^[0-9]*' || true); [ "${n:-0}" = 0 ] || { echo "Des retouches faites dans SHELTER viennent d'etre relevees : refaire ./build.sh, puis ./install.sh."; exit 2; }; fi
# Le dossier data du jeu passe devant les mods : SHELTER y ecrit ce que sa communaute ajoute. Ce qui masque un fichier du mod est signale (et rien n'est touche).
(cd "$GAME/data" && find . -type f ! -path './[Ss][Aa][Vv][Ee]*' ! -path './[Mm][Aa][Pp][Ss]/*' -printf '%P\n' | while read -r f; do g=$(echo "$f" | tr 'A-Z' 'a-z'); [ -f "$OLDPWD/work/game/mods/dernier_boulon/$g" ] && echo "ATTENTION : data/$f passe devant le fichier du mod"; done) || true
L="$GAME/data/proto/critters/critters.lst"; [ -f "$L" ] && { n=$(grep -c . work/game/mods/dernier_boulon/proto/critters/critters.lst); [ "$(grep -c . "$L")" -ge "$n" ] || { echo "ARRET : $L a moins de $n personnages, le jeu planterait."; exit 3; }; }
python3 tools/liste_dessins.py "$GAME/data/art/critters/critters.lst" work/game/mods/dernier_boulon/art/critters/critters.lst "$GAME/_anciens_mods" || exit 3
[ -d "$M/dernier_boulon" ] && { mkdir -p "$GAME/_anciens_mods"; mv "$M/dernier_boulon" "$GAME/_anciens_mods/dernier_boulon_$(date +%Y%m%d_%H%M%S)"; }
cp -r work/game/mods/dernier_boulon "$M/"; grep -q '^dernier_boulon' "$M/mods_order.txt" || printf '\r\ndernier_boulon\r\n' >> "$M/mods_order.txt"
rm -rf work/installe; mkdir -p work/installe; cp work/game/mods/dernier_boulon/maps/*.[mM][aA][pP] work/installe/; printf '%s' "$GAME" > work/installe/jeu.txt   # la reference pour les prochaines retouches
# Le panneau de l'ascenseur du bunker : une section de plus dans mods/elevators.ini (fichier du Restoration Project, lu par sfall). Copie de surete avant.
E="$M/elevators.ini"; if [ -f "$E" ] && [ -f work/elevators_boulon.ini ]; then python3 - "$E" work/elevators_boulon.ini "$GAME/_anciens_mods" <<'P'
import sys,re,os,shutil,time
e,n,old=sys.argv[1:]; s=open(e,encoding='latin1',newline='').read(); new=open(n,encoding='latin1',newline='').read().strip(); k=new.split(']')[0]+']'
t=re.sub(r'(?ms)^'+re.escape(k)+r'.*?(?=^\[|\Z)','',s).rstrip()+'\r\n\r\n'+new+'\r\n'
if t!=s: os.makedirs(old,exist_ok=True); shutil.copy2(e,os.path.join(old,'elevators_'+time.strftime('%Y%m%d_%H%M%S')+'.ini')); open(e,'w',encoding='latin1',newline='').write(t); print('elevators.ini : section '+k+' ajoutee')
P
fi
# Les reputations de nos lieux, sur la fiche du personnage (rubrique Karma). Copie de surete avant.
[ -f "$GAME/ddraw.ini" ] && [ -f work/cityreps.txt ] && python3 tools/reputations.py "$GAME/ddraw.ini" work/cityreps.txt "$GAME/_anciens_mods"
# L'eclairage HD-2D (un sfall modifie) : pose ou mis a jour, sauf si on l'a enleve avec hd2d/installe.py --enleve.
python3 hd2d/installe.py "$GAME" --si-voulu || true
echo "Installe."
