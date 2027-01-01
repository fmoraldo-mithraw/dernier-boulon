# essai.sh nom partie controle photos(ms) : lance la copie du jeu, qui se photographie et se ferme seule (60 s au plus)
cd /e/hd2d-essai/essai_jeu; cp ../${DLL:-sortie/ddraw.dll} ddraw.dll; cp ../gl_hd2d.int mods/dernier_boulon/scripts/
printf '[HD2D]\r\nFin=%s\r\nFlou=%s\r\nActif=%s\r\nControle=%s\r\n[Essai]\r\nPartie=%s\r\nPhotos=%s\r\nGestes=%s\r\nCarte=%s\r\nCase=%s\r\nEtage=%s\r\nEnnemi=%s\r\nEnnemiArme=%s\r\nPres=%s\r\nBete=%s\r\nBeteArme=%s\r\nGeste=%s\r\nEcart=%s\r\nHeure=%s\r\nFusee=%s\r\nCombat=%s\r\nArme1=%s\r\nArme2=%s\r\nArme3=%s\r\nArme4=%s\r\nSuite=%s\r\nTour=0\r\nTot=%s\r\nFilm=%s\r\nSeul=%s\r\nCanon=%s\r\nGlisse=%s\r\nRattraper=%s\r\nRetenir=%s\r\nEsprit=%s\r\nDossier=E:\\hd2d-essai\\vues\\%s_\r\n' "${FIN:-1}" "${FLOU:-2}" "${ACTIF:-1}" "$3" "$2" "$4" "$5" "${CARTE:-0}" "${CASE:-0}" "${ETAGE:-0}" "${ENNEMI:-0}" "${ENNEMIARME:-0}" "${PRES:-0}" "${BETE:-0}" "${BETEARME:-0}" "${GESTE:-1}" "${ECART:-1000}" "${HEURE:--1}" "${FUSEE:-0}" "${COMBAT:-0}" ${ARMES:-9 11 13 15} "${SUITE:-}" "${TOT:-1}" "${FILM:-0}" "${SEUL:-0}" "${CANON:-1}" "${GLISSE:-0}" "${RATTRAPER:-1}" "${RETENIR:-1}" "${ESPRIT:-32}" "$1" > hd2d.ini
rm -f plantage.txt ../vues/$1_*.bmp ../vues/$1_*.png
powershell.exe -NoProfile -ExecutionPolicy Bypass -File 'E:\hd2d-essai\lance_essai.ps1' -max ${MAX:-25} | tee ../dernier.txt
[ -f plantage.txt ] && python ../ou.py
grep -aE "HD2D|Loading save|loaded in|rror" sfall-log.txt | tail -${LIGNES:-8}
[ -n "$BRUT" ] || python - "$1" <<'P'
import sys,glob
from PIL import Image
for f in sorted(glob.glob(f'E:/hd2d-essai/vues/{sys.argv[1]}_*.bmp')): im=Image.open(f).convert('RGB'); im.save(f[:-3]+'png'); print(f[-14:],im.size,'moyenne',[round(sum(c.histogram()[i]*i for i in range(256))/im.size[0]/im.size[1]) for c in im.split()])
P

rm -f /e/hd2d-essai/essai_jeu/mods/dernier_boulon/scripts/gl_hd2d.int
