#!/bin/bash
# Un gros plan de chaque panneau, plaque, enseigne et drapeau de toutes les cartes fabriquees, dans son decor : work/panneaux/planche_N.jpg, et les mesures (part posee sur le mur, ce qu'il touche) dans work/panneaux/liste.
# A regarder apres tout changement. Cartes en parametre, sinon toutes. Un grand lot : "PAS=8 bash tools/panneaux.sh".
cd "$(dirname "$0")/.."; D=$PWD/work/panneaux; mkdir -p $D; rm -f $D/s_*.png $D/planche_*.jpg; T=./bin/Debug/net8.0/town
C="$*"; [ -n "$C" ] || C=$(ls work/game/mods/dernier_boulon/maps/*.map | sed 's/.*\///;s/\.map//' | tr 'a-z' 'A-Z' | grep -v '^KERMES$')
$T signes $C 2>/dev/null | grep '^SIGNE' > $D/liste
awk '{print NR-1,$2,$3,$4,$5}' $D/liste | xargs -P ${PAS:-6} -L 1 bash -c '$0 shot $2.MAP $3 '$D'/s_$1.png 460 360 $4 $(($5-3)) 2 >/dev/null 2>&1' $T
python3 - $D <<'P'
from PIL import Image,ImageDraw
import sys,os
D=sys.argv[1]; L=[l.split(' ',1)[1].strip() for l in open(D+'/liste')]
for k in range(0,len(L),16):
    im=Image.new('RGB',(1840,1440)); d=ImageDraw.Draw(im)
    for i,r in enumerate(L[k:k+16]):
        f=D+'/s_%d.png'%(k+i); x,y=(i%4)*460,(i//4)*360
        if os.path.exists(f): im.paste(Image.open(f).convert('RGB'),(x,y))
        d.rectangle((x,y,x+430,y+13),fill=(0,0,0)); d.text((x+3,y+1),'%d %s'%(k+i,r[:68]),fill=(255,255,0))
    im.save(D+'/planche_%02d.jpg'%(k//16+1),quality=88)
print(len(L),'panneaux')
P
