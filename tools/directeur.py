#!/usr/bin/env python3
"""Le Directeur general de Vault-Tec (l'abri 47-B, src/Depths.cs) : un fauteuil de direction en cuir sur des chenilles, un costume raye avec sa cravate, et, a la place de la tete, un bocal ou flotte un cerveau. Un bras finit en canon.
Fabien, de l'ancien (le robo-cerveau du jeu, agrandi et repeint en bleu) : "c'est juste un gros cerebrobot bleu". En volume (tools/volume.py), avec ses animations.
  python3 tools/directeur.py color.pal SORTIE [animation...]     -> SORTIE/directeur_NOM.frm (art/critters)      sans animation : toutes, plusieurs a la fois"""
import sys,os,struct
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,noise,cone,egg,melt,quant
from veilleur import box,tube,ring,wire
from volume import render,sheet,bande,RUST,bande
CUIR,ACIER,LAITON,VESTE,CHEMISE,CRAVATE,VERRE,CHENILLE,PLAQUE,NOIR,FEU,CUVE,FUMEE=range(13)
def corps(p,a,run=0.,bob=0.,tir=0,bras=0.,chute=0.,spin=0.,recul=0.,douilles=(),fumee=0.,leve=0.):      # leve : pour tirer, le bras monte a l'epaule et sort du costume, sinon le canon s'y perd de face (Fabien)
    s,c=np.sin(a),np.cos(a); q=np.stack([p[:,0]*c+p[:,1]*s,-p[:,0]*s+p[:,1]*c,p[:,2]],1)
    base=q.copy(); w=q.copy()
    if chute: k=chute; w=np.stack([q[:,0],(q[:,1]-4)*np.cos(k)+(q[:,2]-14)*np.sin(k)+4,-(q[:,1]-4)*np.sin(k)+(q[:,2]-14)*np.cos(k)+14],1)
    x,y,z=q.T; X,Y,Z=w.T; o=[]
    # les chenilles : deux boucles a crampons
    T=[]; G=[]
    for g in (-1,1):
        L=np.hypot(np.maximum(np.abs(y)-14,0),z-7.2); loop=np.maximum(L-7.2,np.abs(x-g*18)-4.6); per=np.where(np.abs(y)<14,y*np.sign(z-7.2),14*np.sign(y)+0*y); ang=np.arctan2(z-7.2,np.abs(y)-14); u=np.where(np.abs(y)<14,y*np.where(z>7.2,1,-1),np.sign(y)*14+7.2*ang); T.append(loop-.75*(np.sin((u+run)*1.35)>0)*np.clip((L-5.4),0,1))
        for yy in (-14,-5,5,14): G.append(tube(q,(g*23.2,yy,7.2),0,3.6,.7,.4))
    o.append((CHENILLE,np.min(T,0)*.7)); o.append((ACIER,np.min(G,0)))
    o.append((ACIER,box(q,(0,0,11.5),(14,17,3.6),1.))); o.append((PLAQUE,np.maximum(box(q,(0,-17.6,11.8),(11.5,1.,3.4),.5),-99)))
    # le fauteuil : assise, dossier capitonne, oreilles, accoudoirs
    seat=box(w,(0,-1,20),(14.5,14,4.6),2.2); r=np.stack([X,(Y-11)*np.cos(.14)-(Z-22)*np.sin(.14),(Y-11)*np.sin(.14)+(Z-22)*np.cos(.14)],1); tuft=.7*np.cos(r[:,0]*.62)*np.cos((r[:,2])*.55); back=box(r,(0,0,23),(14.8,3.6,25),3.)-np.where(r[:,1]<0,tuft,0)*.8; top=np.maximum(np.hypot(r[:,0]*.62,r[:,2]-46)-9.6,np.abs(r[:,1])-3.4)
    ears=np.min([box(r,(g*15.2,-4.4,33),(1.9,5.4,11),1.6) for g in (-1,1)],0); arm=np.min([melt(box(w,(g*16.4,-2,31),(3.,13,2.6),1.8),box(w,(g*16.6,-1,26),(2.2,11.5,5),1.4),1.2) for g in (-1,1)],0); o.append((CUIR,np.min([seat,melt(back,top,2.),ears,arm],0)*.85))
    o.append((LAITON,np.min([egg(w,(g*16.4,-15.2,30.8),(1.5,.9,1.5)) for g in (-1,1)]+[egg(r,(xx,-3.9,zz),(.9,.7,.9)) for xx in (-10,-5,0,5,10) for zz in (12,23.4,34.8)],0)))
    # derriere : les deux pompes qui le tiennent en vie
    K=[]
    for g in (-1,1): K.append(tube(w,(g*8,21,33),2,5.2,13,1.2)); 
    o.append((CUVE,np.min(K,0))); o.append((LAITON,np.min([tube(w,(g*8,21,zz),2,5.8,1.1,.4) for g in (-1,1) for zz in (19.6,33,46.6)],0))); o.append((NOIR,np.min([wire(w,[(g*8,21,47),(g*8.5,19,60),(g*7,12,70),(g*6,4,67.5)],1.15) for g in (-1,1)],0)))
    # le costume
    b=bob; torso=melt(egg(w,(0,1.2,37),(9.6,6.6,12.5)),box(w,(0,1.6,48.5+b*.3),(10.6,3.6,3.6),3.2),3.); lap=np.min([cone(w,(g*4.6,1,27),(g*5.8,-13,27.4),4.2,3.7) for g in (-1,1)]+[cone(w,(g*5.8,-13,27.4),(g*6.2,-15,16.5),3.4,2.7) for g in (-1,1)],0)
    el=(-15.4,-1,37); ha=(-15.8,-12,35.2); sl=np.min([cone(w,(-9.6,1.4,49),el,3.5,2.9),cone(w,el,ha,2.9,2.4)],0); er=np.array([15.4+4.*leve,-1.,37.+4*bras+7.*leve]); hr=np.array([14.+7.*leve,-13.+4.2*recul,36.+9*bras+1.2*recul+9.5*leve]); G=1+.5*leve; sr=np.min([cone(w,(9.6,1.4,49),er,3.5,2.9),cone(w,er,hr,2.9,2.5)],0); o.append((VESTE,np.min([torso,lap,sl,sr],0)))
    v=np.maximum(np.abs(X)-(1.0+.36*np.maximum(0,Z-35)),np.maximum(33-Z,Z-51)); front=torso-.35; o.append((CHEMISE,np.maximum(front,np.maximum(v,Y+.0)))); cr=np.maximum(np.abs(X)-np.where(Z>46.6,1.7,1.0+.085*(47-Z)),np.maximum(30.5-Z,Z-49.4)); o.append((CRAVATE,np.maximum(torso-1.0,np.maximum(cr,Y))))
    o.append((CHEMISE,np.minimum(np.maximum(np.linalg.norm(np.cross(w-np.array(ha),np.array([.04,1,.16])),axis=1)-2.75,np.abs((w-np.array(ha))@np.array([.04,.98,.16]))-.8),tube(w,(0,.6,53+b*.3),2,5.6,1.4,.6))))
    hand=np.min([egg(w,(-15.8,-14.6,34.8),(1.9,2.6,1.4))]+[cone(w,(-15.8+dx,-16,34.8),(-15.8+dx*1.5,-20,33.6),.6,.35) for dx in (-1.3,-.4,.5,1.4)],0); o.append((ACIER,hand)); o.append((LAITON,egg(w,(-18.3,-11.4,35.6),(.8,.8,.8))))
    d=np.array([-.05,-1.,.10+.02*bras]); d/=np.linalg.norm(d); g0=hr; B=[np.maximum(np.linalg.norm(np.cross(w-g0,d),axis=1)-3.1*G,np.abs((w-g0)@d-3.4*G)-3.4*G)]
    for t in (.5+spin,2.6+spin,4.7+spin): off=np.array([1.5*np.cos(t),0,1.5*np.sin(t)])*G; B.append(np.maximum(np.linalg.norm(np.cross(w-g0-off,d),axis=1)-.85*G,np.abs((w-g0)@d-11.*G)-6.5*G))
    B.append(np.maximum(np.linalg.norm(np.cross(w-g0,d),axis=1)-2.9*G,np.abs((w-g0)@d-14.6*G)-.7*G)); o.append((ACIER,np.min(B,0)))
    if tir:                                  # la flamme : une etoile qui change a chaque coup
        f=g0+d*20.5*G; R=[egg(w,f+d*1.5,(2.4*tir*G,5.2*tir*G,2.4*tir*G))]
        for k_ in range(5): z_=spin*2+k_*1.2566; R.append(cone(w,f,f+d*(3.+2*np.cos(z_*3))+np.array([np.cos(z_),0,np.sin(z_)])*(4.6*tir*G),1.0,.15))
        o.append((FEU,np.min(R,0)))
    if fumee: f=g0+d*19*G; o.append((FUMEE,np.min([egg(w,f+np.array([dx,-2-dz*.3,dz])*fumee,(r_,r_,r_)) for dx,dz,r_ in ((0,1.5,1.9),(1.6,4.,2.3),(-1.4,6.8,1.8),(.8,9.4,1.3))],0)))
    for k_ in douilles:                      # les douilles, qui sautent a droite et retombent
        c_=hr+np.array([3.+k_*3.4,1.5+k_*.8,3.+k_*4.2-k_*k_*1.9]); u_=np.array([np.cos(k_*2.3),.4,np.sin(k_*2.3)]); u_/=np.linalg.norm(u_); o.append((LAITON,cone(w,c_-u_*1.5,c_+u_*1.5,.62,.62)))
    # le col de laiton, le bocal, son couvercle, et la pastille de l'entreprise au revers
    zb=55.5+b; o.append((LAITON,np.min([tube(w,(0,.6,zb),2,9.4,1.6,.6),tube(w,(0,.6,zb+22.6),2,5.6,1.,.5),egg(w,(0,.6,zb+24),(2.4,2.4,1.8))]+[egg(w,(9.4*np.cos(t),.6+9.4*np.sin(t),zb),(1.2,1.2,1.2)) for t in np.arange(8)*np.pi/4],0)))
    glass=np.minimum(np.maximum(np.hypot(X,Y-.6)-8.7,np.abs(Z-zb-8.4)-7.6),np.maximum(egg(w,(0,.6,zb+15.8),(8.7,8.7,7.)),zb+15.4-Z)); o.append((VERRE,glass)); o.append((LAITON,np.maximum(torso-.95,np.hypot(X+6.2,Z-44)-1.5) if False else egg(w,(-6.4,-3.9,45),(1.5,.8,1.5)))); return o
