#!/usr/bin/env python3
"""La carriere de Crane (Fabien : « j'aimerais que la carriere ressemble plus a une carriere, une pelleteuse, des gros cubes de pierre, de grandes cloisons de pierre lisse »), en volume.
  front0..front12 : une falaise d'un bord a l'autre de la carte (Fabien : « il faudrait que ce soit comme une falaise, sinon les batiments ont l'air out of place »). A gauche la roche naturelle, au milieu l'entaille
    de la carriere, deux gradins de pierre sciee en equerre, puis la roche qui continue a droite, quatorze rangees plus en avant. Coupee en tranches de 192 pixels ; chacune se pose au pied du mur, a sa case (Drawn.FaceAt)
  pelle : la pelleteuse ; bloc1..bloc4 : les blocs
  python3 tools/carriere.py color.pal [apercu.png] [nom...]      -> art/depot/*.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,wire
from dinosaure import palette,cone,egg,noise
HX,HY=27.7,32.                       # une case le long de x, une case le long de y
W,D=24*HX,14*HY; H1,H2,LEDGE=74.,140.,46.; WIDE=192; HAUT,PIED=480,290; TRANCHES=range(-6,7)
rnd=np.random.RandomState(5)
def hash_(a,b,s=0): h=(a.astype(np.int64)*73856093)^(b.astype(np.int64)*19349663)^(s*83492791+17); h=(h*1103515245+12345)&0x7fffffff; return ((h>>7)%1000)/999.
# ce qu'on a deja sorti du mur (x0,x1,z0,z1,profondeur) et ce qui depasse encore
OUT=[(-560,-505,37,75,30),(-505,-450,0,75,24),(-398,-343,37,75,34),(-343,-288,37,75,34),(-232,-177,0,37,22),(-177,-122,37,75,30),(-70,-14,0,75,20)]
OUTU=[(-470,-400,107,142,26),(-330,-260,107,142,30),(-150,-90,107,142,24)]
OUTR=[(60,118,37,75,30),(176,234,0,75,24),(234,292,37,75,32)]; OUTRU=[(20,90,107,142,26),(190,260,107,142,28)]
CHIPS=[(-rnd.rand()*(W-30),8+26*rnd.rand()**2,3+7*rnd.rand()) for _ in range(34)]+[(-8-26*rnd.rand()**2,rnd.rand()*D*.9,3+7*rnd.rand()) for _ in range(22)]
def slab(p,x0,x1,y0,y1,z0,z1): return box(p,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),.8)
def creux(x,y): return np.maximum(-y,np.minimum(x,D-y))                # la distance derriere le bord, vue de dessus
def rock(p):
    """La pierre sciee : tout ce qui est derriere y=0, ou a droite de x=0 jusqu'a y=D, moins les gradins et les blocs deja partis."""
    x,y,z=p.T; bx=(x.min()-20,x.max()+20); by=(y.min()-20,y.max()+20); hx=lambda a,b: a<bx[1] and b>bx[0]; hy=lambda a,b: a<by[1] and b>by[0]      # ce qui est loin de ces points ne change rien pour eux
    low=np.maximum(z-H1,np.minimum(y,np.maximum(-x,y-D+42))); up=np.maximum(z-H2,np.minimum(y+LEDGE,np.maximum(LEDGE-x,y-D+42)))
    for a,b,c,d,e in (o for o in OUT if hx(*o[:2])): low=np.maximum(low,-slab(p,a,b,-e,8,c,d+4))
    for a,b,c,d,e in (o for o in OUTR if hy(*o[:2])): low=np.maximum(low,-slab(p,-8,e,a,b,c,d+4))
    for a,b,c,d,e in (o for o in OUTU if hx(*o[:2])): up=np.maximum(up,-slab(p,a,b,-LEDGE-e,-LEDGE+8,c,d+4))
    for a,b,c,d,e in (o for o in OUTRU if hy(*o[:2])): up=np.maximum(up,-slab(p,LEDGE-8,LEDGE+e,a,b,c,d+4))
    return np.max([np.minimum(low,up),-z,-(x+W+2),x-LEDGE-75],0)
