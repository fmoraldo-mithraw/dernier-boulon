#!/bin/bash
# L'armure des Rangers (tools/ranger.py), la tenue khan et les griffemorts zebres (tools/khans.py), avant la fabrication : dans work/rangers, gardee tant que l'outil ne change pas.
# Les deux mods de Goat_Boy11, depaquetes, dans ../rangers/tycho et ../rangers/sonora (ou RANGERS_SRC) ; ils ne vont pas dans git.
S="${RANGERS_SRC:-../rangers}"
# L'icone de l'armure : l'image choisie par Fabien (New Vegas) si elle est la ; SANS_CASQUE=1 pour un paquet public, qui garde notre dessin.
rm -f work/boranger.frm; if [ -f "$S/casque.png" ] && [ -z "$SANS_CASQUE" ]; then [ -f work/get/color.pal ] || ./bin/Debug/net8.0/town get color.pal > /dev/null; python3 tools/casque.py "$S/casque.png" work/get/color.pal work/boranger.frm; fi
h=$(cat tools/ranger.py tools/khans.py tools/ranger.sh | md5sum | cut -c1-8); [ -f "work/rangers/$h" ] && { python3 tools/gestes.py work/rangers; exit 0; }
[ -d "$S/tycho" ] && [ -d "$S/sonora" ] || { echo "!!! armure des Rangers : il manque $S/tycho ou $S/sonora"; exit 0; }
L=color.pal; for a in k l m; do for z in a b c d e h i j k l; do L="$L art/critters/harobe$a$z.frm"; for r in 0 1 2 3 4 5; do L="$L art/critters/harobe$a$z.fr$r"; done; done; done; ./bin/Debug/net8.0/town get $L > /dev/null
rm -rf work/rangers work/tmp/heavy; mkdir -p work/tmp/heavy; cp work/get/art_critters_harobe[klm]?.fr* work/tmp/heavy/
python3 tools/ranger.py "$S/tycho" "$S/sonora" work/tmp/heavy work/get/color.pal work/rangers hmboxs hmboxl || exit 0
L=""; for w in maclaw hmmetl hfmetl; do for a in a b c d e f g h i j k l m r; do for z in a b c d e f g h i j k l m n o p q r s t; do L="$L art/critters/$w$a$z.frm"; for r in 0 1 2 3 4 5; do L="$L art/critters/$w$a$z.fr$r"; done; done; done; done; ./bin/Debug/net8.0/town get $L > /dev/null
rm -rf work/tmp/donor; mkdir -p work/tmp/donor; cp work/get/art_critters_maclaw* work/get/art_critters_h[mf]metl* work/tmp/donor/; python3 tools/khans.py work/tmp/donor work/get/color.pal work/rangers madeth hmboxb haenro && touch "work/rangers/$h"; python3 tools/gestes.py work/rangers