def mats(a,bob=0.,mort=False,t=0.,chute=0.):
    s,c=np.sin(a),np.cos(a)
    def loc(p):
        q=np.stack([p[:,0]*c+p[:,1]*s,-p[:,0]*s+p[:,1]*c,p[:,2]],1)
        if chute: k=chute; q=np.stack([q[:,0],(q[:,1]-4)*np.cos(k)+(q[:,2]-14)*np.sin(k)+4,-(q[:,1]-4)*np.sin(k)+(q[:,2]-14)*np.cos(k)+14],1)
        return q
    def cuir(p,g,b): c_=np.array([112,46,34])*(.50+.55*b.n1)[:,None]; k=(b.n2*.5+b.n3*.5>.60); c_[k]=np.array([150,104,74])*(.55+.5*b.n3[k])[:,None]; k=b.run>.66; c_[k]*=.62; return c_,.5
    def acier(p,g,b): c_=np.array([124,122,120])*(.45+.6*b.n1)[:,None]; k=(b.n2*.55+b.n1*.45>.54); c_[k]=RUST*(.6+.7*b.n3[k])[:,None]; return c_,.9
    def laiton(p,g,b): c_=np.array([186,146,72])*(.50+.55*b.n1)[:,None]; k=b.n2*.5+b.n3*.5>.60; c_[k]=np.array([92,96,66])*(.6+.5*b.n3[k])[:,None]; return c_,1.
    def veste(p,g,b): q=loc(p); c_=np.array([46,50,72])*(.62+.5*b.n1)[:,None]; k=(np.abs(((q[:,0]+q[:,1]*.35)/2.1)%1-.5)<.13); c_[k]=c_[k]*.6+np.array([128,130,146])*.42; k=(b.n2*.6+b.n3*.4>.62); c_[k]=c_[k]*.6+np.array([92,82,66])*.34; return c_,.08
    def chemise(p,g,b): c_=np.array([206,198,176])*(.62+.4*b.n1)[:,None]; k=b.n2>.62; c_[k]=c_[k]*np.array([.92,.80,.58]); return c_,.08
    def cravate(p,g,b): q=loc(p); c_=np.array([150,34,32])*(.65+.45*b.n1)[:,None]; k=((q[:,2]+q[:,0]*.9)%4.2<.95); c_[k]=np.array([206,164,70])*(.8+.2*b.n3[k])[:,None]; return c_,.25
    def verre(p,g,b):
        # on ne traverse pas le verre : ce qu'il y a dedans est peint dessus, d'apres la direction ou l'on regarde
        q=loc(p); r=np.array([np.cos(np.pi/6),np.sin(np.pi/6)]); u=(p[:,0]*r[0]+p[:,1]*r[1])-(.6*(-s*r[0]+c*r[1]) if not chute else 0); z=q[:,2]-55.5-bob; h=z-11.2-1.1*np.sin(t); e=np.hypot(u/6.4,h/5.4); f=.45+.55*np.clip(1-(z)/22,0,1)
        c_=(np.array([46,70,58]) if mort else np.array([84,156,122]))[None,:]*f[:,None]; k=e<1; wv=np.sin(u*1.9+2.2*np.sin(h*1.3))*np.sin(h*2.1+1.6*np.sin(u*1.1+.6)); br=np.array([150,120,108] if mort else [214,142,128]); c_[k]=br[None,:]*(.62+.30*np.sqrt(np.clip(1-e[k]**2,0,1))+.22*wv[k])[:,None]; k=(np.abs(u)<.5)&(e<.98)&(h>-1); c_[k]*=.55; k=(np.abs(u-1.2-.7*np.sin(h))<.9)&(h<-5)&(z>1); c_[k]=np.array([150,104,96])
        for bx,bz,br_ in ((-6,5,.8),(5.6,9,.7),(-5.2,14,.6),(4,17.5,.8),(6.4,3.4,.6)): k=np.hypot(u-bx,((z-bz-6*t/6.28)%20)-0)<br_ if not mort else np.zeros(len(u),bool); c_[k]=np.array([206,232,214])
        k=(np.abs(u+5.8)<.7)&(z>2)&(z<17); c_[k]=c_[k]*.5+np.array([226,236,228])*.5; k=(b.n3>.78); c_[k]*=.8; return c_*(1.14 if not mort else .9),.9
    def chenille(p,g,b): c_=np.array([72,66,60])*(.5+.7*b.n1)[:,None]; k=b.n2*.5+b.n1*.5>.50; c_[k]=np.array([96,74,52])*(.6+.6*b.n3[k])[:,None]; return c_,.3
    def plaque(p,g,b): q=np.stack([p[:,0]*c+p[:,1]*s,-p[:,0]*s+p[:,1]*c,p[:,2]],1); c_=np.array([44,78,138])*(.7+.45*b.n2)[:,None]; k=np.abs(q[:,2]-11.8)<.95; c_[k]=np.array([222,180,60]); r=np.hypot(q[:,0],q[:,2]-11.8); k=(np.abs(r-2.5)<.75)|(r<.8); c_[k]=np.array([222,180,60]); k=(b.n1*.5+b.n2*.5>.60); c_[k]=RUST*(.6+.8*b.n3[k])[:,None]; return c_,.5
    def noir(p,g,b): return np.array([46,44,44])*(.6+.7*b.n1)[:,None],.4
    def feu(p,g,b): return np.array([255,214,120])*(1.5+.3*b.n3)[:,None],1.
    def cuve(p,g,b): q=loc(p); lev=33+7*np.sin(t+q[:,0]*.4); c_=np.where((q[:,2]<lev)[:,None],np.array([84,156,122]) if not mort else np.array([50,64,56]),np.array([120,124,120]))*(.55+.5*b.n1)[:,None]; return c_,.9
    def fumee(p,g,b): return np.array([132,126,116])*(.7+.5*b.n2)[:,None],0.
    return {FUMEE:fumee,CUIR:cuir,ACIER:acier,LAITON:laiton,VESTE:veste,CHEMISE:chemise,CRAVATE:cravate,VERRE:verre,CHENILLE:chenille,PLAQUE:plaque,NOIR:noir,FEU:feu,CUVE:cuve}
