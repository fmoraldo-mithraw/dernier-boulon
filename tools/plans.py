#!/usr/bin/env python3
"""Les plans de ville : l'image qui accueille le joueur quand il entre dans un lieu qui a plusieurs cartes. Dans le jeu, chacune est un objet trouve sur place et photographie dans son decor, avec une vraie lumiere :
la carte postale sur la nappe de Klamath, la peau de brahmine de Modoc, la craie sur la pierre des Collines Brisees. Les notres avaient toutes le meme papier (Fabien).
  python3 tools/plans.py --traits BRUT               refait les plans au trait (art/plans) depuis les photos geantes (test/photo.py)
  python3 tools/plans.py color.pal - [apercu.png] [nom...]                -> art/<nom>.frm et art/french/<nom>.frm
"""
import sys,os
import numpy as np
from PIL import Image,ImageFilter,ImageOps
Image.MAX_IMAGE_PIXELS=None
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import noise,ink,lit,RUST,ROOT,N
from veilleur import box,tube,ring
from dinosaure import palette,cone,egg,melt
S=450
def trait(brut,name,niv=0):
    """Le plan d'une carte, au trait : ses murs et ses clotures, joints de case en case, et le bord de ses routes. Garde dans art/plans (c'est un dessin a nous)."""
    from PIL import ImageDraw
    P=[l.split(' ',6) for l in open(f'{brut}/{name}_{niv}.txt',encoding='utf-8') if l[:1].isdigit()]; W=[(int(p[2]),int(p[3])) for p in P if p[0]=='3' and int(p[1]) not in (620,621,622)]; im=Image.open(f'{brut}/{name}_{niv}.png').convert('RGB'); a=np.asarray(im.resize((im.width//8,im.height//8),Image.BOX),float); lum=a.mean(2); sat=a.max(2)-a.min(2); road=((lum>17)&(lum<62)&(sat<13))
    road=np.asarray(Image.fromarray((road*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(7)),float)/255>.5; road&=name in ('BOULON2','RIVETS','VISAVIS','ZERO','BONENT','MOTEL'); X=[x for x,_ in W]; Y=[y for _,y in W]; x0,x1,y0,y1=min(X)-220,max(X)+220,min(Y)-160,max(Y)+130; k=1400/(x1-x0); o=Image.new('L',(1400,int((y1-y0)*k))); d=ImageDraw.Draw(o); S_=set(W)
    for x,y in W:
        for dx,dy in ((48,-12),(32,24),(24,-6),(16,12),(24,-18),(24,6),(8,18)):
            if (x+dx,y+dy) in S_ or any((x+dx+a_,y+dy+b_) in S_ for a_ in (-8,0,8) for b_ in (-6,0,6)): d.line(((x-x0)*k,(y-y0)*k,(x+dx-x0)*k,(y+dy-y0)*k),fill=255,width=7)
    e=np.zeros(road.shape); e[1:-1,1:-1]=(road[1:-1,1:-1]!=road[:-2,1:-1])|(road[1:-1,1:-1]!=road[1:-1,:-2]); yy,xx=np.nonzero(e)
    if road.mean()>.004:
        for y,x in zip(yy,xx): u,v=(x*8-x0)*k,(y*8-y0)*k; d.ellipse((u-2.6,v-2.6,u+2.6,v+2.6),fill=170)
    os.makedirs(ROOT+'/art/plans',exist_ok=True); o.resize((700,o.height//2),Image.LANCZOS).save(ROOT+'/art/plans/'+name.lower()+('_%d'%niv if niv else '')+'.png'); print(name,niv,len(W))
def plan(gal,name,*_,gras=0):
    m=Image.open(ROOT+'/art/plans/'+name.lower()+'.png').convert('L'); return np.asarray(m.filter(ImageFilter.MaxFilter(2*gras+1)) if gras else m)/255.
def shoot(scene,mats,cam,to,fov,light,seed,gobo=None,amb=.16,sun=1.25,n=2,vign=.55,warm=(1.,.93,.80),cool=(.72,.80,1.),step=.8,far=260,point=False):
    """Camera en perspective ; light : une direction, ou la place d'une lampe (point=True) ; gobo(p) : ce que la lumiere traverse avant d'arriver."""
    cam=np.array(cam,float); f=np.array(to,float)-cam; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); q=(np.arange(S*n)+.5)/(S*n)*2-1; X,Y=np.meshgrid(q,-q); k=np.tan(np.radians(fov)/2); d=(f+X.ravel()[:,None]*r*k+Y.ravel()[:,None]*u*k); d/=np.linalg.norm(d,axis=1)[:,None]
    near=lambda p: np.min([v for _,v in scene(p)],0); t=np.zeros(len(d)); live=np.arange(len(d))
    for _ in range(170):
        v=near(cam+t[live,None]*d[live]); t[live]+=v*step; live=live[(v>.02)&(t[live]<far)]
        if len(live)==0: break
    p=cam+t[:,None]*d; A=scene(p); kind=np.array([m for m,_ in A])[np.stack([v for _,v in A]).argmin(0)]; e=.05; g=np.stack([near(p+np.eye(3)[i]*e)-near(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9; x,y,z=p.T
    b=N(); b.n1=noise(x,y,z,.55,seed); b.n2=noise(x,y,z,2.1,seed+1); b.n3=noise(x,y,z,.16,seed+2); b.run=noise(x,y,z,.3,seed+3); b.big=noise(x,y,z,7.,seed+4); col=np.zeros((len(p),3)); shine=np.zeros(len(p)); nn=g.copy()
    for m,fn in mats.items():
        s=kind==m
        if s.any():
            c=N(); [setattr(c,a,getattr(b,a)[s]) for a in ('n1','n2','n3','run','big')]; o=fn(p[s],g[s],c); col[s],shine[s]=o[0],o[1]
            if len(o)>2: nn[s]=nn[s]+o[2]
    nn+=.10*np.stack([b.n3-.5,noise(x,y,z,.16,seed+8)-.5,b.n3*0],1); nn/=np.linalg.norm(nn,axis=1)[:,None]
    if point: L=np.array(light,float)-p; dist=np.linalg.norm(L,axis=1); L/=dist[:,None]; fall=np.clip(1/(1+(dist/34.)**2),0,1)*2.
    else: L=np.broadcast_to(np.array(light,float)/np.linalg.norm(light),p.shape); fall=1.
    sh=np.ones(len(p)); q=np.full(len(p),.12)
    for _ in range(34): v=near(p+g*.05+q[:,None]*L); sh=np.minimum(sh,np.clip(9*v/q,0,1)); q+=np.clip(v,.08,3)
    ao=.5*np.clip(near(p+g*.9)/.9,0,1)+.5*np.clip(near(p+g*.3)/.3,0,1); gb=gobo(p,L) if gobo else 1.; dif=np.clip((nn*L).sum(1),0,1)*sh*gb*fall; h=L-d; h/=np.linalg.norm(h,axis=1)[:,None]; sp=np.clip((nn*h).sum(1),0,1)**34*sh*gb*fall*shine
    out=col*(amb*(.35+.65*ao)[:,None]*np.array(cool)+sun*(dif*(.45+.55*ao))[:,None]*np.array(warm))+sp[:,None]*np.array([255,240,205.]); out=out.reshape(S*n,S*n,3); im=out.reshape(S,n,S,n,3).mean((1,3)); yy,xx=np.mgrid[0:S,0:S]/(S/2)-1; im*=(1-vign*np.clip(np.hypot(xx,yy)-.35,0,1)**1.4)[...,None]; im=255*(1-np.exp(-im/255*1.5))*1.12; im+=np.random.RandomState(seed).normal(0,3.2,(S,S))[...,None]; return np.clip(im,0,255)
def slab(p,c,h,r=.05): return box(p,c,h,r)
def sheet_(x,y,cx,cy,a): s,c=np.sin(a),np.cos(a); u=(x-cx)*c+(y-cy)*s; v=-(x-cx)*s+(y-cy)*c; return u,v
def nut(p,c,R,h,hole,a=0.):
    """Un ecrou ou une tete a six pans, pose a plat."""
    q=p-np.array(c,float); s,k=np.sin(a),np.cos(a); x=q[:,0]*k+q[:,1]*s; y=-q[:,0]*s+q[:,1]*k; hexa=np.max([np.abs(x*np.cos(t)+y*np.sin(t)) for t in (0,np.pi/3,2*np.pi/3)],0)-R; d=np.maximum(hexa,np.abs(q[:,2])-h); d=np.maximum(d,(np.hypot(x,y)*.45+np.abs(q[:,2]))-(h+R*.40)); return np.maximum(d,hole-np.hypot(x,y)) if hole else d
# ---- 1. Dernier Boulon : l'etabli
def boulon(gal):
    A=plan(gal,'BOULON2',620,20,(.06,.08,.94,.94)); B=plan(gal,'RIVETS',620,20,(.06,.06,.94,.94)); T=ink(['LAST BOLT WORKS'],60,'C:/Windows/Fonts/STENCIL.TTF'); N47=ink(['47'],60,'C:/Windows/Fonts/segoesc.ttf'); W,H=11.6,12.4; ang=.10
    def lift(u,v): return .10+.16*np.sin(u*.33+.4)*np.sin(v*.27)+.9*np.clip((u-W+4.2)/4.2,0,1)**2*np.clip((v-H+5.)/5.,0,1)**2*1.6+.05*np.abs(np.sin(u*np.pi/ (W*.66)))
    def scene(p):
        x,y,z=p.T; o=[]; top=z-.05*(noise(x*.2,y*2.,x*0,1.,3)-.5)-.10*(np.abs((y+60)%9.-4.5)>4.38)*-1.; o.append((0,top)); u,v=sheet_(x,y,-.4,.3,ang); d=np.maximum(np.maximum(np.abs(u)-W-.5*(noise(v*.8,u*0,u*0,1.,41)-.5)-.2*(noise(v*3,u*0,u*0,1.,42)-.5),np.abs(v)-H-.5*(noise(u*.8,u*0,u*0,1.,43)-.5)-.2*(noise(u*3,u*0,u*0,1.,44)-.5)),np.abs(z-lift(u,v))-.03); o.append((1,d*.7))
        # une cle plate, posee en travers du coin
        s,c=np.sin(-.72),np.cos(-.72); a=(x-8.6)*c+(y+6.6)*s; q=-(x-8.6)*s+(y+6.6)*c; zz=z-.62; bar=np.maximum(np.maximum(np.abs(q)-(.82-.012*a),np.abs(a)-8.2),np.abs(zz)-.34+.10*np.exp(-(q/.45)**2)); h1=np.maximum(np.hypot(a-8.9,q)-2.25,np.abs(zz)-.46); h1=np.maximum(h1,-np.maximum(np.abs(q)-1.02,-(a-8.2))); h2=np.maximum(np.hypot(a+8.9,q)-1.85,np.abs(zz)-.46); h2=np.maximum(h2,.95-np.hypot(a+8.9,q)); o.append((2,np.minimum(melt(bar,h1,.35),melt(bar,h2,.35))*.8))
        o.append((3,np.min([nut(p,(-11.4,2.6,.55),1.25,.5,.72,.3),nut(p,(-13.2,5.4,.5),.95,.42,.52,.9),nut(p,(9.8,9.7,.62),1.45,.5,0,.2),tube(p,(9.8,9.7,2.0),2,.72,1.5,.1),nut(p,(3.4,-12.4,.5),1.05,.45,.6,.5)],0)*.8)); return o
    def bench(p,g,b):
        x,y,z=p.T; gr=noise(x*.16,y*2.4,x*0,1.,5); c=np.array([96,70,44])*(.40+.85*gr)[:,None]; oil=np.clip((noise(x,y,x*0,4.2,9)-.50)*4,0,1)*.7; c=c*(1-oil[:,None])+np.array([26,22,18])*oil[:,None]; cut=(np.abs(np.sin(x*1.7+y*.6+3*b.big))<.03)&(b.n2>.55); c[cut]=c[cut]*.5+np.array([120,96,64])*.4; c[np.abs((y+60)%9.-4.5)>4.36]*=.25; return c,.10+.35*oil
    def blue(p,g,b):
        x,y,z=p.T; u,v=sheet_(x,y,-.4,.3,ang); c=np.array([44,74,112])*(.80+.35*b.big)[:,None]*(.94+.12*b.n3)[:,None]; w=np.zeros(len(x))
        for M,(cx,cy,hw) in ((A,(-1.4,4.2,8.4)),(B,(1.8,-6.6,7.6))): hh=hw*M.shape[0]/M.shape[1]; w=np.maximum(w,lit(M,(u-cx+hw)/(2*hw),(cy+hh-v)/(2*hh))); fr=(np.abs(np.maximum(np.abs(u-cx)/hw,np.abs(v-cy)/hh)-1.03)<.008)&(np.maximum(np.abs(u-cx)/hw,np.abs(v-cy)/hh)<1.05); w[fr]=.8
        w=np.maximum(w,lit(T,(u+10.6)/13.,(11.6-v)/1.5)); w=np.maximum(w,.62*lit(N47,(u+10.5)/1.5,(-10.15-v)/1.25));   # un petit 47, a la main, dans le coin du bas (idee de Fabien)
        grid=((np.abs((u+50)%1.3-.65)>.625)|(np.abs((v+50)%1.3-.65)>.625))*.13; edge=np.abs(np.maximum(np.abs(u)-W+.7,np.abs(v)-H+.7))<.05; w=np.maximum(w,edge*.7); w=np.clip(w,0,1)*(.45+.75*b.n1); c=c+(np.array([206,216,214])-c)*np.clip(np.maximum(w,grid),0,1)[:,None]*.85
        fold=np.minimum(np.abs(np.abs(u)-W*.33),np.abs(v-.2)); k=fold<.10+.10*b.n2; c[k]=c[k]*.55+np.array([168,170,160])*.35; hand=np.clip((noise(x,y,x*0,2.6,21)-.56)*5,0,1)*.62; c=c*(1-hand[:,None])+np.array([30,26,22])*hand[:,None]; r=np.abs(np.hypot(u-6.4,v-7.6)-1.9); k=(r<.16+.12*b.n1); c[k]=c[k]*.55+np.array([54,36,22])*.45; old=np.clip((np.maximum(np.abs(u)/W,np.abs(v)/H)-.86)*6,0,1)*b.n2; c=c*(1-old[:,None]*.5)+np.array([150,142,116])*old[:,None]*.35; return c,.05+.25*hand
    def steel(p,g,b): c=np.array([112,108,104])*(.55+.55*b.n1)[:,None]; k=b.n2*.6+b.n1*.4>.50; c[k]=RUST*(.55+.8*b.n3[k])[:,None]*1.05; k=b.run>.66; c[k]*=.55; return c,.75
    def gobo(p,L):   # la fenetre a croisillons de l'usine
        x,y,z=p.T; t=(30-z)/L[:,2]; a=x+L[:,0]*t; q=y+L[:,1]*t; w=np.minimum(np.abs((a*.9+q*.2+80)%11-5.5)*-1+5.0,np.abs((q*.95-a*.2+80)%14-7)*-1+6.4); return .10+.90*np.clip(w*1.5,0,1)
    return shoot(scene,{0:bench,1:blue,2:steel,3:steel},(2,-22,31),(0,-.6,0),46,(-.75,.45,.75),3,gobo)
# ---- 2. Vis-a-Vis : la porte peinte des deux couleurs
def visavis(gal):
    A=plan(gal,'VISAVIS',620,20,(.03,.10,.97,.92)); B=plan(gal,'ZERO',620,20,(.05,.08,.95,.94))
    def carve(x,y):
        k=np.zeros(len(x))
        for M,(cx,cy,hw) in ((A,(-2.2,5.6,8.8)),(B,(3.2,-6.0,8.2))): hh=hw*M.shape[0]/M.shape[1]; k=np.maximum(k,lit(M,(x-cx+hw)/(2*hw),(cy+hh-y)/(2*hh)))
        return k
    div=lambda x,y: x*.94-y*.34+.35*np.sin(y*.5)   # la ligne : elle ne passe pas tout a fait au milieu
    def scene(p):
        x,y,z=p.T; pl=np.abs((x+60)%7.2-3.6); o=[(0,(z+.25*np.clip((pl-3.40)*6,0,1)+.05*(noise(x*2,y*.15,x*0,1.,7)-.5))*.8)]
        kx,ky=1.4,1.1; a=np.array([kx,ky,-.6]); tip=np.array([kx+1.5,ky+3.6,12.5]); ax=(tip-a)/np.linalg.norm(tip-a); q=p-a; t=q@ax; s=np.cross(ax,[.55,-.83,0.]); s/=np.linalg.norm(s); m=np.cross(ax,s); u=q@s; v=q@m; w=np.clip(t/7.,0,1); blade=np.maximum(np.maximum(np.abs(u)-.95*np.clip(t*.42,0,1)-.02,np.abs(v)-.15*(1-np.abs(u)/1.15)),np.maximum(-t,t-7.4)); o.append((1,blade*.7)); o.append((2,np.minimum(np.maximum(np.maximum(np.abs(u)-1.7,np.abs(v)-.42),np.abs(t-7.5)-.22),np.maximum(np.hypot(u,v*1.25)-(.80+.07*np.sin(t*3.2)),np.abs(t-10.4)-2.9))*.8))
        o.append((3,np.min([egg(p,(c,r,.12),(.55,.55,.3)) for c,r in ((-10.6,11.6),(-3.4,11.9),(3.8,11.5),(11,11.8),(-10.6,-12.4),(3.7,-12.2),(11,-12.5))],0))); return o
    def door(p,g,b):
        x,y,z=p.T; gr=noise(x*2.6,y*.16,x*0,1.,5); wood=np.array([104,80,56])*(.45+.80*gr)[:,None]; dv=div(x,y); blue=dv<0; c=np.where(blue[:,None],np.array([46,78,128.]),np.array([136,44,34.]))*(.72+.40*gr)[:,None]*(.80+.4*b.big)[:,None]; wear=.36*gr+.34*noise(x,y,x*0,1.7,13)+.30*b.n1; bare=wear>.60; c[bare]=wood[bare]; e=(wear>.565)&~bare; c[e]=c[e]*.55+np.array([150,140,120])*.25
        ln=(np.abs(dv)<.34+.16*(b.n2-.5))&(b.n1*.5+gr*.5<.62); c[ln]=np.array([190,182,160])*(.7+.35*b.n1[ln])[:,None]; k=carve(x+.10*(b.n2-.5),y+.10*(b.n1-.5)); deep=k>.42; c[deep]=np.array([176,142,96])*(.55+.6*b.n1[deep])[:,None]; e=.09; gx=carve(x+e,y)-carve(x-e,y); gy=carve(x,y+e)-carve(x,y-e); joint=np.abs((x+60)%7.2-3.6)>3.45; c[joint]*=.30; dirt=np.clip((noise(x,y,x*0,5.,17)-.52)*3,0,1)*.5; c=c*(1-dirt[:,None]); return c,.10*(~bare),np.stack([gx*1.1,gy*1.1,gx*0],1)
    def blade(p,g,b): c=np.array([150,150,150])*(.5+.6*b.n1)[:,None]; k=b.n2>.60; c[k]=RUST*.9; return c,1.
    def grip(p,g,b): return np.array([70,46,30])*(.5+.8*b.n1)[:,None],.25
    def nail(p,g,b): return RUST*(.5+.6*b.n1)[:,None],.3
    return shoot(scene,{0:door,1:blade,2:grip,3:nail},(-3,-21,30),(0,-.4,0),47,(.80,.34,.62),7,None,amb=.15,warm=(1.,.84,.62))
# ---- 3. Providence : le couvercle d'une caisse, dans l'herbe
def providence(gal):
    A=plan(gal,'PROVID',620,20,(.05,.08,.95,.94),gras=1); B=plan(gal,'PASENC',620,20,(.05,.08,.95,.94),gras=1); T=ink(['THE MANNA'],70,'C:/Windows/Fonts/STENCIL.TTF'); T2=ink(['LOT 0612   KEEP DRY','THIS SIDE UP'],40,'C:/Windows/Fonts/STENCIL.TTF'); ang=-.16; W,H=10.6,11.4
    def h(i,j,k): q=np.sin(i*127.1+j*311.7+k*74.7)*43758.5453; return q-np.floor(q)
    def grassy(p):   # un brin par carre de terre, chacun a sa facon ; aucun sous le couvercle
        x,y,z=p.T; C=.95; best=np.full(len(x),1.2); m=z<4.6; q=p[m]; X,Y=q[:,0],q[:,1]; I,J=np.floor(X/C),np.floor(Y/C); d=np.full(len(q),1.2)
        for a in (-1,0,1):
            for b in (-1,0,1):
                i,j=I+a,J+b; bx=(i+h(i,j,1))*C; by=(j+h(i,j,2))*C; u,v=sheet_(bx,by,0,0,ang); on=(np.maximum(np.abs(u)/W,np.abs(v)/H)>.985)&(h(i,j,3)<.62); H_=1.2+2.9*h(i,j,4)**1.6; t=h(i,j,5)*6.283; l=H_*(.25+.5*h(i,j,6)); e=np.stack([np.cos(t)*l,np.sin(t)*l,H_],1); s=q-np.stack([bx,by,np.full(len(bx),-.9)],1); k=np.clip((s*e).sum(1)/(e*e).sum(1),0,1); f=np.linalg.norm(s-e*k[:,None],axis=1)-.15*(1-k)-.015; d=np.where(on,np.minimum(d,f),d)
        best[m]=d; return best
    def scene(p):
        x,y,z=p.T; o=[(0,(z+.9-.35*noise(x,y,x*0,1.6,3))*.7)]; u,v=sheet_(x,y,0,0,ang); k=np.clip(((v+H)/(2*H/5)).astype(int),0,4); vc=-H+(k+.5)*(2*H/5); q=np.stack([u-.25*np.sin(k*2.3),v-vc,z-.3-.05*np.sin(k*3.)],1); o.append((1,box(q,(0,0,0),(W+.2*np.sin(k*5.),H/5-.10,.34),.10)*.8 if False else np.maximum(np.maximum(np.abs(q[:,0])-W-.25*np.sin(k*5.)-.12*np.sin(v*5),np.abs(q[:,1])-H/5+.09),np.abs(q[:,2])-.34)*.8))
        o.append((1,np.min([box(np.stack([u,v,z],1),(s*(W-1.7),0,.86),(1.05,H-.4,.26),.1) for s in (-1,1)],0))); o.append((3,np.min([egg(np.stack([u,v,z],1),(s*(W-1.7)+.35*(-1)**j,-H+(j+.5)*(2*H/5)+dv,1.14),(.2,.2,.10)) for s in (-1,1) for j in range(5) for dv in (-.9,.9)],0)))
        o.append((2,grassy(p)*.55)); return o
    def soil(p,g,b): c=np.array([84,74,44])*(.45+.7*b.n1)[:,None]; k=b.n2>.5; c[k]=np.array([70,84,40])*(.5+.7*b.n1[k])[:,None]; return c,0
    def lid(p,g,b):
        x,y,z=p.T; u,v=sheet_(x,y,0,0,ang); bat=np.abs(np.abs(u)-(W-1.7))<1.06; gr=np.where(bat,noise(u*2.6,v*.17,x*0,1.,9),noise(u*.17,v*2.6,x*0,1.,5)); c=np.array([184,152,104])*(.50+.70*gr)[:,None]*(.88+.24*b.big)[:,None]; k=np.zeros(len(x))
        for M,(cx,cy,hw) in ((A,(-.6,4.0,7.2)),(B,(1.0,-5.4,6.8))): hh=hw*M.shape[0]/M.shape[1]; k=np.maximum(k,lit(M,(u-cx+hw)/(2*hw)+.004*(b.n2-.5),(cy+hh-v)/(2*hh)))
        k=k*(~bat)*(.6+.8*b.n1)*1.25; s=np.maximum(lit(T,(u+7.4)/14.8,(10.9-v)/2.5),lit(T2,(u+7.4)/8.6,(-8.6-v)/2.1))*(~bat)*np.where(b.n1*.5+gr*.5<.64,1,.45); c=c*(1-.80*s[:,None])+np.array([124,34,26])*.80*s[:,None]*(.7+.4*gr)[:,None]; c=c*(1-np.clip(k,0,1)[:,None]*.80)+np.array([24,22,22])*np.clip(k,0,1)[:,None]*.8; rain=np.clip((noise(x,y,x*0,4.,19)-.54)*3,0,1)*.35; c=c*(1-rain[:,None]); return c,.05
    def grass(p,g,b): x,y,z=p.T; dry=(noise(x,y,x*0,3.4,23)>.52); c=np.where(dry[:,None],np.array([176,160,84.]),np.array([104,132,54.]))*(.62+.18*np.clip(z,0,4))[:,None]; return c,.05
    def nail(p,g,b): return np.array([90,84,80])*(.6+.6*b.n1)[:,None],.6
    def gobo(p,L):   # les feuilles d'un arbre
        x,y,z=p.T; t=(26-z)/L[:,2]; a=x+L[:,0]*t; q=y+L[:,1]*t; f=noise(a,q,a*0,2.7,31)*.6+noise(a,q,a*0,1.15,32)*.4; return .34+.66*np.clip((f-.42)*9+.35,0,1)
    return shoot(scene,{0:soil,1:lid,2:grass,3:nail},(3,-21,30),(0,.2,0),47,(.5,.62,.85),11,gobo,amb=.42,sun=2.5,vign=.45,warm=(1.,.95,.76),step=.7)
# ---- 4. Depotville : le capot
def depot(gal):
    M=[(plan(gal,'DEPOT1',560,20,(.05,.05,.97,.95),gras=2),(-3.4,-7.0,7.8)),(plan(gal,'DEPOT2',560,20,(.02,.03,.98,.97),gras=2),(-2.0,3.2,7.6)),(plan(gal,'DEPOT3',560,20,(.12,.06,.92,.94),gras=2),(5.2,9.6,5.6))]; T=ink(['JUNKTOWN'],70,'C:/Windows/Fonts/impact.ttf'); seal=ink(['NCR'],70,'C:/Windows/Fonts/STENCIL.TTF')
    top=lambda x,y: 1.6-.0105*x*x-.0040*(y-2)**2+.55*np.exp(-(x/1.0)**2)-.30*np.exp(-((np.abs(x)-1.9)/.7)**2)-.75*np.exp(-(((x-7)**2+(y+3)**2)/7.))-.45*np.exp(-(((x+8)**2+(y-8)**2)/5.))+.10*np.sin(x*.7+y*.4)
    def scene(p):
        x,y,z=p.T; o=[(0,(z-top(x,y))*.62)]; o.append((1,np.min([np.maximum(np.hypot(x-a,y-c)-.42,np.abs(z-top(np.array([a]),np.array([c]))[0]-.1)-.16) for a,c in ((-11.5,12.4),(11.6,12.6),(-12,-11),(12.2,-11.5),(-12.4,1),(12.6,.6))],0)*.8))
        q=p-np.array([7.4,-9.4,top(np.array([7.4]),np.array([-9.4]))[0]+.42]); s,c=np.sin(.35),np.cos(.35); a=q[:,0]*c+q[:,1]*s; e=-q[:,0]*s+q[:,1]*c; pl=np.maximum(np.maximum(np.abs(a)-3.9,np.abs(e)-1.95),np.abs(q[:,2]+.10*a*.3)-.09); o.append((2,pl*.8)); return o
    def hood(p,g,b):
        x,y,z=p.T; c=np.array([78,104,104])*(.75+.35*b.big)[:,None]*(.92+.16*b.n3)[:,None]; r1=.40*noise(x,y,x*0,3.0,13)+.32*b.n2+.28*b.n1; low=np.clip((np.abs(x)-10)/4,0,1)*.10; k=r1+low>.56; c[k]=RUST*(.45+.85*b.n1[k])[:,None]*1.1; e=(r1+low>.535)&~k; c[e]=np.array([132,112,88])*(.6+.4*b.n1[e])[:,None]; dk=(r1>.62); c[dk]=np.array([46,28,20])*(.7+.8*b.n3[dk])[:,None]; w=np.zeros(len(x))
        for m,(cx,cy,hw) in M: hh=hw*m.shape[0]/m.shape[1]; w=np.maximum(w,lit(m,(x-cx+hw)/(2*hw)+.006*(b.n2-.5),(cy+hh-y)/(2*hh)+.006*(b.n1-.5)))
        w=np.maximum(w,lit(T,(x+11.6)/11.2,(13.2-y)/3.2)); w=w*(b.n1*.5+b.n2*.5<.66); c=c*(1-.94*w[:,None])+np.array([222,206,168])*.94*w[:,None]*(.85+.35*b.n1)[:,None]
        rr=np.hypot(x-7.4,y-1.6); st=((np.abs(rr-2.7)<.17)|(np.abs(rr-2.2)<.07)|(lit(seal,(x-7.4+1.75)/3.5,(1.6-y+.8)/1.6)>.4))&(b.n2*.5+b.n1*.5<.58); c[st]=np.array([150,34,26])*(.7+.5*b.n1[st])[:,None]; return c,np.where(k,.06,.55)
    def screw(p,g,b): return RUST*(.5+.7*b.n1)[:,None],.4
    PL=ink(['JNK 48'],70,'C:/Windows/Fonts/arialbd.ttf')
    def plate(p,g,b):
        q=p-np.array([7.4,-9.4,0]); s,c=np.sin(.35),np.cos(.35); a=q[:,0]*c+q[:,1]*s; e=-q[:,0]*s+q[:,1]*c; o=np.array([190,164,84])*(.65+.45*b.n2)[:,None]; t=lit(PL,(a+3.3)/6.6,(1.3-e)/2.6)>.4; o[t]=np.array([36,40,64]); rim=np.maximum(np.abs(a)/3.9,np.abs(e)/1.95)>.93; o[rim]*=.6; k=b.n2*.5+b.n1*.5>.60; o[k]=RUST*(.6+.7*b.n1[k])[:,None]; return o,.4
    def gobo(p,L):   # l'ombre de la palissade
        x,y,z=p.T; t=(24-z)/L[:,2]; a=x+L[:,0]*t; q=y+L[:,1]*t; w=np.abs((a*.96+q*.26+90)%6.6-3.3); edge=2.55+.07*np.sin(q*.6)+.10*np.sin((a*.96+q*.26+90)//6.6*2.1); return .12+.88*np.clip((edge-w)*3.5,0,1)
    return shoot(scene,{0:hood,1:screw,2:plate},(-2,-21,31),(0,.2,.6),47,(-.62,.50,.70),17,gobo,amb=.19,warm=(1.,.90,.70),step=.8)
def dessus(M,x,y,wob=0,b=None):
    """L'encre de plusieurs plans poses sur une surface : M = [(trait, (cx,cy,demi-largeur))]"""
    k=np.zeros(len(x))
    for m,(cx,cy,hw) in M: hh=hw*m.shape[0]/m.shape[1]; k=np.maximum(k,lit(m,(x-cx+hw)/(2*hw)+(wob*(b.n2-.5) if wob else 0),(cy+hh-y)/(2*hh)+(wob*(b.n1-.5) if wob else 0)))
    return k
# ---- 5. Bonne-Entente : une pierre tombale couchee
def harmonie(gal):
    M=[(plan(gal,'BONENT',gras=1),(-1.0,3.6,7.4)),(plan(gal,'STATION',gras=1),(1.6,-6.4,4.8))]; T=ink(['REST IN','HARMONY'],70,'C:/Windows/Fonts/georgiab.ttf')
    def carve(x,y): return np.maximum(dessus(M,x,y),lit(T,(x+5.4)/10.8,(12.6-y)/3.2)*1.)
    out=lambda x,y: np.where(y>7,np.hypot(x,np.maximum(y-6.5,0)*1.28)-10.4,np.maximum(np.abs(x)-10.4,-y-12.6))+.35*(noise(x,y,x*0,1.2,5)-.5)
    fl=[(-5.2,-9.4),(-3.9,-8.6),(-5.0,-7.9)]
    def scene(p):
        x,y,z=p.T; o=[(0,(z+1.15-.5*noise(x,y,x*0,2.4,3)-.16*noise(x,y,x*0,.6,4))*.7)]; e=out(x,y); top=.16*(noise(x,y,x*0,2.2,7)-.5)-.25*np.clip(1+e/.9,0,1)**2-.55*np.exp(-((x-9)**2+(y+10)**2)/3.); o.append((1,np.maximum(e*.8,np.abs(z+.9-top/2)-.95-top/2)*.72))
        st=np.min([cone(p,(4.6,-11.2,.35),(-1.8,-9.6,.45),.10,.10),cone(p,(-1.8,-9.6,.45),(-4.2,-8.8,.6),.10,.09),cone(p,(5.0,-10.4,.3),(-1.2,-8.7,.4),.09,.09),cone(p,(-1.2,-8.7,.4),(-4.3,-7.8,.5),.09,.08)],0); o.append((2,np.minimum(st,np.min([egg(p,(a,c,.4),(1.05,.34,.10)) for a,c in ((1.2,-10.8),(.2,-8.4),(2.8,-9.9))],0))))
        o.append((3,np.min([egg(p,(a+.62*np.cos(k*1.05),c+.62*np.sin(k*1.05),.62+.1*(k%2)),(.46,.30,.13)) for a,c in fl for k in range(6)]+[egg(p,(a,c,.75),(.28,.28,.2)) for a,c in fl],0)*.8)); return o
    def soil(p,g,b): c=np.array([92,72,50])*(.42+.75*b.n1)[:,None]; k=b.n2>.62; c[k]=np.array([104,96,56])*(.5+.6*b.n1[k])[:,None]; return c,0
    def stone(p,g,b):
        x,y,z=p.T; c=np.array([142,136,124])*(.62+.35*b.big+.22*b.n1)[:,None]*(.9+.2*b.n3)[:,None]; k=carve(x,y)>.42; e=.10; gx=carve(x+e,y)-carve(x-e,y); gy=carve(x,y+e)-carve(x,y-e); c[k]*=.44; l=noise(x,y,x*0,1.7,13)*.6+b.n1*.4; m=l>.60; c[m]=np.where((noise(x,y,x*0,4.,14)[m]>.5)[:,None],np.array([134,128,72.]),np.array([92,104,84.]))*(.6+.6*b.n3[m])[:,None]; cr=np.abs(x*.5+y*.86-3.2+1.5*np.sin(x*.5)+.8*(b.n2-.5))<.10; c[cr]*=.25; return c,.05,np.stack([gx*1.5,gy*1.5,gx*0],1)
    def stem(p,g,b): return np.array([94,88,48])*(.5+.7*b.n1)[:,None],.05
    def petal(p,g,b): return np.array([140,92,76])*(.5+.7*b.n1)[:,None],.05
    def gobo(p,L): x,y,z=p.T; t=(22-z)/L[:,2]; a=x+L[:,0]*t; q=y+L[:,1]*t; w=np.min([np.abs(np.sin(.9)*(a-c)+np.cos(.9)*(q-d)+.8*np.sin(q*.25+c))-w_ for c,d,w_ in ((-44,2,1.6),(-32,-8,.9),(-27,6,1.2),(-52,-14,1.),(-38,14,.7))],0); return .14+.86*np.clip(w*2.+.2,0,1)   # les branches de l'arbre mort
    return shoot(scene,{0:soil,1:stone,2:stem,3:petal},(2,-21,30),(0,-.4,0),46,(-.86,.30,.56),23,gobo,amb=.19,warm=(1.,.80,.56))
# ---- 6. Le Tribut et le bunker : une plaque de la Confrerie
def bunker(gal):
    M=[(plan(gal,'BUNKER',gras=1),(-3.8,4.6,6.6)),(plan(gal,'BUNKER_1',gras=1),(3.6,-6.0,7.0))]; T=ink(['OUTPOST 7'],70,'C:/Windows/Fonts/STENCIL.TTF')
    def emb(x,y):   # l'epee, les ailes et les trois roues
        x=x-7.6; y=y-6.6; r=np.hypot(x,y); k=(np.abs(r-3.3)<.14)|((np.abs(x)<.20)&(np.abs(y)<2.9))|((np.abs(y-1.5)<.17)&(np.abs(x)<.95)); 
        for a,c,R in ((-.95,-1.0,.85),(.95,-1.0,.85),(0,.2,.62)): q=np.hypot(x-a,y-c); t=np.arctan2(y-c,x-a); k|=(np.abs(q-R-.10*np.sign(np.sin(t*9)))<.13)|(q<.2)
        for s in (-1,1): u=x*s; k|=(u>.6)&(u<2.7)&(np.abs(y-.35-.55*np.sin(u*1.1))<.12)|(u>.7)&(u<2.4)&(np.abs(y-.05-.5*np.sin(u*1.1))<.10)|(u>.8)&(u<2.0)&(np.abs(y+.22-.45*np.sin(u*1.1))<.09)
        return k*1.
    def carve(x,y): return np.maximum(np.maximum(dessus(M,x,y),emb(x,y)),lit(T,(x+11)/8.6,(12.2-y)/1.7))
    riv=[(a,c) for a in (-12.6,-6.3,0,6.3,12.6) for c in (-13.2,13.4)]+[(a,c) for a in (-12.6,12.6) for c in (-6.6,0,6.8)]
    def scene(p):
        x,y,z=p.T; o=[(0,(z+.05*np.sin(x*.4)*np.sin(y*.3)+.22*np.clip((np.maximum(np.abs(x)-11.4,np.abs(y)-12.2))*-3,0,1)*1.)*.8)]; o.append((1,np.min([np.maximum(egg(p,(a,c,.1),(.80,.80,.52)),-z) for a,c in riv],0)))
        ch=[(-13+1.15*k,-2.2-4.6*np.sin(k*.13+.2)-.6*np.sin(k*.5),.30) for k in range(9)]; o.append((2,np.min([np.maximum(np.abs(np.hypot((p[:,0]-a)*(1. if k%2 else .75),(p[:,1]-c)*(.75 if k%2 else 1.))-.42)-.13,np.abs(z-h+.2)-.13) for k,(a,c,h) in enumerate(ch)],0)*.7)); s,c=np.sin(.5),np.cos(.5); a=(x+2.2)*c+(y+7.6)*s; q=-(x+2.2)*s+(y+7.6)*c; tag=np.maximum(np.hypot(np.maximum(np.abs(a)-1.3,0),q)-.95,np.abs(z-.18-.05*a)-.07); o.append((3,np.maximum(tag,.22-np.hypot(a+1.7,q))*.8)); return o
    def steel(p,g,b):
        x,y,z=p.T; br=noise(x*.12,y*3.2,x*0,1.,5); c=np.array([98,100,104])*(.55+.45*br+.25*b.big)[:,None]; k=carve(x,y)>.42; e=.09; gx=carve(x+e,y)-carve(x-e,y); gy=carve(x,y+e)-carve(x,y-e); c[k]=np.array([34,30,28]); s=(np.abs(np.sin(x*1.3+y*2.1+4*b.big))<.018)&(b.n2>.5); c[s]+=46; ru=noise(x,y,x*0,2.8,17)*.55+b.n1*.45+.10*np.clip(np.maximum(np.abs(x)/13.,np.abs(y)/14.)-.8,0,1)*3; m=(ru>.62)&~k; c[m]=RUST*(.4+.8*b.n3[m])[:,None]; oil=np.clip((noise(x,y,x*0,5.,19)-.56)*4,0,1)*.6; c=c*(1-oil[:,None]); return c,np.where(m,.1,.95),np.stack([gx*1.6,gy*1.6,gx*0],1)
    def rivet(p,g,b): c=np.array([104,102,100])*(.5+.6*b.n1)[:,None]; k=b.n2>.52; c[k]=RUST*(.5+.7*b.n3[k])[:,None]; return c,.8
    def chain(p,g,b): return np.array([150,146,138])*(.45+.6*b.n1)[:,None],1.
    TG=ink(['ELDER','HAUTMONT'],50,'C:/Windows/Fonts/courbd.ttf')
    def tag(p,g,b): s,c=np.sin(.5),np.cos(.5); a=(p[:,0]+2.2)*c+(p[:,1]+7.6)*s; q=-(p[:,0]+2.2)*s+(p[:,1]+7.6)*c; o=np.array([160,156,148])*(.6+.4*b.n1)[:,None]; o[lit(TG,(a+1.3)/3.1,(.62-q)/1.24)>.4]*=.42; return o,1.
    return shoot(scene,{0:steel,1:rivet,2:chain,3:tag},(-2,-21,30),(0,-.2,0),47,(-15,13,9.5),29,None,amb=.17,sun=1.9,warm=(1.,.34,.22),cool=(.58,.74,1.),point=True)
# ---- 7. Le ravin et l'Abri 48 : le depliant, dans la valise
def valise(gal):
    M=[(plan(gal,'ABRI48',gras=1),(.4,-2.2,6.6))]; T=ink(['VAULT 48'],80,'C:/Windows/Fonts/impact.ttf'); T2=ink(['A BRIGHT TOMORROW,','ONE MILE FROM HOME'],40,'C:/Windows/Fonts/segoescb.ttf'); N2=ink(['1 QUARTERS   2 WATER   3 GARDEN'],36,'C:/Windows/Fonts/arialbd.ttf'); W,H=8.8,11.0; an=.13; LT=ink(['Dear all,','the river is as blue','as they said. I have','learned to swim.','Do not wait up.'],40,'C:/Windows/Fonts/segoesc.ttf')
    def lift(u,v): return .50+.06*np.sin(u*.5)+.55*np.exp(-((v-3.7)/.5)**2)*.35+.30*np.clip((np.abs(v)-H+3)/3,0,1)**2+.35*np.clip((u-W+2.5)/2.5,0,1)**2
    def scene(p):
        x,y,z=p.T; fold=.34*np.sin(x*.35+.9*np.sin(y*.22))+.20*np.sin(y*.55+x*.2)+.10*noise(x*2,y*2,x*0,1.,3); o=[(0,(z+.55-fold*.8)*.6)]; o.append((1,np.min([np.maximum(np.abs(x-15.2)-1.2,np.abs(z-1.)-2.4),np.maximum(np.abs(x+15.2)-1.2,np.abs(z-1.)-2.4),np.maximum(np.abs(y-15.6)-1.2,np.abs(z-1.)-2.4)],0)*.8))
        u,v=sheet_(x,y,.9,.2,an); o.append((2,np.maximum(np.maximum(np.abs(u)-W,np.abs(v)-H),np.abs(z-lift(u,v)-.16)-.035)*.62)); u,v=sheet_(x,y,-9.4,-7.2,-.42); o.append((3,np.maximum(np.maximum(np.abs(u)-5.4,np.abs(v)-4.2),np.abs(z-.34-.10*np.sin(u*.6)-.22*np.exp(-(u/.3)**2))-.03)*.62)); o.append((3,np.maximum(np.maximum(np.abs(u*.97-v*.24-.5)-5.4,np.abs(v*.97+u*.24+.6)-4.2),np.abs(z-.18-.08*np.sin(u*.5))-.03)*.62))
        q=np.stack([x-9.6,y-9.4,z-.55],1); fr=np.min([np.maximum(np.abs(np.hypot(q[:,0]-s*1.75,q[:,1]*1.05)-1.35)-.13,np.abs(q[:,2]-.3)-.13) for s in (-1,1)],0); o.append((4,np.min([fr,cone(p,(9.2,9.5,.95),(10.0,9.5,.95),.11,.11),cone(p,(6.6,9.6,.9),(7.4,13.2,.75),.12,.09),cone(p,(12.6,9.6,.9),(12.0,13.3,.75),.12,.09)],0)*.8)); o.append((5,np.min([np.maximum(np.hypot(q[:,0]-s*1.75,q[:,1]*1.05)-1.28,np.abs(q[:,2]-.3)-.04) for s in (-1,1)],0)*.8)); return o
    def lining(p,g,b): x,y,z=p.T; c=np.array([92,74,96])*(.55+.45*b.big)[:,None]*(.80+.30*np.sin(x*9)*np.sin(y*9))[:,None]*(.9+.2*b.n1)[:,None]; st=((x+90)%3.1<.22); c[st]=np.array([138,120,92])*.8; return c,.12
    def leather(p,g,b): c=np.array([96,58,34])*(.45+.7*b.n1)[:,None]; k=b.n2>.6; c[k]*=1.4; return c,.35
    def folder(p,g,b):
        x,y,z=p.T; u,v=sheet_(x,y,.9,.2,an); head=v>4.4; c=np.where(head[:,None],np.array([42,84,150.]),np.array([224,212,176.]))*(.88+.14*b.big)[:,None]*(.96+.08*b.n3)[:,None]; band=(v>3.95)&(v<4.55); c[band]=np.array([236,190,58])*(.9+.1*b.n1[band])[:,None]
        t=lit(T,(u+7.6)/10.6,(10.0-v)/3.1); c=c*(1-t[:,None])+np.array([242,202,72.])*t[:,None]; t=lit(T2,(u+7.4)/9.6,(6.9-v)/1.9); c=c*(1-t[:,None])+np.array([238,236,224.])*t[:,None]; rr=np.hypot(u-6.0,v-7.6); a=np.arctan2(v-7.6,u-6.0); gear=(np.abs(rr-1.5-.16*np.sign(np.sin(a*10)))<.30)|(rr<.55); c[gear]=np.array([242,202,72])
        k=dessus(M,u,v)*(v<3.8); c=c*(1-k[:,None]*.9)+np.array([38,72,132.])*k[:,None]*.9; t=lit(N2,(u+7.4)/14.8,(-8.4-v)/1.0); c=c*(1-t[:,None]*.85)+np.array([60,60,70.])*t[:,None]*.85; fo=np.abs(v-3.7)<.10; c[fo]*=.72; ed=np.maximum(np.abs(u)/W,np.abs(v)/H)>.985; c[ed]*=.86; return c,.30
    def letter(p,g,b): x,y,z=p.T; u,v=sheet_(x,y,-9.4,-7.2,-.42); c=np.array([206,192,154])*(.80+.25*b.big)[:,None]; t=lit(LT,(u+4.6)/8.6,(3.3-v)/6.2); c=c*(1-t[:,None]*.72)+np.array([44,52,92.])*t[:,None]*.72; return c,.05
    def rim(p,g,b): return np.array([44,30,22])*(.7+.6*b.n1)[:,None],.9
    def glass(p,g,b): return np.array([176,184,180])*(.6+.2*b.n1)[:,None],1.
    def gobo(p,L): x,y,z=p.T; w=np.hypot(x-.5,(y+1.)*.92)-14.5; return .12+.88*np.clip(-w*.28,0,1)**.8   # le rond d'une lampe de chevet
    return shoot(scene,{0:lining,1:leather,2:folder,3:letter,4:rim,5:glass},(-1.5,-21,31),(0,-.2,0),47,(.34,.62,.80),31,gobo,amb=.17,warm=(1.,.88,.64))
# ---- 8. Le motel et le repaire : la serviette, au bord de la piscine
def serviette(gal):
    M=[(plan(gal,'MOTEL',gras=2),(-1.2,3.6,7.4)),(plan(gal,'REPAIRE_1',gras=2),(1.2,-6.2,7.0))]; T=ink(['DINO MOTEL'],70,'C:/Windows/Fonts/georgiab.ttf'); KT=ink(['4'],80,'C:/Windows/Fonts/impact.ttf'); W,H=10.4,12.4; an=-.12
    def lift(u,v,x,y): return .16+.22*np.sin(u*.55+.8*np.sin(v*.3))*np.clip((np.abs(u)-3)/6,0,1)+.26*np.exp(-((u*.8+v*.6-6.)/.55)**2)+.20*np.exp(-((u*.7-v*.7+7.5)/.5)**2)+.10*(noise(x*2.6,y*2.6,x*0,.45,3)-.5)
    def scene(p):
        x,y,z=p.T; gx=np.abs((x+90)%3.6-1.8); gy=np.abs((y+90)%3.6-1.8); o=[(0,(z+.16*np.clip((np.maximum(gx,gy)-1.68)*9,0,1))*.8)]; u,v=sheet_(x,y,-.3,.1,an); fr=.30*np.abs(np.sin(u*6))*(np.abs(v)>H-.6); o.append((1,np.maximum(np.maximum(np.abs(u)-W-.12*np.sin(v*1.3),np.abs(v)-H+fr),np.abs(z-lift(u,v,x,y)-.12)-.10)*.62))
        s,c=np.sin(.62),np.cos(.62); q=np.stack([(x-6.6)*c+(y+3.6)*s,-(x-6.6)*s+(y+3.6)*c,z-.86],1); tag=np.maximum(np.max([np.abs(q[:,0]*np.cos(a)+q[:,1]*np.sin(a)*.62) for a in np.arange(3)*np.pi/3],0)-2.0,np.abs(q[:,2])-.17); tag=np.maximum(tag,.32-np.hypot(q[:,0]+1.75,q[:,1])); o.append((2,tag*.8)); k=np.min([np.maximum(np.abs(np.hypot(q[:,0]+2.6,q[:,1])-.85)-.10,np.abs(q[:,2]+.02)-.10),np.maximum(np.abs(np.hypot(q[:,0]+4.6,q[:,1]-.5)-1.0)-.30,np.abs(q[:,2]+.1)-.12),np.maximum(np.maximum(np.abs(q[:,1]-.9)-.24,np.abs(q[:,0]+7.4)-2.0),np.abs(q[:,2]+.1)-.12),np.maximum(np.maximum(np.abs(q[:,1]-.3)-.42,np.abs(q[:,0]+8.7)-.20),np.abs(q[:,2]+.1)-.10),np.maximum(np.maximum(np.abs(q[:,1]-.36)-.36,np.abs(q[:,0]+7.9)-.18),np.abs(q[:,2]+.1)-.10)],0); o.append((3,k*.8))
        o.append((4,np.min([cone(p,(-9.8,-9.6,.95),(-7.6,-8.6,.95),.62,.62)],0))); o.append((5,np.min([cone(p,(-7.6,-8.6,.95),(-6.7,-8.2,.95),.46,.40)],0))); return o
    def tile(p,g,b): x,y,z=p.T; i=np.sin(np.floor((x+90)/3.6)*12.9+np.floor((y+90)/3.6)*78.2)*437.5; i-=np.floor(i); gr=np.maximum(np.abs((x+90)%3.6-1.8),np.abs((y+90)%3.6-1.8))>1.68; c=np.array([84,140,146])*(.62+.35*i+.12*b.n1)[:,None]; c[gr]=np.array([64,62,54])*(.6+.6*b.n1[gr])[:,None]; d=(noise(x,y,x*0,3.4,9)*.6+b.n2*.4)>.58; c[d]=c[d]*.5+np.array([92,78,50])*.4; cr=(np.abs(x*.7-y*.7+3+1.6*np.sin(y*.5))<.07); c[cr]*=.3; return c,np.where(d|gr,.05,.75)
    def towel(p,g,b):
        x,y,z=p.T; u,v=sheet_(x,y,-.3,.1,an); c=np.array([208,196,168])*(.70+.30*b.big)[:,None]*(.72+.5*noise(x*2.6,y*2.6,x*0,.45,3))[:,None]; s=(np.abs(np.abs(v)-10.6)<.22)|(np.abs(np.abs(v)-10.0)<.12); c[s]=np.array([62,116,84])*(.7+.4*b.n1[s])[:,None]; t=lit(T,(u+4.6)/9.2,(-8.4-v+.3)/1.5)*(np.abs(v+9.)<1); c=c*(1-t[:,None]*.85)+np.array([62,116,84.])*t[:,None]*.85*(.7+.4*b.n1)[:,None]
        k=dessus(M,u,v,.008,b)*np.clip((.74-b.n3*.4-b.n1*.5)*6,.15,1); c=c*(1-k[:,None]*.92)+np.array([168,26,44.])*k[:,None]*.92; bl=(np.hypot(u+6.6,(v-8.4)*1.1)+1.1*(b.n2-.5)<1.5)|(np.hypot(u+4.2,v-9.4)+.5*(b.n1-.5)<.45)|(np.hypot(u+7.8,v-5.9)+.5*(b.n1-.5)<.5); c[bl]=np.array([92,26,18])*(.6+.6*b.n1[bl])[:,None]; di=np.clip((noise(x,y,x*0,4.4,21)-.52)*3,0,1)*.5; c=c*(1-di[:,None])+np.array([98,80,52])*di[:,None]*.6; return c,0
    def tagm(p,g,b): s,c=np.sin(.62),np.cos(.62); a=(p[:,0]-6.6)*c+(p[:,1]+3.6)*s; q=-(p[:,0]-6.6)*s+(p[:,1]+3.6)*c; o=np.array([44,128,84])*(.65+.4*b.n1)[:,None]; o[lit(KT,(a+.35)/1.5,(1.05-q)/2.1)>.4]=np.array([226,220,190]); return o,.95
    def brass(p,g,b): c=np.array([176,138,70])*(.5+.6*b.n1)[:,None]; k=b.n2>.62; c[k]*=.45; return c,1.
    def lip(p,g,b): return np.array([150,126,66])*(.55+.5*b.n1)[:,None],1.
    def red(p,g,b): return np.array([172,26,46])*(.8+.3*b.n1)[:,None],.6
    def gobo(p,L):   # l'ombre d'un transat, et les reflets d'une eau qui n'est plus la
        x,y,z=p.T; t=(16-z)/L[:,2]; a=x+L[:,0]*t; q=y+L[:,1]*t; w=np.abs((a*.35+q*.94+90)%4.4-2.2); return .16+.84*np.clip((1.72-w)*3.+np.clip(a*.94-q*.35+2,0,99),0,1)
    return shoot(scene,{0:tile,1:towel,2:tagm,3:brass,4:lip,5:red},(1.5,-21,31),(0,-.2,0),47,(.66,.40,.76),37,gobo,amb=.21,warm=(1.,.93,.74))
ALL=dict(twnboul=boulon,twnvisv=visavis,twnprov=providence,twndepo=depot,twnbonn=harmonie,twnbunk=bunker,twnravi=valise,twnmote=serviette)
def frm_(im,pal,path):
    P=Image.new('P',(1,1)); use=[i for i in range(1,229)]; P.putpalette([int(v) for i in use for v in pal[i]]+[0,0,0]*(256-len(use))); q=Image.fromarray(im.astype(np.uint8)).quantize(palette=P,dither=Image.Dither.FLOYDSTEINBERG); d=np.clip(np.asarray(q).astype(int),0,227)+1; b=lambda v,n: int(v).to_bytes(n,'big'); os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'wb').write(b(4,4)+b(10,2)+b(0,2)+b(1,2)+bytes(48)+b(12+S*S,4)+b(S,2)+b(S,2)+b(S*S,4)+bytes(4)+d.astype(np.uint8).tobytes()); return Image.fromarray(np.asarray(pal)[d].astype(np.uint8))
if __name__=='__main__':
    if sys.argv[1]=='--traits':
        for n in ('BOULON2','RIVETS','VISAVIS','ZERO','PROVID','PASENC','DEPOT1','DEPOT2','DEPOT3'): trait(sys.argv[2],n)
        for n,k in (('BONENT',0),('STATION',0),('BUNKER',0),('BUNKER',1),('ABRI48',0),('MOTEL',0),('REPAIRE',1)): trait(sys.argv[2],n,k)
        sys.exit()
    pal=palette(sys.argv[1]); gal=sys.argv[2]; out=sys.argv[3] if len(sys.argv)>3 else None
    for n,f in ALL.items():
        if len(sys.argv)>4 and n not in sys.argv[4:]: continue
        im=f(gal); a=frm_(im,pal,os.path.join(ROOT,'art',n+'.frm')); frm_(im,pal,os.path.join(ROOT,'art/french',n+'.frm')); print(n)
        if out: a.save(out.replace('.png','_'+n+'.png'))