def nature(p):
    """La falaise qu'on n'a pas touchee : des piliers fendus de haut en bas, des bancs de roche, un pied d'eboulis."""
    x,y,z=p.T; g=x<-W*.5; face=np.where(g,y-16,y-D-16); bout=np.where(g,-9e3,-x-4); dedans=np.where(g,x+W,np.minimum(np.maximum(bout,D-46-y),LEDGE+70-x)); bord_=np.maximum(face,np.where(g|(y<D-46),-9e3,bout)); b=np.maximum(face,dedans)      # face : le devant de la falaise ; dedans : la ou elle touche la pierre sciee
    d=np.maximum(b,z-H2); k=(b<75)&(bord_>-75)&(z<H2+30)&(z>-8); d=np.where(k,d,np.where(b>=75,b-62,d))
    if k.any():
        X,Y,Z,B_,F=x[k],y[k],z[k],bord_[k],face[k]; pil=noise(X,Y,Z*.16,30,41); fis=noise(X,Y,Z*.10,9,42); ban=(Z+12*noise(X,Y,Z*0,40,43))/31.; f=ban%1; marche=5.5*np.clip((f-.72)/.28,0,1)**2
        r=44*(noise(X,Y,Z*.05,95,40)-.5)+30*pil+9*fis+5*noise(X,Y,Z*.5,5,44)-marche-17-.10*Z; bord=np.clip((B_+66)/44,0,1); haut=Z-H2+bord*(4+18*noise(X,Y,Z*0,46,45)+8*noise(X,Y,Z*0,9,46))
        t_=Z-(30-np.maximum(b[k]-6,0)*.58)*np.clip(1.9*noise(X,Y,Z*0,44,47)-.42,0,1.2)-9*(noise(X,Y,Z,9,48)-.5)
        dd=np.where(g[k],dedans[k],np.minimum(np.maximum(bout[k]-r,D-46-Y),LEDGE+70-X)); d[k]=np.minimum(np.max([F-r,dd,haut],0),np.where(b[k]>-8,t_,9e9))*.55
    return np.maximum(d,-z)
def rag(x,y): return 118+34*noise(x,y,x*0,34,8)+20*noise(x,y,x*0,9,9)     # jusqu'ou l'on dessine le dessus
def scene(p):
    o=[(0,rock(p)),(2,nature(p))]; c=np.full(len(p),14.); x,y,z=p.T
    lo,hi=p.min(0)-15,p.max(0)+15
    for a,b,r in CHIPS:
        if not(lo[0]<a<hi[0] and lo[1]<b<hi[1]): c=np.minimum(c,12.); continue
        near=(np.abs(x-a)<40)&(np.abs(y-b)<40)
        if near.any(): q=p[near]; c[near]=np.minimum(c[near],box(q,(a,b,r*.5),(r,r*.8,r*.62),1.))
        far=~near; c[far]=np.minimum(c[far],np.maximum(np.hypot(x[far]-a,y[far]-b)-14,2.))
    o.append((1,c)); return o
def stone(p,g,b,base=(184,162,138),cut=None):
    x,y,z=p.T; n2=noise(x,y,z,9,31); n1=noise(x,y,z,2.2,32); big=noise(x,y,z,48,33); vein=noise(x*.35,y*.35,z*2.2,8,34)
    top=g[:,2]>.6; u=np.where(np.abs(g[:,1])>np.abs(g[:,0]),x,y); L=57.; cw=36.
    row=np.floor(z/cw); off=(row%2)*L*.5; col=np.floor((u+off)/L); tone=hash_(col,row,1)
    c=np.array(base,float)*(.66+.24*n2+.16*n1+.20*(big-.5)+.14*(tone-.5)+.16*(vein-.5))[:,None]
    side=~top; j=(np.abs((z/cw)%1-.5)>.5-.55/cw*1.6)|(np.abs(((u+off)/L)%1-.5)>.5-.55/L*1.6); j&=side&(noise(x,y,z,14,35)>.30); c[j]*=.62
    dr=side&(hash_(col,row,2)>.45); gr=np.abs((u/6.6)%1-.5); k=dr&(gr<.16)&(noise(x,y,z*.3,7,36)>.28); c[k]*=.80; k=dr&(gr>.16)&(gr<.24); c[k]*=1.06      # les trous de foreuse, cote a cote
    st=side&(noise(x*1.,y*1.,z*.10,7,37)>.60); c[st]=c[st]*.74+np.array([64,46,30])*.16                    # l'eau qui a coule
    ox=noise(x,y,z,24,38)>.66; c[ox]=c[ox]*.84+np.array([146,92,48])*.16
    c[side&(np.abs(g[:,1])>np.abs(g[:,0]))]*=.84
    d=top&(z>4); c[d]=c[d]*.55+np.array([128,104,84])*(.34+.34*n2[d])[:,None]
    dirt=top&(z>H1+8); t=np.clip((creux(x,y)-LEDGE-10)/46+(n2-.5),0,1)*dirt; c=c*(1-t[:,None])+np.array([128,100,82])*(.62+.5*n1+.2*n2)[:,None]*t[:,None]
    e=np.clip(1-z/16,0,1)*side; c=c*(1-.34*e[:,None]); return c,.02