# r : la direction du jeu, 0 en haut a droite puis dans le sens des aiguilles. Elle tournait a l'envers : il visait a gauche un joueur place a droite, et rien ne le disait, les coups partaient quand meme.
def image(pal,r,seed=57,**k):
    a=-np.radians(60*((4-r)%6-5)); mort=k.pop('mort',False); t=k.pop('t',0.); m=mats(a,k.get('bob',0.),mort,t,k.get('chute',0.)); rgb,on,fx,fy=render(lambda p: corps(p,a,**k),m,130,150,64,122,seed=seed,n=2,bump=.16,dust=.30,shadow=50)
    px=quant(rgb,on,pal); ys,xs=np.where(px>0); y0,y1=ys.min(),ys.max()+1; h=max(fx-xs.min(),xs.max()+1-fx); return px[y0:y1,fx-h:fx+h],y1-fy-1
# les animations : images par seconde, image de l'action, et ce que fait chaque image
S=np.sin; PI=np.pi
A={'aa':(4,0,[dict(t=i*PI/3,bob=.5*S(i*PI/3)) for i in range(6)]),'ab':(10,0,[dict(run=i*1.16,t=i*.8,bob=.35*(i%2)) for i in range(4)]),'at':(14,0,[dict(run=i*1.16,t=i*.8,bob=.5*(i%2)) for i in range(4)]),
 'an':(8,0,[dict(t=0,bob=-1.2),dict(t=.6,bob=.6)]),'ao':(8,0,[dict(t=0,bob=-1.6),dict(t=.7,bob=.9),dict(t=1.4)]),'ap':(8,0,[dict(t=0,bob=-1.6),dict(t=.7,bob=.9),dict(t=1.4)]),'al':(8,1,[dict(bras=.3),dict(bras=.7),dict(bras=.2)]),'ak':(8,1,[dict(bras=.2),dict(bras=.4),dict(bras=.1)]),'as':(8,1,[dict(bras=.5),dict(bras=1.),dict(bras=.3)]),
 'tir':(12,2,[dict(leve=1.,bras=.5),dict(leve=1.,bras=.5,spin=.7),dict(leve=1.,bras=.54,spin=1.4,tir=1.,recul=1.,bob=-.9,douilles=(.4,)),dict(leve=1.,bras=.60,spin=2.,recul=.6,bob=.5,douilles=(1.3,),fumee=.8),dict(leve=1.,bras=.52,spin=2.2,recul=.1,douilles=(2.3,),fumee=1.2)]),
 'rafale':(16,2,[dict(leve=1.,bras=.5,spin=.4),dict(leve=1.,bras=.5,spin=1.3)]+[dict(leve=1.,bras=.52+.05*(i%2),spin=1.9+i*.86,tir=(1.,.72,1.1,.8,1.,.75)[i],recul=.6+.4*(i%2),bob=-.9+.7*(i%2),douilles=tuple(k for k in (.3+.0*i,1.2,2.2,3.) if k<=.3+i)) for i in range(6)]+[dict(leve=1.,bras=.56,spin=7.4,recul=.3,bob=.4,douilles=(1.3,2.3),fumee=.8),dict(leve=1.,bras=.48,spin=7.6,douilles=(3.,),fumee=1.25)]),'vise':(10,0,[dict(leve=.35,bras=.2),dict(leve=.8,bras=.4),dict(leve=1.,bras=.5)]),'baisse':(10,0,[dict(leve=.8,bras=.4),dict(leve=.35,bras=.2),dict(bras=.12)]),'tenu':(4,0,[dict(t=i*PI/3,bob=.5*S(i*PI/3),bras=.12) for i in range(6)]),
 'mort':(8,0,[dict(bob=-1.),dict(chute=.10,mort=True),dict(chute=.24,mort=True),dict(chute=.42,mort=True),dict(chute=.36,mort=True),dict(chute=.40,mort=True)]),'corps':(8,0,[dict(chute=.40,mort=True)])}
