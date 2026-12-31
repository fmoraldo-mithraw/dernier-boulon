#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les icones d'inventaire que le jeu n'a pas : de petits objets en volume, eclaires comme les siens. python3 tools/objets.py color.pal [planche.png] -> art/inven/NOM.frm"""
import sys,os,struct
import numpy as np
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','inven'); os.makedirs(OUT,exist_ok=True)
raw=np.frombuffer(open(sys.argv[1],'rb').read()[:768],np.uint8).reshape(256,3).astype(int)*4; PAL=np.minimum(raw,255); LIB=np.array([i for i in range(1,229) if not (PAL[i].max()>=252 and PAL[i].min()<120)])
def rot(p,ax,deg):
    t=np.radians(deg); c,s=np.cos(t),np.sin(t); x,y,z=p[...,0],p[...,1],p[...,2]
    return np.stack({'x':(x,c*y-s*z,s*y+c*z),'y':(c*x+s*z,y,-s*x+c*z),'z':(c*x-s*y,s*x+c*y,z)}[ax],-1)
L=lambda *a:np.array(a,float); norm=lambda v:np.sqrt((v**2).sum(-1))
def box(p,b,r=.05): q=np.abs(p)-(L(*b)-r); return norm(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def cyl(p,R,h,r=.03): q=np.stack([np.hypot(p[...,0],p[...,2])-R+r,np.abs(p[...,1])-h+r],-1); return np.minimum(q.max(-1),0)+norm(np.maximum(q,0))-r
def cone(p,R0,R1,h,r=.03): k=np.clip((p[...,1]/h+1)/2,0,1); return (np.maximum(np.hypot(p[...,0],p[...,2])-(R0*(1-k)+R1*k),np.abs(p[...,1])-h)-r)*.8
def tore(p,R,r): return np.hypot(np.hypot(p[...,0],p[...,2])-R,p[...,1])-r
def barre(p,a,b,r): a,b=L(*a),L(*b); d=b-a; t=np.clip(((p-a)@d)/(d@d),0,1); return norm(p-a-t[...,None]*d)-r
def boule(p,c,r): return norm(p-L(*c))-r
def bruit(p,s):
    g=np.random.default_rng(s).random((18,18,18)); q=(p*2.6+9)%17; i=q.astype(int); f=q-i; o=0
    for a in (0,1):
        for b in (0,1):
            for c in (0,1): o=o+g[i[...,0]+a,i[...,1]+b,i[...,2]+c]*np.abs(1-a-f[...,0])*np.abs(1-b-f[...,1])*np.abs(1-c-f[...,2])
    return o
def rendu(nom,scene,taille=64,vue=(-28,-32),ech=1.5,seed=1,sale=.35,haut=1.0,fin=4):
    """scene(p) rend une liste de (distance, couleur, brillance)"""
    Z=fin; n=taille*Z; u=(np.arange(n)+.5)/n*2-1; H=int(round(taille*haut)); v=u[(n-H*Z)//2:(n-H*Z)//2+H*Z]; X,Y=np.meshgrid(u*ech,-v*ech); o=np.stack([X,Y,np.full_like(X,4.)],-1); d=L(0,0,-1.)
    M=lambda q:rot(rot(q,'x',vue[0]),'y',vue[1]); f=lambda q:np.min([k[0] for k in scene(M(q))],0); t=np.zeros_like(X)
    for _ in range(90): t=t+np.clip(f(o+t[...,None]*d),-.05,.4)*.85
    p=o+t[...,None]*d; touche=(f(p)<.012)&(t<7.5); e=.012; nm=np.stack([f(p+L(*(e*np.eye(3)[k])))-f(p-L(*(e*np.eye(3)[k]))) for k in range(3)],-1); nm/=np.maximum(norm(nm),1e-6)[...,None]
    s=scene(M(p)); D=np.stack([k[0] for k in s],0); w=D.argmin(0); C=np.stack([np.broadcast_to(np.asarray(k[1],float),X.shape+(3,)) for k in s],0); G=np.array([k[2] for k in s])[w]; c=np.take_along_axis(C,w[None,...,None],0)[0]
    l=L(-.55,.75,.62); l/=norm(l); dif=np.clip((nm@l),0,1); ombre=np.ones_like(X); q=.06
    for _ in range(22): h=f(p+nm*.03+l*q); ombre=np.minimum(ombre,np.clip(9*h/q,0,1)); q+=.09
    hv=l+L(0,0,1.); hv/=norm(hv); spe=np.clip(nm@hv,0,1)**(14+30*G); ao=np.clip(f(p+nm*.14)/.14,0,1)*.5+.5; b=bruit(M(p),seed); fin=bruit(M(p)*2.7,seed+1)
    c=c*(1-sale*np.clip((b-.42)*2.2,0,1)[...,None]*.6)+L(70,50,30)*(sale*np.clip((b-.42)*2.2,0,1)*.6)[...,None]; k=(.20+.86*dif*ombre)*ao*(.90+.2*fin); c=c*k[...,None]+255*(spe*G*ombre*.75)[...,None]
    a=touche.reshape(H,Z,taille,Z).mean((1,3)); c=(c*touche[...,None]).reshape(H,Z,taille,Z,3).sum((1,3))/np.maximum(touche.reshape(H,Z,taille,Z).sum((1,3)),1)[...,None]; c=np.clip(c,0,255); m=a>.45
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=c[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; dist=((PAL[LIB][None,None]-c[:,:,None])**2*L(3,5,2)).sum(-1); ix=np.where(m,LIB[dist.argmin(-1)],0).astype(np.uint8); h,wd=ix.shape
    open(OUT+'/'+nom+'.frm','wb').write(struct.pack('>IHHH6h6h6II',4,10,0,1,*([0]*18),12+h*wd)+struct.pack('>HHIhh',wd,h,h*wd,0,0)+ix.tobytes()); return ix
FER,CHROME,BOIS,CUIVRE,NOIR,GOMME=(120,120,124),(186,190,196),(122,76,40),(178,106,54),(44,42,44),(50,48,50)
def casserole(p):
    pot=np.maximum(cone(p,.62,.78,.30),-cone(p-L(0,.12,0),.56,.72,.30)); m=barre(p,(.74,.20,0),(1.62,.34,0),.075); return [(pot,FER,.45),(m,NOIR,.2),(boule(p,(1.60,.335,0),.10),NOIR,.2),(tore(p-L(0,.29,0),.77,.035),(150,150,152),.6),(boule(p,(.62,.02,.42),.13),(98,96,98),.3)]
def grille_pain(p):
    c=np.maximum(box(p,(.92,.52,.46),.20),-np.minimum(box(p-L(0,.5,.16),(.66,.36,.07),.02),box(p-L(0,.5,-.16),(.66,.36,.07),.02))); pain=box(p-L(-.05,.44,.16),(.50,.26,.05),.05)
    return [(c,CHROME,.95),(pain,(196,140,74),.05),(box(p-L(0,-.54,0),(.94,.07,.48),.04),NOIR,.2),(box(p-L(.98,.12,0),(.09,.05,.12),.03),NOIR,.3),(boule(p,(.95,-.22,.16),.08),(150,40,30),.4)]
def tampon(p): return [(cyl(p-L(0,-.62,0),.50,.13),BOIS,.15),(cyl(p-L(0,-.80,0),.47,.05),(120,26,24),.1),(barre(p,(0,-.5,0),(0,.36,0),.14),BOIS,.35),(boule(p,(0,.58,0),.29),(146,92,48),.5),(tore(p-L(0,-.46,0),.17,.05),CUIVRE,.7)]
def joint(p): return [(tore(p*L(1,1.15,1),.66,.20),GOMME,.30),(tore(p-L(0,.17,0),.66,.03),(86,82,82),.2)]
def bouton(p):
    t=cyl(p,.78,.10,.05)
    for a,b in ((.2,.2),(-.2,.2),(.2,-.2),(-.2,-.2)): t=np.maximum(t,-cyl(p-L(a,0,b),.095,.4))
    return [(t,CUIVRE,.8),(tore(p-L(0,.09,0),.68,.065),(196,122,66),.9)]
def alliance(p):   # l'anneau de Madame Adler : mince, use d'un cote
    q=p*L(1,1,1); a=np.arctan2(q[...,2],q[...,0]); mince=.085-.028*np.clip(np.cos(a-.6),0,1); d=np.hypot(np.hypot(q[...,0],q[...,2])-.62,q[...,1]*.72)-mince; return [(d,(198,156,72),1.05)]
def reveil(p):
    q=rot(p,'x',90); face=np.where((np.hypot(p[...,0],p[...,1])<.50)[...,None],L(224,216,190),L(*CHROME)); a=np.abs(np.degrees(np.arctan2(p[...,0],p[...,1]))%30-15)>12.5; face=np.where((a&(np.hypot(p[...,0],p[...,1])>.38)&(np.hypot(p[...,0],p[...,1])<.47))[...,None],L(40,36,34),face)
    return [(cyl(q,.60,.24,.05),face,.35),(tore(q-L(0,-.22,0),.57,.05),CHROME,.9),(barre(p,(0,0,.27),(.02,.34,.27),.028),NOIR,.1),(barre(p,(0,0,.27),(.22,-.10,.27),.032),NOIR,.1),(boule(p,(-.34,.70,0),.21),(170,150,96),.8),(boule(p,(.34,.70,0),.21),(170,150,96),.8),(barre(p,(0,.60,0),(0,.92,0),.04),FER,.5),(barre(p,(-.12,.92,0),(.12,.92,0),.035),FER,.5),(barre(p,(-.32,-.48,.05),(-.46,-.78,.14),.055),FER,.5),(barre(p,(.32,-.48,.05),(.46,-.78,.14),.055),FER,.5)]
def doigt(p):
    serv=box(p-L(-.42,-.05,0),(.58,.30,.36),.14); return [(barre(p,(-.3,0,0),(.42,.04,0),.17),(196,142,112),.12),(barre(p,(.42,.04,0),(.86,-.02,0),.15),(200,148,118),.12),(tore(rot(p-L(.42,.05,0),'z',90),.14,.035),(168,112,88),.05),(box(p-L(.93,.09,0),(.09,.03,.09),.03),(222,196,176),.5),(serv,(204,198,184),.05),(boule(p,(.10,.12,.10),.17),(128,22,18),.35)]
def bocal(p):
    ong=np.minimum.reduce([box(rot(p-L(*c),'y',a),(.17,.035,.09),.03) for c,a in (((-.2,-.5,.42),20),((.2,-.42,.44),70),((0,-.2,.5),-30),((-.3,-.12,.38),50),((.28,-.08,.40),10),((.05,.1,.48),100),((-.18,.16,.44),-10))])
    return [(cyl(p-L(0,-.1,0),.52,.62,.10),(96,206,84),.95),(ong,(214,250,150),.2),(cyl(p-L(0,.66,0),.46,.13,.04),(132,118,92),.6),(tore(p-L(0,.52,0),.50,.05),(150,220,140),.9)]
def piece(p): return [(cyl(p,.74,.07,.03),(176,172,160),.95),(tore(p-L(0,.07,0),.66,.045),(196,192,180),.9),(cyl(p-L(-.04,.09,.02),.26,.03,.02),(196,190,176),.8),(barre(p,(.02,.09,.2),(.12,.09,.42),.09),(190,184,170),.8)]
def enveloppe(p):
    NUIT=(44,44,50); r=[(box(p,(1.0,.05,.64),.03),NUIT,.25)]
    for a in ((-1,-1),(1,-1)): r.append((barre(p,(a[0]*.96,.05,-.60),(0,.075,.10),.022),(92,92,102),.4))
    for a in (-1,1): r.append((barre(p,(a*.96,.05,.60),(a*.26,.055,.06),.012),(70,70,80),.3))
    return r+[(cyl(p-L(0,.09,.10),.20,.035,.02),(206,166,44),.9),(tore(p-L(0,.12,.10),.13,.022),(60,78,140),.6)]
def hecate(p):
    """Le fusil de precision de la RNC, d'apres le PGM Hecate II : frein de bouche a trou, canon lourd, lunette, chargeur droit, bipied, crosse en tubes avec sa bequille. La bouche est a gauche."""
    A,G,S,T=(66,68,74),(92,94,100),(40,41,45),(126,104,70); y=L(0,1,0)
    r=[(np.maximum(box(p-L(-1.26,.05,0),(.085,.062,.058),.02),-barre(p,(-1.27,.05,-.2),(-1.27,.05,.2),.034)),G,.6),(barre(p,(-1.18,.05,0),(-.30,.05,0),.036),A,.7)]
    for x in (-1.02,-.86,-.70,-.54): r.append((barre(p,(x-.05,.074,.016),(x+.05,.074,.016),.011),(24,24,26),.2))
    r+=[(box(p-L(-.20,.045,0),(.125,.062,.056),.02),T,.15),(box(p-L(.17,.045,0),(.27,.074,.062),.02),A,.5),(box(p-L(.08,.135,0),(.30,.018,.034),.006),S,.4),(barre(p,(.20,.075,.058),(.36,.075,.058),.016),(28,28,30),.3)]
    r+=[(barre(p,(-.12,.285,0),(.42,.285,0),.040),S,.75),(barre(p,(-.30,.285,0),(-.17,.285,0),.068),S,.8),(barre(p,(.40,.285,0),(.50,.285,0),.054),S,.7),(boule(p,(-.352,.285,0),.052),(96,60,120),1.),(cyl(p-L(.13,.355,0),.042,.035,.01),G,.6),(barre(p,(.13,.285,.03),(.13,.285,.085),.034),G,.6)]
    for x in (.0,.29): r.append((box(p-L(x,.20,0),(.026,.060,.044),.01),A,.5))
    r+=[(box(rot(p-L(.05,-.125,0),'z',-7),(.092,.115,.042),.015),S,.5),(barre(p,(.42,-.02,0),(.49,-.24,0),.050),S,.25),(tore(rot(p-L(.31,-.075,0),'x',90),.062,.011),A,.5),(barre(p,(.31,-.03,0),(.30,-.09,0),.010),G,.5)]
    r+=[(barre(p,(.40,.05,0),(1.04,.04,0),.034),A,.6),(barre(p,(.55,-.03,0),(1.04,-.13,0),.022),A,.6),(box(p-L(1.08,-.035,0),(.030,.150,.048),.015),S,.2),(box(p-L(.80,.115,0),(.150,.034,.042),.015),T,.15),(barre(p,(1.00,-.15,0),(1.00,-.30,0),.019),G,.5),(boule(p,(1.00,-.31,0),.032),S,.3)]
    r+=[(barre(p,(.34,.05,.06),(.38,.03,.15),.014),G,.8),(boule(p,(.39,.01,.17),.030),S,.7)]
    for z in (-1,1): r+=[(barre(p,(-.29,.0,z*.03),(-.35,-.36,z*.17),.018),A,.5),(boule(p,(-.352,-.375,z*.175),.030),S,.3)]
    return r
def douille(p,sale=True):
    """Une douille de .223 : corps, epaule, collet ouvert, gorge et culot. Des encoches au couteau pres du culot."""
    c=(150,112,54) if sale else (178,138,70); d=np.minimum.reduce([cyl(p-L(0,-.18,0),.200,.52,.02),cone(p-L(0,.42,0),.200,.125,.09,.01),cyl(p-L(0,.62,0),.122,.14,.01)]); d=np.maximum(d,-cyl(p-L(0,.70,0),.092,.14,.01)); d=np.maximum(d,-tore(p-L(0,-.62,0),.205,.026)); return d,c
def douilles(p):
    r=[]
    for k,(x,y,z,a,b) in enumerate(((-.62,-.30,.35,84,20),(-.20,-.32,.62,96,-35),(.34,-.30,.48,88,60),(.72,-.32,.05,92,-10),(-.70,-.32,-.30,86,-60),(.10,-.02,.12,80,35),(-.28,-.04,-.10,98,-15),(.42,-.32,-.45,90,80))):
        q=rot(rot(p-L(x,y,z),'y',b),'z',a); d,c=douille(q); d=np.minimum.reduce([d]); 
        for n in range(k+1): d=np.maximum(d,-box(q-L(0,-.52+.075*n,.20),(.16,.012,.03),.004))
        r.append((d,tuple(int(v*(.84+.05*(k%5))) for v in c),.55))
    return r+[(box(p-L(0,-.60,0),(1.10,.07,.80),.06)+.03*np.sin(p[...,0]*7)*np.sin(p[...,2]*6),(124,112,92),.02)]
def neuvieme(p): d,c=douille(p,False); return [(d,c,.8)]
def oeuf(p,c,r): q=p-L(*c); k0=norm(q/L(*r)); k1=norm(q/L(*r)/L(*r))+1e-9; return k0*(k0-1)/k1
def fondre(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def casque(p):
    """Le casque des Rangers de la RNC : coque noire cabossee, masque a gaz a deux verres rouges, cartouche de filtre au menton, deux filtres sur les joues, et le col du manteau."""
    N,A,G,C,K=(78,76,72),(104,98,88),(58,56,54),(118,84,54),(112,96,66); z=lambda q:rot(q,'x',90); r=[]; m=L(np.array(1.),1.,1.) if False else None; s=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)
    coque=oeuf(p,(0,.26,-.06),(.76,.62,.82)); coque=np.maximum(coque,-(p[...,1]+.02+.10*p[...,2])); bord=np.maximum(np.maximum(oeuf(p,(0,.26,-.06),(.84,.70,.92)),-(p[...,1]+.03+.10*p[...,2])),p[...,1]-.12+.10*p[...,2]); crete=np.maximum(np.maximum(oeuf(p,(0,.26,-.06),(.80,.67,.87)),np.abs(p[...,0])-.10),-(p[...,1]-.40)); ecaille=np.where((bruit(p*2.4,31)*.6+bruit(p*5.,32)*.4>.60)[...,None],L(120,112,98),np.where((bruit(p*1.6,33)>.62)[...,None],L(66,52,40),L(*N))); r+=[(coque,ecaille,.32),(bord,A,.35),(crete,A,.35)]
    face=fondre(oeuf(p,(0,-.18,.22),(.60,.60,.56)),oeuf(p,(0,-.52,.34),(.40,.34,.44)),.12); face=np.maximum(face,p[...,1]-.20); r.append((face,G,.30)); r.append((np.maximum(np.maximum(oeuf(p,(0,-.18,.22),(.64,.64,.60)),np.abs(p[...,1]-.17)-.045),-(p[...,2]-.1)),A,.35))   # la charniere du masque
    e=s-L(.27,-.06,.72); e=rot(e,'y',-20); e=rot(e,'x',6); r+=[(cyl(z(e),.215,.10,.03),(60,58,56),.45),(tore(z(e-L(0,0,.10)),.195,.045),(104,98,90),.6),(oeuf(e,(0,0,.06),(.165,.165,.085)),(214,30,18),1.0)]
    q=p-L(0,-.52,.80); q=rot(q,'x',14); r+=[(cyl(z(q),.225,.17,.04),(70,68,64),.4),(tore(z(q-L(0,0,.16)),.185,.035),(112,104,92),.6),(cyl(z(q-L(0,0,.13)),.16,.06,.02),(34,33,33),.2)]
    for k in (-.09,0,.09): r.append((barre(q,(-.12,k,.20),(.12,k,.20),.016),(92,86,78),.4))
    j=s-L(.50,-.48,.40); j=rot(j,'y',-52); r+=[(cyl(z(j),.165,.13,.03),(82,80,72),.4),(tore(z(j-L(0,0,.12)),.135,.028),(116,106,90),.5)]
    r.append((barre(s,(.60,.02,.05),(.52,-.44,.10),.05),(70,54,38),.1)); r.append((oeuf(s,(.76,.12,-.05),(.09,.20,.20)),A,.35))                                         # la sangle, et la charniere du casque
    col=np.maximum(np.abs(np.hypot(p[...,0],p[...,2]+.02)-(.74+.16*np.clip(-p[...,1]-.6,0,1)))-.055,np.abs(p[...,1]+.86)-.20-.10*np.abs(p[...,0])); col=np.maximum(col,-(boule(p*L(1,1.,1),(0,-.62,1.02),.40))); r.append((col*.8,C,.12)); r.append((np.maximum(np.abs(p[...,1]+1.06)-.07,np.hypot(p[...,0],p[...,2])-.86),(66,46,30),.08))
    return r
def sonique(p0):
    """Le tournevis du Docteur, d'apres des photos de la replique : la griffe d'acier ouverte sur deux billes vertes, la cage de cuivre et d'argent, la bague, la poignee de cuir noir, le manche d'ivoire jauni, le pommeau de cuivre."""
    p=rot(p0,'z',52); A,C,N,I=(184,188,192),(176,104,58),(38,36,40),(214,186,112); V=(28,150,104)
    r=[(boule(p,(0,1.20,.0),.115),V,1.),(boule(p,(0,1.04,0),.10),V,.9),(barre(p,(0,.62,0),(0,1.0,0),.045),(150,154,158),.9)]
    for k in range(4):
        q=rot(p,'y',90*k+45); r+=[(barre(q,(.13,.52,0),(.30,.84,0),.040),A,.9),(barre(q,(.30,.84,0),(.25,1.12,0),.034),A,.9),(barre(q,(.25,1.12,0),(.36,1.20,0),.026),A,.8)]
    r+=[(cyl(p-L(0,.50,0),.165,.050,.02),A,.9),(cyl(p-L(0,.20,0),.105,.28,.02),(26,70,54),.7)]
    for k in range(3): q=rot(p,'y',120*k+20); r+=[(box(q-L(.140,.20,0),(.030,.27,.075),.015),C,.7),(box(rot(p,'y',120*k+80)-L(.146,.22,0),(.026,.24,.060),.012),A,.85)]
    r+=[(cyl(p-L(0,-.10,0),.20,.045,.02),C,.85),(tore(p-L(0,-.17,0),.155,.035),C,.8)]
    h=np.clip((p[...,1]+.62)/.42,0,1); r.append(((np.maximum(np.hypot(p[...,0],p[...,2])-(.135+.065*np.sin(h*np.pi)+.006*np.sin(p[...,1]*70)),np.abs(p[...,1]+.41)-.22))*.8,N,.18))
    r+=[(cyl(p-L(0,-.66,0),.165,.035,.02),C,.85),(cone(p-L(0,-.94,0),.105,.140,.25,.02),I,.45),(cyl(p-L(0,-1.22,0),.150,.030,.02),C,.85),(tore(p-L(0,-1.29,0),.105,.050),C,.8),(boule(p*L(1,1.3,1),(0,-1.38*1.3,0),.125),C,.85)]
    return r
def clef(p):
    """La cle de la cabine : une cle de porte ordinaire, trop usee pour son age, au bout d'un cordon."""
    A=(176,172,160); r=[(np.maximum(np.abs(np.hypot(p[...,0]*.92,p[...,1]-.62)-.30)-.115,np.abs(p[...,2])-.055),A,.8),(box(p-L(0,-.22,0),(.085,.62,.050),.02),A,.8),(box(p-L(0,.24,0),(.15,.06,.062),.02),A,.7)]
    for y,w in ((-.80,.17),(-.62,.11),(-.46,.19),(-.30,.10)): r.append((box(p-L(.085+w/2,y,0),(w/2+.03,.055,.042),.012),A,.75))
    t=np.arctan2(p[...,1]-.98,p[...,0]); r.append((np.hypot(np.hypot(p[...,0]*.55,p[...,1]-1.02)-.26,p[...,2]-.05*np.sin(t*2))-.036,(112,40,40),.1)); return r
def cinqminutes(p):
    """La boite des cinq minutes : un petit coffret bleu, ferme par une ficelle, avec une etiquette."""
    B,F,E=(52,82,128),(158,124,74),(208,198,166); c=box(p,(.72,.44,.52),.05); lid=box(p-L(0,.34,0),(.76,.12,.56),.04); r=[(np.maximum(c,-(np.abs(p[...,1]-.22)-.012)),B,.25),(lid,(60,92,140),.3)]
    r+=[(np.maximum(box(p,(.79,.49,.59),.05),np.abs(p[...,0]+.05+.03*p[...,1])-.032),F,.1),(np.maximum(box(p,(.79,.49,.59),.05),np.abs(p[...,2]-.04)-.032),F,.1),(tore(rot(p-L(-.16,.52,.10),'z',22),.11,.032),F,.1),(tore(rot(p-L(.08,.52,-.02),'z',-22),.11,.032),F,.1)]
    r.append((box(rot(p-L(.34,-.06,.575),'z',-9),(.23,.13,.010),.004),E,.05)); return r
def sifflet(p0):
    """Le sifflet de Dorj : une phalange evidee, renflee aux deux bouts, avec un bec taille, une fenetre et un trou, et la ficelle coupee qui le tenait au cou."""
    p=rot(p0,'z',58); O,S,N,F=(206,190,150),(150,120,78),(30,24,20),(112,78,46); y=p[...,1]; h=np.clip((y+.95)/1.9,0,1)
    R=.205+.030*np.exp(-((y-.80)/.22)**2)+.105*np.exp(-((y+.80)/.24)**2)-.02*np.sin(h*np.pi)+.012*np.sin(y*9+p[...,0]*5)
    os_=np.maximum(np.sqrt(p[...,0]**2+(p[...,2]*1.12)**2)-R,np.abs(y)-.96)*.7; k=.16; tete=np.minimum(boule(p,(-.17,-.93,.02),.205),boule(p,(.17,-.93,.02),.205)); os_=fondre(os_,tete,k)*.9; bec=(p[...,2]*.60+(y-.92)*.80); os_=np.maximum(os_,np.where(y>.55,bec*.8,-9))
    fen=np.maximum(np.maximum(np.abs(p[...,0])-.115,np.abs(y-.36)-.085-.25*np.clip(.23-p[...,2],0,.2)),.07-p[...,2]); trou=np.maximum(np.hypot(p[...,0],y+.18)-.062,.05-p[...,2]); trou2=np.maximum(np.hypot(p[...,0]-.01,y+.46)-.055,.05-p[...,2]); creux=np.maximum(np.maximum(fen*-1,trou*-1),0)
    corps=np.maximum(np.maximum(np.maximum(os_,-fen),-trou),-trou2); r=[(corps,O,.35),(np.maximum(np.hypot(p[...,0],p[...,2])-.095,np.abs(y+.02)-.62),N,.05)]
    for k,yy in enumerate((-.62,-.67,-.72)): r.append((tore(p-L(0,yy,0)-L(0,0,0),.255+.012*k,.026),F,.1))
    r+=[(np.maximum(np.abs(np.hypot(p[...,0],p[...,2])-.245)-.010,np.abs(y-.62)-.010),S,.1),(np.maximum(np.abs(np.hypot(p[...,0],p[...,2])-.232)-.012,np.abs(y-.10)-.008),S,.1)]
    a=[(.22,-.67,.12),(.44,-.62,.20),(.60,-.42,.16),(.66,-.16,.10),(.58,.08,.12)]
    for u,v in zip(a,a[1:]): r.append((barre(p,u,v,.030),F,.1))
    b=[(-.20,-.68,.14),(-.38,-.86,.16),(-.42,-1.08,.10)]
    for u,v in zip(b,b[1:]): r.append((barre(p,u,v,.028),F,.1))
    return r
LISTE=[('bosiffle',sifflet,dict(taille=56,vue=(-14,-16),ech=1.22,sale=.42)),('boranger',casque,dict(taille=78,vue=(-7,17),ech=1.24,sale=.60,haut=1.0)),('bodouill',douilles,dict(taille=74,vue=(-42,-20),ech=1.35,sale=.45)),('boneuvi',neuvieme,dict(taille=60,vue=(-30,-20),ech=1.05,sale=.15)),('bohecate',hecate,dict(taille=196,vue=(-13,24),ech=1.42,sale=.22,haut=.44,fin=3)),('boenvelo',enveloppe,dict(taille=58,vue=(-52,-24),ech=1.15,sale=.12)),('bodoigt',doigt,dict(taille=56,vue=(-34,-30),ech=1.2,sale=.15)),('bobocal',bocal,dict(taille=60,vue=(-14,-20),ech=1.0,sale=.08)),('bopiece',piece,dict(taille=44,vue=(-52,-20),ech=1.0)),('bocasser',casserole,dict(taille=62,vue=(-34,-28),ech=1.62)),('bogrille',grille_pain,dict(taille=60,vue=(-26,-34),ech=1.35,sale=.25)),('botampon',tampon,dict(taille=50,vue=(-16,-20),ech=1.12)),('bojoint',joint,dict(taille=54,vue=(-48,-20),ech=1.05,sale=.45)),('boallian',alliance,dict(taille=40,vue=(-38,-22),ech=1.0,sale=.25)),('bobouton',bouton,dict(taille=44,vue=(-56,-18),ech=1.05)),('boreveil',reveil,dict(taille=60,vue=(12,-28),ech=1.18,sale=.3)),('bosoniqu',sonique,dict(taille=120,vue=(-14,24),ech=1.52,sale=.18,haut=1.0,fin=3)),('boclef',clef,dict(taille=56,vue=(-18,-26),ech=1.32,sale=.45)),('bocinqmi',cinqminutes,dict(taille=62,vue=(-30,-32),ech=1.12,sale=.40))]
if __name__=='__main__':
    im=[(n,rendu(n,f,**k)) for n,f,k in LISTE if len(sys.argv)<4 or n in sys.argv[3:]]
    if len(sys.argv)>2:
        W=Image.new('RGB',(len(im)*600,500),(40,60,60)); C=PAL.astype(np.uint8).copy(); C[0]=(40,60,60)
        for i,(n,a) in enumerate(im): W.paste(Image.fromarray(C[a]).resize((a.shape[1]*6,a.shape[0]*6),0),(i*600+5,5))
        W.save(sys.argv[2])
    print(len(im),'icones')