def roche(p,g,b):
    x,y,z=p.T; n1=noise(x,y,z,2.0,51); n2=noise(x,y,z*.35,7,52); big=noise(x,y,z,55,53); f=noise(x,y,z*.08,5.5,54); s=((z+12*noise(x,y,z*0,40,43)+5*noise(x,y,z,14,55))/7.6)%1; top=g[:,2]>.62
    c=np.array([180,147,119.])*(.50+.28*n1+.26*n2+.24*(big-.5))[:,None]; side=~top
    k=side&(f<.33); c[k]*=.55; k=side&(f>.33)&(f<.40); c[k]*=.80; q=noise(x,y,z*.6,26,56)>.56; k=side&(s<.13)&q; c[k]*=.76; k=side&(s>.13)&(s<.26)&q; c[k]*=1.08; b3=((z+16*noise(x,y,z*0,60,59))/43.)%1; k=side&(b3<.09); c[k]*=.66; k=side&(b3>.55); c[k]*=.93
    ox=noise(x,y,z*.4,20,57)>.62; c[ox]=c[ox]*.80+np.array([150,98,58])*.17; w=side&(noise(x,y,z*.10,8,58)>.66); c[w]=c[w]*.82+np.array([186,176,158])*.10
    c[side&(g[:,1]>np.abs(g[:,0]))]*=.90; terre=np.where(top,np.clip((creux(x,y)-6)/34+(n2-.5),0,1),0); pied=np.clip(1-z/20,0,1)*.75; terre=np.maximum(terre*(z>40),np.where(z<34,pied,0))
    c=c*(1-terre[:,None])+np.array([140,107,89])*(.60+.42*n1+.22*n2)[:,None]*terre[:,None]; return c,.02
def chips(p,g,b): c,s=stone(p*np.array([1,1,1.]),g,b); return c*1.02,s
# ---- les blocs
def hewn(p,c,h,r=1.2,seed=1): x,y,z=p.T; return box(p,c,h,r)+(noise(x,y,z,7,seed)-.5)*1.5+np.where(noise(x,y,z,11,seed+9)>.78,1.3,0)
BLOCS={'bloc1':[((0,0,25),(29,25,25))],'bloc2':[((-3,2,23),(31,25,23)),((5,-3,66),(25,21,20))],'bloc3':[((-31,4,21),(27,23,21)),((29,-2,25),(27,26,25)),((-4,0,65),(30,22,19))],'bloc4':[((-15,0,22),(15,27,22)),((18,3,22),(14,26,22))]}
def bloc(name):
    parts=BLOCS[name]
    def f(p):
        o=[(0,np.min([hewn(p,c,h,seed=3+i*5) for i,(c,h) in enumerate(parts)],0))]
        if name=='bloc4': o.append((2,np.min([box(p,(1.6,-16+k*11,46),(2.2,1.2,5),.3) for k in range(4)],0)))              # fendu aux coins de fer
        else: o.append((3,np.min([box(p,(s*17,0,1.4),(3,31,2.2),.3) for s in (-1,1)],0)))
        o.append((1,np.min([box(p,(a,b,r*.5),(r,r*.8,r*.6),.8) for a,b,r in ((-38,24,5),(-22,34,4),(36,30,6),(12,33,3.4),(41,14,3))],0))); return o
    return f
