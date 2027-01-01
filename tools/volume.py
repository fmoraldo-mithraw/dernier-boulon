#!/usr/bin/env python3
"""Photographier un volume sous l'angle du jeu : camera, lumiere, ombres portees, creux sombres, poussiere sur ce qui regarde le ciel, ombre tramee au sol.
Tout nouvel objet de decor passe par ici (voir notes/dessins.md : la perspective et l'usure d'abord). x suit l'axe x du jeu (24 a droite, 6 en haut), y l'axe y (16 a droite, 12 en bas), z le haut ; une unite = un pixel.
La face qu'on voit a droite regarde vers +y, celle de gauche vers -x. Un personnage fait 60 de haut.
  scene(p) -> [(matiere, distance)...] ; matieres {n : f(p, normale, N) -> (couleurs, brillance)} ; N : des bruits deja calcules (n1 moyen, n2 large, n3 fin, run en coulures)
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import noise,quant,frm,ROOT
EL=np.radians(25.7); T1=np.radians(30)
class N: pass
RUST=np.array([104,56,32.])
def axes():
    s,c=np.sin(EL),np.cos(EL); ex=np.array([np.cos(T1),np.sin(T1)]); ey=np.array([np.sin(T1),-np.cos(T1)]); right=np.array([ex[0],ey[0],0.]); far=np.array([ex[1],ey[1],0.]); return right,far,far*s+np.array([0,0,c]),far*c-np.array([0,0,s])
def march(near,o,look,far=300,steps=150,k_=.78):
    t=np.zeros(len(o)); live=np.arange(len(o)); hit=np.zeros(len(o),bool)
    for _ in range(steps):
        p=o[live]+t[live,None]*look; v=near(p); t[live]+=v*k_; done=v<.05; hit[live[done]]=True; live=live[~done&(t[live]<far)]
        if len(live)==0: break
    return t,hit
def render(scene,mats,W,H,ax,ay,seed=1,n=4,light=(-.50,.52,.70),bump=.20,dust=.5,dusty=(100,90,74),shadow=48,amb=.26,sun=1.04,glow=None,foot=None,depth=(150,300)):
    right,far,up,look=axes(); light=np.array(light,float); light/=np.linalg.norm(light); X,Y=np.meshgrid((np.arange(W*n)+.5)/n-ax,(np.arange(H*n)+.5)/n-ay); near=lambda p: np.min([d for _,d in scene(p)],0)
    o=X.ravel()[:,None]*right-Y.ravel()[:,None]*up-look*depth[0]; t,hit=march(near,o,look,depth[1]); h=np.where(hit)[0]; p=o[h]+t[h,None]*look; S=scene(p); kind=np.array([m for m,_ in S])[np.stack([d for _,d in S]).argmin(0)]
    e=.2; g=np.stack([near(p+np.eye(3)[i]*e)-near(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9; flat=g.copy(); x,y,z=p.T
    b=N(); b.n1=noise(x,y,z,1.5,seed); b.n2=noise(x,y,z,4.6,seed+1); b.n3=noise(x,y,z,.7,seed+2); b.run=noise(x*1.2,y*1.2,z*.11,1.3,seed+3); b.big=noise(x,y,z,11,seed+4)
    if bump: g=g+bump*np.stack([b.n3-.5,noise(x,y,z,.7,seed+5)-.5,noise(x,y,z,.7,seed+6)-.5],1); g/=np.linalg.norm(g,axis=1)[:,None]
    col=np.zeros((len(h),3)); shine=np.zeros(len(h))
    for m,f in mats.items():
        k=kind==m
        if k.any():
            q=N(); [setattr(q,a,getattr(b,a)[k]) for a in ('n1','n2','n3','run','big')]; c,s=f(p[k],flat[k],q); col[k]=c; shine[k]=s
    sh=np.ones(len(h)); q=np.full(len(h),.7)
    for _ in range(26): v=near(p+flat*.4+q[:,None]*light); sh=np.minimum(sh,np.clip(5*v/q,0,1)); q+=np.clip(v,.4,5)
    ao=.5*np.clip(near(p+flat*2.6)/2.6,0,1)+.5*np.clip(near(p+flat*.9)/.9,0,1); du=np.clip(flat[:,2]-.4,0,1)*(.3+.7*b.n2)*dust*2; col=col*(1-np.clip(du,0,.8)[:,None]*.6)+np.array(dusty,float)*np.clip(du,0,.8)[:,None]*.6
    dif=np.clip(g@light,0,1)*sh; half=light-look; half/=np.linalg.norm(half); spec=np.clip(g@half,0,1)**22*sh*shine; l=(amb+.18*(.5+.5*g[:,2]))*(.3+.7*ao)+sun*dif*(.5+.5*ao); out=col*l[:,None]+spec[:,None]*np.array([184,176,154])+(b.n3[:,None]-.5)*11
    if glow is not None: gl,gc=glow(p,kind,b); out=out*(1-gl[:,None])+gc*gl[:,None]
    big=np.zeros((H*n*W*n,3)); al=np.zeros(H*n*W*n); big[h]=out; al[h]=1; big=big.reshape(H,n,W,n,3).sum((1,3)); al=al.reshape(H,n,W,n).sum((1,3)); on=al>=n*n*.42; rgb=big/np.maximum(al,1)[...,None]
    if shadow:
        s=np.sin(EL); gx,gy=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); f=gx.ravel()[:,None]*right-(gy.ravel()/s)[:,None]*far; q=np.full(W*H,1.); best=np.full(W*H,9.)
        for _ in range(34): v=near(f+q[:,None]*light); best=np.minimum(best,v/q*7); q+=np.clip(v,.6,6)
        sd=((best<.5)&(np.linalg.norm(f,axis=1)<shadow)).reshape(H,W)&(np.add.outer(np.arange(H),np.arange(W))%2==0)&~on; rgb[sd]=[15,14,13]; on=on|sd
        if foot is not None: k,c=foot(f,gx,gy); k=k.reshape(H,W)&~on; rgb[k]=c[k.ravel()]; on=on|k
    return np.clip(rgb,0,255),on,ax,ay
def write(name,R,pal,folder='art/depot'):
    rgb,on,fx,fy=R; px=quant(rgb,on,pal); ys,xs=np.where(px>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; px=px[y0:y1,x0:x1]; frm(os.path.join(ROOT,folder,name+'.frm'),px,fx-x0,fy-1-y0); print(name,px.shape[::-1]); return px
HEX=((16,-12),(32,0),(16,12),(-16,12),(-32,0),(-16,-12))          # un pas, dans chacune des six directions
def bande(rangs,fps=10,act=0,pas=0.):
    """Un FRM a six directions. rangs[direction] = [(pixels, bas de l'image sous le pied)...]. Le jeu ADDITIONNE le decalage de chaque image : la place du pied va dans l'en-tete, une fois, et les images ne portent que ce qui change de l'une a
    l'autre (Fabien : le Directeur glissait de 66 pixels en mourant, et on cliquait a cote de lui). pas : la part d'un hexagone parcourue a chaque image, pour la marche et la course ; sans elle, le personnage n'avance pas."""
    import struct
    body=b''; off=[]; hy=[]; n=len(rangs[0])
    for s,l in enumerate(rangs):
        off.append(len(body)); hy.append(int(l[0][1])); avant=l[0][1]; fx=fy=0
        for k,(px,bas) in enumerate(l):
            x,y=(int(round(HEX[s][i]*pas*(k+1))) for i in (0,1)); body+=struct.pack('>HHIhh',px.shape[1],px.shape[0],px.size,x-fx,int(bas-avant)+y-fy)+px.astype(np.uint8).tobytes(); fx,fy,avant=x,y,bas
    return struct.pack('>IHHH',4,fps,act,n)+struct.pack('>6h',*[0]*6)+struct.pack('>6h',*hy)+struct.pack('>6I',*off)+struct.pack('>I',len(body))+body
def sheet(made,pal,path,bg=(86,74,58),z=5,W=1700):
    from PIL import Image
    im=Image.new('RGB',(W,1400),bg); x=y=10; hh=0
    for px in made:
        g=Image.fromarray(np.where(px[...,None]>0,pal[px],bg).astype(np.uint8)); k=min(z,max(1,520//max(g.size)));
        if x+g.width*k+g.width>W: x=10; y+=hh+14; hh=0
        im.paste(g.resize((g.width*k,g.height*k),0),(x,y)); im.paste(g,(x+g.width*k+4,y)); x+=g.width*(k+1)+22; hh=max(hh,g.height*k)
    im.crop((0,0,W,y+hh+10)).save(path)
def ink(lines,size,font=None,pad=0):
    """Un texte en masque (hauteur x largeur, 0 a 1), pour le peindre sur une face."""
    from PIL import Image,ImageDraw,ImageFont
    p=next(q for q in (font or '','C:/Windows/Fonts/arialbd.ttf','/mnt/c/Windows/Fonts/arialbd.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if q and os.path.exists(q)); f=ImageFont.truetype(p,size); w=int(max(f.getlength(l) for l in lines))+2*pad; h=int(size*1.12*len(lines))+2*pad; im=Image.new('L',(w,h)); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines): d.text(((w-f.getlength(l))/2,pad+i*size*1.12-size*.08),l,font=f,fill=255)
    return np.asarray(im)/255.
def lit(mask,u,v):
    """u, v de 0 a 1 (v vers le bas) -> encre"""
    h,w=mask.shape; i=np.clip((v*h).astype(int),0,h-1); j=np.clip((u*w).astype(int),0,w-1); return np.where((u>=0)&(u<1)&(v>=0)&(v<1),mask[i,j],0)
