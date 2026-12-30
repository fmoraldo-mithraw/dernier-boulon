#!/usr/bin/env python3
"""Coupe les grandes scenes (panorama.py, reperes.py) en pieces que le moteur sait afficher : il oublie un dessin dont la case est a plus de 320 pixels a cote de l'ecran, ou 240 au-dessus. Chaque piece a sa case, comptee depuis le point (0,0) de la scene.
  python3 tools/decoupe.py color.pal DOSSIER_DES_RENDUS      -> art/scenes/scNNN.frm et art/scenes/places.txt (piece scene dx dy px py couchee)"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,frm,ROOT
from PIL import Image
OUT=os.path.join(ROOT,'art/scenes')
def case(X,Y): b=(X+4*Y)/64.; return int(round((X-16*b)/24.)),int(round(b))
def bandes(a,b,pas,cy,trous=()):
    """Des tranches debout, toutes au pied de la rangee cy ; trous : (x0,x1,y0,y1) decoupes a part."""
    x=a
    while x<b: yield x,min(x+pas,b),None,None,(int(round((min(x+pas,b)+x)/2/24.)),cy); x+=pas
def roc(P):
    """Une falaise : le pied debout, et le plateau, a plus de 225 pixels au-dessus, couche comme du sol : personne ne passe dessous, et il reste la quand on fait defiler l'ecran."""
    bas,haut=[],[]
    for q in P:
        x0,x1,y0,y1,h=q; c=(12*h[1]-6*h[0] if h and h[1]>3 else int(round(-(x0+x1)/8.)))-225
        bas.append((x0,x1,c,y1,h) if y0 is None else q)
        if y0 is None: haut.append((x0,x1,None,c,None,1))
    return bas+haut
def grille(w,h,X,Y):
    for y in range(-Y,h-Y,200):
        for x in range(-X,w-X,256): yield x,x+256,y,y+200,None
S={ # scene : (fichier, couchee, pieces x0 x1 y0 y1 (dx,dy)), a l'echelle d'ECH (panorama.py, reperes.py)
 'source':('grand_source',0,roc([(-1180,-1069,None,None,(-46,0)),*bandes(-1069,-109,192,0),(-109,109,None,27,(-10,3)),(-109,109,27,None,(0,0)),*bandes(109,1316,192,0)])),
 'mines':('grand_mines',0,roc([(-1180,-984,None,None,(-42,0)),*bandes(-984,-408,192,0),(-408,-231,None,92,(-14,3)),(-408,-231,92,None,(-14,0)),*bandes(-231,231,154,0),(231,408,None,-58,(14,3)),(231,408,-58,None,(14,0)),*bandes(408,1316,192,0)])),
 'autoroute':('grand_autoroute',0,[*bandes(-1180,1316,192,0)]),
 'voie':('grand_voie',0,[(x,x+96,None,None,(0,int(np.floor(x/16.)))) for x in range(-640,656,96)]),
 'lit':('grand_lit',1,[*grille(2496,1700,1200,820)]),
 'sel':('grand_sel',1,[*grille(1700,900,850,450)]),
 'pont':('pont',0,[(-560,-21,None,None,(-8,1)),(-21,560,None,None,(8,0))]),
 'os_fosse':('os_fosse',1,[(-462,-154,None,None,(-12,1)),(-154,154,None,None,(0,1)),(154,440,None,None,(12,1))]),
 'os_loin':('os_loin',0,[(-462,-154,None,None,(-12,-4)),(-154,154,None,None,(2,-4)),(154,440,None,None,(14,-4))]),
 'os_pres':('os_pres',0,[(-462,-154,None,None,(-15,4)),(-154,154,None,None,(-3,4)),(154,440,None,None,(9,4))]),
 'station':('station',0,[(-238,27,None,None,(-4,2)),(27,245,None,None,(4,4)),(245,470,None,None,(14,1))]),
 'bassin':('station_brune',0,[(27,245,None,None,(4,4))]),
 'citernes':('trois_citernes',0,[(-392,-130,None,None,(-9,1)),(-130,84,None,None,(-1,1)),(84,480,None,None,(8,2))]),
 'cheminee':('cheminee',0,[(-512,512,None,None,(-3,0))]), 'poutres':('poutres',0,[(-432,432,None,None,(-4,3))]), 'eolienne':('eolienne',0,[(-512,512,None,None,(9,2))]),
 'peau':('peau',0,[(-75,75,None,None,(0,0))]),
 'carriere':('grand_carriere',0,roc([(x,min(x+192,0),None,None,(int(round((x+min(x+192,0))/48.)),0)) for x in range(-1152,0,192)]+[(-1180,-1152,None,None,(-48,0)),(0,136,None,None,(0,4)),(136,272,None,None,(0,13))]+[(x,min(x+192,1316),None,None,(int(round(((x+min(x+192,1316))/2-272)/24.)),17)) for x in range(272,1316,192)])),
 'pelleteuse':('g_pelle',0,[(-270,270,None,None,(0,0))]), 'cube1':('g_bloc1',0,[(-142,142,None,None,(0,0))]), 'cube2':('g_bloc2',0,[(-142,142,None,None,(0,0))]), 'cube3':('g_bloc3',0,[(-142,142,None,None,(0,0))]), 'cube4':('g_bloc4',0,[(-142,142,None,None,(0,0))])}      # une piece de plus va a la fin : une sauvegarde garde le numero des autres
