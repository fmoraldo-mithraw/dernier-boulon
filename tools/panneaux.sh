#!/bin/bash
# Un gros plan de chaque panneau et enseigne de postes.txt, dans son decor : work/panneaux/planche_N.jpg. A regarder apres tout changement.
cd "$(dirname "$0")/.."; D=$PWD/work/panneaux; mkdir -p $D; rm -f $D/s_*.png; T=./bin/Debug/net8.0/town
python3 - > $D/liste <<'P'
S={int(l.split('|')[0]) for l in open('art/signs/noms.txt',encoding='utf-8') if l[0]!='#' and l.strip()}|{566,598,2202,1233,1155,1872,1228,869,893,876,887,898,600,186,187,188}
S-={359,1627,1656,322,1634,1635}|set(range(1546,1548))|{357,358,488,576,577,578,579,580}
m=e=None;n=0
for l in open('postes.txt',encoding='utf-8'):
    l=l.split('#')[0].strip()
    if not l: continue
    if l[0]=='[': m,e=l.strip('[]').split(); continue
    p=l.split()
    if p[0] in '~+' and ':' not in p[1] and int(p[1]) in S: print(n,m,e,p[2],p[3],p[1]); n+=1
P
xargs -P 6 -L 1 bash -c '$0 shot $2.MAP $3 '$D'/s_$1.png 420 330 $4 $(($5-3)) 1.5 >/dev/null 2>&1' $T < $D/liste
python3 - $D <<'P'
from PIL import Image,ImageDraw
import sys,os
D=sys.argv[1]; L=[l.split() for l in open(D+'/liste')]
for k in range(0,len(L),16):
    im=Image.new('RGB',(1680,1320)); d=ImageDraw.Draw(im)
    for i,r in enumerate(L[k:k+16]):
        f=D+'/s_%s.png'%r[0]
        if os.path.exists(f): im.paste(Image.open(f).convert('RGB'),((i%4)*420,(i//4)*330))
        d.rectangle(((i%4)*420,(i//4)*330,(i%4)*420+200,(i//4)*330+13),fill=(0,0,0)); d.text(((i%4)*420+3,(i//4)*330+1),' '.join(r),fill=(255,255,0))
    im.save(D+'/planche_%d.jpg'%(k//16+1),quality=90)
P