def fer(p,g,b): c=np.array([92,86,80])*(.5+.6*b.n1)[:,None]; r=b.n2>.45; c[r]=RUST*(.6+.7*b.n3[r])[:,None]; return c,.4
def bois(p,g,b): x,y,z=p.T; return np.array([104,78,50])*(.45+.8*noise(x*2,y*.2,z*2,1.,4))[:,None],.05
def cubes(p,g,b): c,s=stone(p+np.array([311.,97.,0]),g,b,(166,152,126),1); return c*1.05,s
# ---- la pelleteuse : elle regarde vers le mur (-y), godet au pied, un peu de travers
A=np.radians(-24)
def tourne(p,a): c,s=np.cos(a),np.sin(a); q=p.copy(); q[:,0]=p[:,0]*c-p[:,1]*s; q[:,1]=p[:,0]*s+p[:,1]*c; return q
def chenille(p,cx):
    x,y,z=p.T; r=11.5; q=np.stack([x-cx,np.maximum(np.abs(y)-42,0),z-r-1],1); d=np.maximum(np.hypot(q[:,1],q[:,2])-r,np.abs(q[:,0])-9.5); t=np.arctan2(z-r-1,np.where(np.abs(y)>42,np.sign(y)*(np.abs(y)-42),1e-3)); s=np.where(np.abs(y)>42,t*r,y); return d+np.where((s/7.)%1<.30,1.5,0)
G=1.32                               # sa taille : la cabine depasse un homme de la tete et des epaules
def pelle(p): return [(m,d*G) for m,d in pelle_(p/G)]
def pelle_(p):
    p=tourne(p,A); x,y,z=p.T; o=[]; T=tourne(p-np.array([0,0,0.]),np.radians(14))
    o.append((0,np.minimum(chenille(p,-27),chenille(p,27)))); o.append((1,np.min([box(p,(0,0,16),(20,26,7),1.),np.maximum(np.hypot(x,y)-20,np.abs(z-26)-4)],0)))
    u=T; X,Y,Z=u.T
    house=np.min([box(u,(6,16,46),(31,31,16),2.5),box(u,(0,40,45),(34,12,17),5.)],0); cab=box(u,(-22,-16,55),(14,19,25),2.); cab=np.maximum(cab,-(-(Y+16)*.55-(Z-55)*.45-19))
    win=np.max([-box(u,(-22,-18,60),(11,30,13),1.)*0-9e9,-9e9*np.ones(len(p))],0)
    o.append((2,np.minimum(house,cab)))
    o.append((5,np.min([box(u,(-22,-17,61),(14.5,14,12),1.),box(u,(-22,-30,60),(10.5,6.6,12),1.)],0)))
    o.append((3,np.min([wire(u,[(22,30,62),(22,30,78)],2.6),box(u,(6,18,62.5),(12,8,1.2),.4),wire(u,[(-36,-36,30),(-36,2,30)],1.),wire(u,[(37,-8,64),(37,44,64)],.9),wire(u,[(37,-8,62),(37,-8,64)],.9),wire(u,[(37,44,62),(37,44,64)],.9)],0)))
    # la fleche, le balancier, les verins, le godet
    a,b_,c_,d_=(7,-6,44),(7,-62,112),(7,-112,70),(7,-104,22)
    def poutre(q0,q1,w,h0,h1):
        q0=np.array(q0,float); q1=np.array(q1,float); v=q1-q0; L=np.linalg.norm(v); v/=L; n=np.array([0,-v[2],v[1]]); r=u-q0; s=r@v; k=np.clip(s/L,0,1); return np.max([np.abs(s-L/2)-L/2,np.abs(r@n)-(h0+(h1-h0)*k),np.abs(r[:,0])-w],0)-.6
    o.append((4,np.min([poutre(a,b_,6,8,10),poutre(b_,c_,6,10,8),poutre((7,-66,116),d_,4.6,7,5)],0)))
    o.append((3,np.min([wire(u,[(-1.5,-20,36),(-1.5,-52,88)],2.6),wire(u,[(15.5,-20,36),(15.5,-52,88)],2.6),wire(u,[(7,-60,126),(7,-98,92)],2.4),wire(u,[(7,-108,62),(7,-118,30)],2.)],0)))
    g=np.max([box(u,(7,-112,14),(17,15,14),3.),-box(u,(7,-104,16),(14.5,14,12),2.)],0); teeth=np.min([box(u,(7+k*7.2,-99,3.4),(1.9,5.5,1.7),.4) for k in (-2,-1,0,1,2)],0); o.append((1,np.minimum(g,teeth))); o.append((6,np.min([egg(u,(4,-111,16),(11,10,9)),box(u,(14,-108,24),(5,4,4),.8)],0))); return o