if __name__=='__main__':
    pal=palette(sys.argv[1]); D=sys.argv[2]; os.makedirs(OUT,exist_ok=True); [os.remove(os.path.join(OUT,f)) for f in os.listdir(OUT) if f.startswith('sc')]
    cle={}
    for i in range(1,229): cle.setdefault((int(pal[i][0])<<16)|(int(pal[i][1])<<8)|int(pal[i][2]),i)
    k=0; lignes=[]
    for nom,(f,plat,P) in S.items():
        a=np.asarray(Image.open(os.path.join(D,f+'.png'))).astype(np.int64); ax,ay=map(int,open(os.path.join(D,f+'.txt')).read().split()); c=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2]; u,inv=np.unique(c,return_inverse=True); ix=np.array([cle.get(int(v),0) for v in u],np.uint8)[inv].reshape(c.shape); ix[a[...,3]==0]=0; H,W=ix.shape; n=0
        if nom=='voie':        # la gorge est petite : rien ne depasse sur le noir du bord (la voie ne sert que la, son point (0,0) en 102,134)
            Y,X=np.mgrid[0:H,0:W]; X,Y=X-ax,Y-ay; ix[(Y<-382)|(Y>293)|(X>np.where(Y<133,322,414))]=0
        for x0,x1,y0,y1,h,*q in P:
            X0,X1=max(0,x0+ax),min(W,x1+ax); Y0,Y1=0 if y0 is None else max(0,y0+ay),H if y1 is None else min(H,y1+ay)
            if X1<=X0 or Y1<=Y0: continue
            m=ix[Y0:Y1,X0:X1]; ys,xs=np.where(m>0)
            if len(ys)<40: continue
            b=(xs.min(),xs.max()+1,ys.min(),ys.max()+1); m=m[b[2]:b[3],b[0]:b[1]]; m=np.pad(m,((0,0),(0,m.shape[1]%2))); ox,oy=X0+b[0]-ax,Y0+b[2]-ay
            dx,dy=h if h else case(ox+m.shape[1]/2,oy+m.shape[0]/2); hx,hy=24*dx+16*dy,12*dy-6*dx; loin=max(abs(ox-hx),abs(ox+m.shape[1]-hx)),max(hy-oy,oy+m.shape[0]-hy)
            if loin[0]>315 or loin[1]>330: print('!!! piece trop loin de sa case',nom,(x0,x1),loin)
            frm(os.path.join(OUT,'sc%03d.frm'%k),m,hx-ox,hy-oy); lignes.append('sc%03d %s %d %d %d %d %d'%(k,nom,dx,dy,hx,hy,q[0] if q else plat)); k+=1; n+=1
        print(nom,n)
    open(os.path.join(OUT,'places.txt'),'w',newline='\n').write('\n'.join(lignes)+'\n'); print(k,'pieces,',sum(os.path.getsize(os.path.join(OUT,f)) for f in os.listdir(OUT))//1024,'Ko')
