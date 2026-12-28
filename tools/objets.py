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
def rendu(nom,scene,taille=64,vue=(-28,-32),ech=1.5,seed=1,sale=.35):
    """scene(p) rend une liste de (distance, couleur, brillance)"""
    Z=4; n=taille*Z; u=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(u*ech,-u*ech); o=np.stack([X,Y,np.full_like(X,4.)],-1); d=L(0,0,-1.)
    M=lambda q:rot(rot(q,'x',vue[0]),'y',vue[1]); f=lambda q:np.min([k[0] for k in scene(M(q))],0); t=np.zeros_like(X)
    for _ in range(90): t=t+np.clip(f(o+t[...,None]*d),-.05,.4)*.85
    p=o+t[...,None]*d; touche=(f(p)<.012)&(t<7.5); e=.012; nm=np.stack([f(p+L(*(e*np.eye(3)[k])))-f(p-L(*(e*np.eye(3)[k]))) for k in range(3)],-1); nm/=np.maximum(norm(nm),1e-6)[...,None]
    s=scene(M(p)); D=np.stack([k[0] for k in s],0); w=D.argmin(0); C=np.stack([np.broadcast_to(np.asarray(k[1],float),X.shape+(3,)) for k in s],0); G=np.array([k[2] for k in s])[w]; c=np.take_along_axis(C,w[None,...,None],0)[0]
    l=L(-.55,.75,.62); l/=norm(l); dif=np.clip((nm@l),0,1); ombre=np.ones_like(X); q=.06
    for _ in range(22): h=f(p+nm*.03+l*q); ombre=np.minimum(ombre,np.clip(9*h/q,0,1)); q+=.09
    hv=l+L(0,0,1.); hv/=norm(hv); spe=np.clip(nm@hv,0,1)**(14+30*G); ao=np.clip(f(p+nm*.14)/.14,0,1)*.5+.5; b=bruit(M(p),seed); fin=bruit(M(p)*2.7,seed+1)
    c=c*(1-sale*np.clip((b-.42)*2.2,0,1)[...,None]*.6)+L(70,50,30)*(sale*np.clip((b-.42)*2.2,0,1)*.6)[...,None]; k=(.20+.86*dif*ombre)*ao*(.90+.2*fin); c=c*k[...,None]+255*(spe*G*ombre*.75)[...,None]
    a=touche.reshape(taille,Z,taille,Z).mean((1,3)); c=(c*touche[...,None]).reshape(taille,Z,taille,Z,3).sum((1,3))/np.maximum(touche.reshape(taille,Z,taille,Z).sum((1,3)),1)[...,None]; c=np.clip(c,0,255); m=a>.45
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
LISTE=[('boenvelo',enveloppe,dict(taille=58,vue=(-52,-24),ech=1.15,sale=.12)),('bodoigt',doigt,dict(taille=56,vue=(-34,-30),ech=1.2,sale=.15)),('bobocal',bocal,dict(taille=60,vue=(-14,-20),ech=1.0,sale=.08)),('bopiece',piece,dict(taille=44,vue=(-52,-20),ech=1.0)),('bocasser',casserole,dict(taille=62,vue=(-34,-28),ech=1.62)),('bogrille',grille_pain,dict(taille=60,vue=(-26,-34),ech=1.35,sale=.25)),('botampon',tampon,dict(taille=50,vue=(-16,-20),ech=1.12)),('bojoint',joint,dict(taille=54,vue=(-48,-20),ech=1.05,sale=.45)),('bobouton',bouton,dict(taille=44,vue=(-56,-18),ech=1.05)),('boreveil',reveil,dict(taille=60,vue=(12,-28),ech=1.18,sale=.3))]
if __name__=='__main__':
    im=[(n,rendu(n,f,**k)) for n,f,k in LISTE]
    if len(sys.argv)>2:
        W=Image.new('RGB',(len(im)*400,400),(40,60,60)); C=PAL.astype(np.uint8).copy(); C[0]=(40,60,60)
        for i,(n,a) in enumerate(im): W.paste(Image.fromarray(C[a]).resize((a.shape[1]*6,a.shape[0]*6),0),(i*400+5,5))
        W.save(sys.argv[2])
    print(len(im),'icones')