def boue(p,g,b): c=np.array([70,64,58])*(.45+.6*b.n1)[:,None]; r=b.n2>.42; c[r]=RUST*(.42+.55*b.n3[r])[:,None]; k=b.big>.52; c[k]=c[k]*.6+np.array([108,88,60])*.4*(.6+.6*b.n1[k])[:,None]; return c,.2
def jaune(p,g,b):
    x,y,z=tourne(tourne(p/G,A),np.radians(14)).T; c=np.array([176,128,38])*(.52+.42*b.n1+.16*b.n2)[:,None]; r=(b.n2*.55+b.run*.45)>.55; c[r]=RUST*(.62+.8*b.n3[r])[:,None]; k=(b.run>.60)&~r; c[k]*=.72; pan=(np.abs(g[:,2])<.4)&((np.abs((y/15.)%1-.5)>.465)); c[pan]*=.58; lo=(y>26)&(z>34)&(z<54)&(np.abs((z/3.4)%1-.5)<.22)&(np.abs(g[:,2])<.4)&(y<44); c[lo]*=.5
    st=(y>44)&(z>30)&(z<40)&(((x+z)/9.)%1<.5); c[st]=c[st]*.35; d=g[:,2]>.6; c[d]=c[d]*.66+np.array([120,100,72])*.30; return c,.18
def noir(p,g,b): c=np.array([78,76,72])*(.5+.6*b.n1)[:,None]; r=b.n2>.58; c[r]=RUST*(.7+.6*b.n3[r])[:,None]; return c,.6
def vitre(p,g,b): c=np.array([40,50,50])*(.6+.5*b.n1)[:,None]; k=(b.n2>.60)|(b.run>.64); c[k]=np.array([112,102,82])*(.6+.4*b.n1[k])[:,None]; return c,.9
def godet(p,g,b): return stone(p+np.array([90.,60,0]),g,b,cut=1)
FIN=int(os.environ.get('FIN','3'))
def pied(col): return np.array([col/.8660254,0,0]) if col<0 else np.array([0,col/.5,0]) if col<=D*.5 else np.array([(col-D*.5)/.8660254,D,0])
def tranche(i,n=FIN):
    """La tranche i du front : son bord gauche est au pied du mur."""
    B=pied((i-6)*WIDE); sc=lambda p: scene(p+B)
    def m(f): return lambda p,g,b: f(p+B,g,b)
    rgb,on,ax,ay=render(sc,{0:m(stone),1:m(chips),2:m(roche)},WIDE,HAUT,0,PIED,seed=1,n=n,dust=0,bump=.14,shadow=0,amb=.30,depth=(420,900))
    # le dessus se perd dans la terre du plateau : un bord mange, pas une ligne
    right,far,up,look=axes(); gx,gy=np.meshgrid(np.arange(WIDE)+.5,np.arange(HAUT)+.5-PIED); s=np.sin(EL); P=gx.ravel()[:,None]*right-((gy.ravel()+H2*np.cos(EL))/s)[:,None]*far+B; dd=creux(P[:,0],P[:,1]).reshape(HAUT,WIDE); r=rag(P[:,0],P[:,1]).reshape(HAUT,WIDE)
    on&=~((dd>r)|((dd>r-16)&(np.add.outer(np.arange(HAUT),np.arange(WIDE))%2==0)))
    return rgb,on,ax,ay