# quel fichier du jeu recoit laquelle : src/Depths.cs (Addressee)
PAS={'ab':.25,'at':.375}          # il roule : un hexagone en quatre images, et une fois et demie plus vite en course
def une(z): pal,n,r,k=z; return n,r,k,image(pal,r,**dict(A[n][2][k]))
def range_(out,n,V):
    fps,act,F=A[n]; open(os.path.join(out,'directeur_'+n+'.frm'),'wb').write(bande([[V[n,r,k] for k in range(len(F))] for r in range(6)],fps,act,PAS.get(n,0))); print(n,flush=True)
def vue(z): return image(z[0],z[1],**z[2])[0]
if __name__=='__main__':
    pal=palette(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True); L=sys.argv[3:]
    if L and L[0]=='--essai':
        from multiprocessing import Pool
        with Pool(5) as P: V=P.map(vue,[(pal,2,dict(bras=.5,leve=1.)),(pal,2,dict(bras=.5,leve=1.,tir=1)),(pal,1,dict(bras=.5,leve=1.,tir=1)),(pal,3,dict(bras=.5,leve=1.,tir=1)),(pal,4,dict(bras=.5,leve=1.,tir=1)),(pal,5,dict(bras=.5,leve=1.,tir=1)),(pal,2,dict(leve=.35,bras=.2))])
        sheet(V,pal,L[1],z=4,bg=(96,84,70)); sys.exit()
    from multiprocessing import Pool
    names=L or list(A); todo=[(pal,n,r,k) for n in names for r in range(6) for k in range(len(A[n][2]))]          # image par image : une rafale entiere sur un seul coeur prenait un quart d'heure
    with Pool(max(2,(os.cpu_count() or 4)*2//3)) as P: V={(n,r,k):v for n,r,k,v in P.imap_unordered(une,todo)}
    for n in names: range_(out,n,V)
    print('le Directeur :',len(os.listdir(out)),'fichiers')
