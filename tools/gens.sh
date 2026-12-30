#!/bin/bash
# Les personnages que le mod peint sur les dessins du joueur, avant la fabrication : le Docteur, le Maitre et celui qu'on oublie (tools/docteur.py), Togoril en superarmure (tools/khans.py --chef). Ils vont dans work/gens, gardes tant que les outils
# ne changent pas ; la fabrication les copie (Slots.Grow, src/Depths.cs). Rien de tout cela ne va dans git.
cd "$(dirname "$0")/.."; T=./bin/Debug/net8.0/town; mkdir -p work/tmp
h=$(cat tools/docteur.py tools/khans.py tools/gestes.py tools/gens.sh | md5sum | cut -c1-8); [ -f "work/gens/$h" ] && exit 0
rm -rf work/gens work/tmp/power work/docteur_base; mkdir -p work/gens work/tmp/power
# chacun dans son coin, en meme temps
donne(){ L="color.pal"; for a in a b c d e f g h i j k l m; do for z in a b c d e f g h i j k l m n o p q r s t; do L="$L art/critters/$1$a$z.frm"; for r in 0 1 2 3 4 5; do L="$L art/critters/$1$a$z.fr$r"; done; done; done; mkdir -p "$2"; $T cat "$2" $L > /dev/null 2>&1; }
( python3 tools/docteur.py work/gens || touch work/gens/rate ) &
( donne hapowr work/tmp/power/chef; python3 tools/khans.py --chef work/tmp/power/chef work/tmp/power/chef/color.pal work/gens togorp || touch work/gens/rate ) &
# les capitaines khans, homme et femme : l'armure de combat du jeu
( donne hmcmbt work/tmp/power/m; python3 tools/khans.py --capitaine work/tmp/power/m work/tmp/power/m/color.pal work/gens khcapm hmcmbt || touch work/gens/rate ) &
( donne hfcmbt work/tmp/power/f; python3 tools/khans.py --capitaine work/tmp/power/f work/tmp/power/f/color.pal work/gens khcapf hfcmbt || touch work/gens/rate ) &
wait; [ -f work/gens/rate ] && { echo "!!! gens : un dessin a rate"; rm -f work/gens/rate; exit 1; }
python3 tools/gestes.py work/gens; touch "work/gens/$h"; echo "gens peints : $(ls work/gens | wc -l) fichiers"