def faire(a):
    name,pal=a; i=int(name[5:]) if name.startswith('front') else -1
    if i>=0: R=tranche(i)
    elif name=='pelle': R=render(pelle,{0:boue,1:fer,2:jaune,3:noir,4:jaune,5:vitre,6:godet},400,350,200,240,seed=21,n=FIN,dust=.28,bump=.16,shadow=230,depth=(230,460))
    else: R=render(bloc(name),{0:cubes,1:cubes,2:fer,3:bois},190,190,95,130,seed=len(name)+ord(name[4]),n=4,dust=.2,bump=.18,shadow=110)
    return name,R
GRAND={'pelle':1.35,'bloc1':1.5,'bloc2':1.5,'bloc3':1.5,'bloc4':1.5}      # l'echelle d'un personnage (Fabien : « agrandis la carriere, garde de quoi rollback »)
def grand(a):
    """La pelleteuse et les blocs agrandis, pour tools/decoupe.py : carriere.py color.pal --grand DOSSIER"""
    name,pal,out=a; s=GRAND[name]; f0=pelle if name=='pelle' else bloc(name); m0={0:boue,1:fer,2:jaune,3:noir,4:jaune,5:vitre,6:godet} if name=='pelle' else {0:cubes,1:cubes,2:fer,3:bois}; W_,H_,x_,y_,d_,o_=(400,350,200,240,(230,460),230) if name=='pelle' else (190,190,95,130,(150,300),110)
    m={k:(lambda p,g,b,F=F:F(p/s,g,b)) for k,F in m0.items()}; rgb,on,ax,ay=render(lambda p:[(k,d*s) for k,d in f0(p/s)],m,int(W_*s),int(H_*s),int(x_*s),int(y_*s),seed=21 if name=='pelle' else len(name)+ord(name[4]),n=FIN,dust=.24,bump=.17,shadow=o_*s,depth=(d_[0]*s,d_[1]*s))
    from PIL import Image; px=quant(rgb,on,pal); Image.fromarray(np.dstack([pal[px],np.where(px>0,255,0)]).astype(np.uint8),'RGBA').save(os.path.join(out,'g_'+name+'.png')); open(os.path.join(out,'g_'+name+'.txt'),'w').write('%d %d'%(ax,ay)); return name
if __name__=='__main__' and '--grand' in sys.argv:
    from multiprocessing import Pool
    with Pool(5) as q: print(*q.imap(grand,[(n,palette(sys.argv[1]),sys.argv[3]) for n in GRAND])); sys.exit()
if __name__=='__main__':
    from multiprocessing import Pool
    pal=palette(sys.argv[1]); names=sys.argv[3:] or ['front%d'%i for i in range(13)]+['pelle','bloc1','bloc2','bloc3','bloc4']; made={}
    with Pool(min(12,len(names))) as q:
        for name,R in q.imap(faire,[(n,pal) for n in names]):
            if (R[1]&(R[0].sum(-1)>0)).any(): made[name]=(write(name,R,pal),R)
    if len(sys.argv)>2:
        from PIL import Image
        im=np.zeros((900,2560,3),np.uint8)+np.array([104,84,58],np.uint8)
        def pose(R,x,y):
            rgb,on,ax,ay=R; px=quant(rgb,on,pal); h,w=px.shape
            for yy in range(h):
                for xx in range(w):
                    a,b=y+yy-ay,x+xx-ax
                    if px[yy,xx] and 0<=a<900 and 0<=b<2560: im[a,b]=pal[px[yy,xx]]
        cx,cy=1210,330
        for i in range(13):
            if 'front%d'%i in made: B=pied((i-6)*WIDE); pose(made['front%d'%i][1],cx+(i-6)*WIDE,int(cy+(-B[0]*.5+B[1]*.8660254)*.43366))
        for n,a,b in (('pelle',980,520),('bloc1',780,560),('bloc2',860,660),('bloc3',1130,600),('bloc4',690,680)):
            if n in made: pose(made[n][1],a,b)
        Image.fromarray(im).save(sys.argv[2])
