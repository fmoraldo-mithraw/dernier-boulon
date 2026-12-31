#!/bin/bash
# Premiere moitie de l'installateur, dans WSL : fabrique le mod SANS le dessin tire de Fallout 1 (a ne pas diffuser), et le range dans work/installateur/mod.zip avec la somme de chaque fichier.
# L'eclairage HD-2D y va aussi (dossier hd2d du mod), avec sa source : sfall est sous licence GPL v3.
# Seconde moitie, dans Windows : installateur\compile.ps1. Refaire ensuite ./build.sh pour retrouver sa propre version.
set -e; cd "$(dirname "$0")/.."; export FALLOUT1_ART=/nulle/part SANS_CASQUE=1; [ "$1" = --deja ] || ./build.sh > work/installateur.log 2>&1
grep -a -q "cabin drawn" "${LOG:-work/installateur.log}" || { echo "ARRET : le dessin de Fallout 1 est dans la fabrication"; exit 1; }
O=work/installateur; rm -rf $O; mkdir -p $O/mod; cp -r work/game/mods/dernier_boulon/. $O/mod/; sed 's/$/\r/' LISEZMOI.txt > $O/mod/LISEZMOI.txt; mkdir $O/mod/hd2d; cp hd2d/ddraw.dll hd2d/hd2d.ini hd2d/LICENCE-sfall.txt $O/mod/hd2d/; (cd hd2d && zip -qr ../$O/mod/hd2d/source.zip source fabrication LISEZMOI.md); cp work/elevators_boulon.ini $O/elevators.ini; cp work/cityreps.txt $O/cityreps.txt; python3 installateur/icone.py $O/boulon.ico
(cd $O/mod && find . -type f ! -name sommes.txt | sed 's/^\.\///' | LC_ALL=C sort | tr '\n' '\0' | xargs -0 sha256sum > ../sommes.txt && mv ../sommes.txt . && zip -9qr ../mod.zip .); rm -rf $O/mod; ls -la $O | awk 'NR>1{print $5,$9}'
