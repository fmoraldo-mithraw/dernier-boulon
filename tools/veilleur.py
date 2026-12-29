#!/usr/bin/env python3
"""Les objets de la quete du ranger (scenario/LE-VEILLEUR.md) : le telephone des freres Tull et les trois lampes, chacun sur un etai de mine.
Des volumes, photographies sous l'angle du jeu (une premiere version, a plat et toute propre, a ete refusee par Fabien : "trop clean", "il manque les volumes").
  python3 tools/veilleur.py color.pal [apercu.png]           -> art/depot/telephone.frm, lampe1.frm (huile), lampe2.frm (carbure), lampe3.frm (electrique)
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,noise,quant,frm,cone,egg,melt,ROOT
# x suit l'axe x du jeu (24 a droite, 6 en haut), y l'axe y (16 a droite, 12 en bas), z le haut ; une unite = un pixel. La face qu'on voit le mieux regarde vers +y, l'autre vers -x.
EL=np.radians(25.7); T1=np.radians(30)
def box(p,c,h,r=.4): q=np.abs(p-np.array(c,float))-(np.array(h,float)-r); return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def tube(p,c,ax,r,h,e=.3):
    """Un cylindre plein, d'axe 0, 1 ou 2."""
    q=p-np.array(c,float); o=[i for i in range(3) if i!=ax]; a=np.hypot(q[:,o[0]],q[:,o[1]])-r+e; b=np.abs(q[:,ax])-h+e; return np.minimum(np.maximum(a,b),0)+np.hypot(np.maximum(a,0),np.maximum(b,0))-e
def ring(p,c,ax,R,r): q=p-np.array(c,float); o=[i for i in range(3) if i!=ax]; return np.hypot(np.hypot(q[:,o[0]],q[:,o[1]])-R,q[:,ax])-r
def wire(p,pts,r): return np.min([cone(p,pts[k],pts[k+1],r,r) for k in range(len(pts)-1)],0)
WOOD,OAK,IRON,BRASS,COPPER,BLACK,GLASS,GREY,RED,ROPE,FLAME,DISH=range(12)
BASE=np.array([[88,70,50],[92,58,34],[74,70,66],[134,104,54],[118,76,48],[34,32,31],[104,106,88],[96,96,92],[122,44,34],[120,100,68],[206,140,60],[138,132,116]],float)
def post(p,top=70,r=5.):
    x,y,z=p.T; wave=.5*np.sin(z*.13)+.35*np.sin(z*.31+1); q=p-np.stack([wave,wave*.6,0*z],1); d=box(q,(0,0,top/2),(r,r,top/2),1.1); d=np.maximum(d,(z-top)+.35*x-.2*y+1.2*np.sin(x*1.3))
    split=np.maximum(np.abs(x-1.2-.5*np.sin(z*.2))-.42,-(y-r+1.6)); split=np.maximum(split,np.maximum(16-z,z-58)); d=np.maximum(d,-split); split2=np.maximum(np.abs(y+1.0+.4*np.sin(z*.25))-.35,(x+r-1.4)); d=np.maximum(d,-np.maximum(split2,30-z)); return d+(noise(x*1.,y*1.,z*.12,1.3,3)-.5)*.9
def phone(p):
    f=5.; o=[]   # la face avant de l'etai
    case=box(p,(0,f+4.2,45),(7.6,4.2,12.5),.6); shelf=box(p@np.array([[1,0,0],[0,.94,-.34],[0,.34,.94]]).T,(0,f+20.5-8,34.5),(8.4,4.6,.7),.3); lid=box(p,(0,f+4.4,58.2),(8.4,5.0,.8),.3); foot=box(p,(0,f+3.4,31.6),(6.6,3.4,1.2),.3)
    panel=np.maximum(box(p,(0,f+8.6,50.2),(5.8,.9,5.),.2),-box(p,(0,f+9.4,50.2),(4.9,.6,4.1),.2)); o.append((OAK,np.min([case,lid,foot,box(p,(0,f+9.2,36.4),(8.2,3.4,.7),.3)],0)))
    o.append((OAK,panel)); bells=np.min([np.maximum(egg(p,(s*3.7,f+8.6,54.6),(3.1,2.7,3.1)),f+8.2-p[:,1]) for s in (-1,1)],0); o.append((BRASS,np.minimum(bells,np.min([egg(p,(s*3.7,f+11.4,54.6),(.7,.6,.7)) for s in (-1,1)],0))))
    arm=cone(p,(0,f+8,44.4),(0,f+13.2,45.2),1.35,1.1); horn=cone(p,(0,f+13,45.2),(0,f+17.2,45.8),1.3,3.5); hollow=cone(p,(0,f+15.2,45.5),(0,f+18.4,46.),.9,3.0); o.append((BLACK,np.minimum(arm,np.maximum(horn,-hollow)))); o.append((IRON,tube(p,(0,f+8.4,44.4),1,2.5,.8)))
    o.append((IRON,wire(p,[(-7.4,f+4.5,49.5),(-10.4,f+4.5,49.5),(-10.6,f+4.5,51)],.6))); o.append((BLACK,np.min([tube(p,(-10.6,f+4.5,45.2),2,1.55,4.6),cone(p,(-10.6,f+4.5,41.6),(-10.6,f+4.5,39.4),1.5,2.7),ring(p,(-10.6,f+4.5,49.8),2,1.3,.5)],0))); o.append((BLACK,wire(p,[(-10.6,f+4.5,50),(-9.6,f+8.4,40),(-7.4,f+8.6,36),(-5.4,f+7.8,38.4)],.45)))
    o.append((IRON,wire(p,[(7.6,f+4.2,46),(10.6,f+4.2,46),(10.6,f+6.2,41.4)],.75))); o.append((OAK,tube(p,(12.2,f+6.4,41.2),0,1.35,1.7)))
    o.append((BLACK,np.minimum(wire(p,[(-2,f+3,58.6),(-3,f-1,66),(-3.4,-4,72),(-8,-7,80)],.45),wire(p,[(2,f+3,58.6),(3,f-1,65),(2.4,-4,71),(-4,-8,80)],.45)))); return [(WOOD,post(p,72))]+o
def hook(p): return [(IRON,np.minimum(wire(p,[(3,0,63),(12.6,.8,65),(15.2,1.4,63),(14.6,1.5,60.8)],.85),box(p,(5.2,0,62.8),(.6,2.2,3.2),.2))),(ROPE,np.minimum(wire(p,[(13.4,1.4,63.8),(5.8,1.4,60),(5.7,1.6,44),(6.0,1.2,24),(5.6,2.0,8),(9,4,1.0),(17,6,.6)],.62),ring(p,(13.2,1.2,64),0,1.2,.55)))]
def big(make,p,k=1.28,at=(12.4,0,60.4),to=(14.6,1.5,60.4)):
    """La lampe, plus grande que nature et ecartee de l'etai : sinon on ne la distingue pas."""
    return [(m,d*k) for m,d in make((p-np.array(to))/k+np.array(at))]
def oil(p):
    X=12.6; o=[(IRON,np.minimum(wire(p,[(X,0,60.6),(X-3.4,0,57),(X-5.4,0,47),(X-5.2,0,38)],.42),wire(p,[(X,0,60.6),(X+3.4,0,57),(X+5.4,0,47),(X+5.2,0,38)],.42)))]
    tank=melt(tube(p,(X,0,34.6),2,5.8,3.4,.9),egg(p,(X,0,38.6),(5.4,5.4,2.4)),.6); o.append((BRASS,np.min([tank,tube(p,(X,0,30.9),2,6.4,.7),tube(p,(X,0,41.2),2,2.6,1.1),tube(p,(X,0,42.4),2,3.8,.5)],0)))
    o.append((GLASS,melt(egg(p,(X,0,46.6),(4.6,4.6,4.5)),tube(p,(X,0,51.4),2,2.5,1.6),.8))); o.append((BRASS,np.min([cone(p,(X,0,52.4),(X,0,55.4),3.7,2.2),tube(p,(X,0,56.6),2,2.6,.7),tube(p,(X,0,53),2,4.2,.4)],0))); o.append((RED,box(p@np.eye(3),(X-1.2,5.4,34.4),(2.6,.75,2.3),.3))); o.append((IRON,tube(p,(X+4.8,3.6,40.6),2,1.1,.6))); return o
def carbide(p):
    X=12.6; o=[(COPPER,np.min([tube(p,(X,0,48.6),2,3.3,3.4,.5),tube(p,(X,0,44.6),2,3.9,.7,.3),tube(p,(X,0,40.8),2,3.7,3.4,.6),tube(p,(X,0,37.0),2,4.1,.6,.3),egg(p,(X,0,52.2),(3.1,3.1,1.4))],0)),(IRON,np.min([wire(p,[(X,0,52.6),(X,0,55.6),(X,0,60.8)],.6),tube(p,(X+2.2,0,53.4),2,.9,1.2),wire(p,[(X-3.4,-2,50),(X-5.4,-4,46),(X-3.8,-3,41)],.6)],0))]
    c=np.array([X-1,4.4,48.2]); q=p-c; rad=np.hypot(q[:,0],q[:,2]); dish=np.maximum(np.abs(q[:,1]-1.4*(rad/5.4)**2*1.4)-.45,rad-5.6); o.append((DISH,dish)); o.append((IRON,ring(p,(X-1,4.4+2.0,48.2),1,5.6,.5))); o.append((BRASS,cone(p,(X-1,3,48.2),(X-1,7,48.2),1.0,.7))); return o
def torch(p):
    X=12.6; o=[(GREY,np.min([tube(p,(X,0,43),2,2.9,8.6,.4),cone(p,(X,0,50.6),(X,0,54.6),2.9,4.6),tube(p,(X,0,56),2,4.9,1.5,.4),tube(p,(X,0,34.2),2,3.2,.9,.3)]+[tube(p,(X,0,z),2,3.15,.35,.2) for z in (38,40,42)],0)),(IRON,np.minimum(ring(p,(X,0,59.4),1,1.8,.5),box(p,(X-.4,3.0,47.4),(1.0,.8,1.7),.3))),(GLASS,tube(p,(X,0,57.3),2,4.0,.5,.2))]; o.append((IRON,egg(p,(X+1.2,1.2,32.6),(1.5,1.3,1.6)))); return o
def lampadaire(make): return lambda p: [(WOOD,post(p,68))]+hook(p)+big(make,p)
def shoot(scene,pal,seed,flame=None,n=4):
    W,H=72,112; ax,ay=28,100; X,Y=np.meshgrid((np.arange(W*n)+.5)/n-ax,(np.arange(H*n)+.5)/n-ay); s,c=np.sin(EL),np.cos(EL)
    # les axes du sol sur l'ecran : x a trente degres vers le fond, y a soixante vers nous
    ex=np.array([np.cos(T1),np.sin(T1)]); ey=np.array([np.sin(T1),-np.cos(T1)])                                                         # (a droite, au loin)
    right=np.array([ex[0],ey[0],0.]); far=np.array([ex[1],ey[1],0.]); up=far*s+np.array([0,0,c]); look=far*c-np.array([0,0,s]); light=np.array([-.46,.56,.70]); light/=np.linalg.norm(light)
    o=X.ravel()[:,None]*right-Y.ravel()[:,None]*up-look*120; t=np.zeros(len(o)); live=np.arange(len(o)); hit=np.zeros(len(o),bool); near=lambda p: np.min([d for _,d in scene(p)],0)
    for k in range(110):
        p=o[live]+t[live,None]*look; v=near(p); t[live]+=v*.80; done=v<.05; hit[live[done]]=True; live=live[~done&(t[live]<240)]
        if len(live)==0: break
    h=np.where(hit)[0]; p=o[h]+t[h,None]*look; all_=scene(p); mats=np.array([m for m,_ in all_]); kind=mats[np.stack([d for _,d in all_]).argmin(0)]; e=.22; g=np.stack([near(p+np.eye(3)[i]*e)-near(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9
    sh=np.ones(len(h)); q=np.full(len(h),.7)
    for k in range(20): v=near(p+g*.4+q[:,None]*light); sh=np.minimum(sh,np.clip(5*v/q,0,1)); q+=np.clip(v,.4,4)
    ao=.55*np.clip(near(p+g*2.2)/2.2,0,1)+.45*np.clip(near(p+g*.9)/.9,0,1); x,y,z=p.T; col=BASE[kind].copy(); n1=noise(x,y,z,1.4,seed); n2=noise(x,y,z,4.5,seed+1); n3=noise(x,y,z,.7,seed+2); grain=noise(x*1.6,y*1.6,z*.14,1.,seed+3); run=noise(x,y,z*.1,1.2,seed+4)
    def on(*k): return np.isin(kind,k)
    w=on(WOOD); col[w]*=(.50+.95*grain[w])[:,None]; col[w&(n2>.62)]*=np.array([.80,.80,.84]); wet=w&(z<9+4*n2); col[wet]*=.62; dry=w&(n2<.30)&(grain>.45); col[dry]=col[dry]*.6+np.array([104,96,82])*.4
    k=on(OAK); og=noise(x*1.4,y*1.4,z*.16,1.,9); col[k]*=(.52+.9*og[k])[:,None]; bare=k&(n1*.6+n2*.4>.60); col[bare]=np.array([104,88,68])*(.6+.6*og[bare])[:,None]; col[k&(run>.72)]*=.60
    for m,rust in ((BRASS,(52,66,44)),(COPPER,(54,74,58))): k=on(m); col[k]*=(.74+.5*n1[k])[:,None]; dull=k&(n2*.6+n3*.4>.50); col[dull]=col[dull]*.45+np.array([62,50,34])*.55; green=k&(n2*.5+n1*.5>.62); col[green]=np.array(rust)*(.7+.6*n3[green])[:,None]
    k=on(IRON); col[k]*=(.6+.6*n3[k])[:,None]; r=k&(n1>.42); col[r]=np.array([96,56,34])*(.55+.8*n3[r])[:,None]
    k=on(GREY); col[k]*=(.7+.4*n1[k])[:,None]; r=k&(n2*.55+n1*.45>.44); col[r]=np.array([104,58,34])*(.5+.9*n3[r])[:,None]; r2=k&(n2*.5+n3*.5>.60); col[r2]=np.array([48,32,24]); g2=k&(z<33)&(n1>.45); col[g2]=np.array([72,92,64])*(.7+.5*n3[g2])[:,None]
    k=on(GLASS); soot=np.clip((z-42)/10,0,1)*.75+.30*n2; col[k]=col[k]*(1-soot[k,None]*.75)+np.array([22,20,18])*(soot[k,None]*.75); fl=k&(flame is not None)&(np.hypot(x-15,(z-41)*.6)<1.9); col[fl]=[176,112,44]
    k=on(DISH); col[k]*=(.62+.5*n1[k])[:,None]; r=k&(n2>.55); col[r]=np.array([92,74,54])*(.7+.5*n3[r])[:,None]
    k=on(RED); col[k]*=(.6+.6*n1[k])[:,None]; k=on(ROPE); col[k]*=(.45+.6*((np.sin(z*2.6+x*2)>0)))[k,None]; k=on(BLACK); col[k]*=(.8+.6*n2[k])[:,None]
    dust=np.clip(g[:,2]-.45,0,1)*(.35+.6*n2); col=col*(1-dust[:,None]*.55)+np.array([104,92,72])*dust[:,None]*.55                                          # neuf ans de poussiere sur tout ce qui regarde le ciel
    dif=np.clip(g@light,0,1)*sh; half=light-look; half/=np.linalg.norm(half); spec=np.clip(g@half,0,1)**22*sh*np.select([on(BRASS),on(COPPER),on(GLASS),on(BLACK),on(IRON,GREY)],[.62,.5,.85,.42,.22],0)
    l=(.27+.18*(.5+.5*g[:,2]))*(.35+.65*ao)+1.06*dif*(.55+.45*ao); out=col*l[:,None]+spec[:,None]*np.array([190,178,150])*(1-.6*n2[:,None])+(n3[:,None]-.5)*11; out[fl]=np.maximum(out[fl],[150,92,34])
    big=np.zeros((H*n*W*n,3)); al=np.zeros(H*n*W*n); big[h]=out; al[h]=1; big=big.reshape(H,n,W,n,3).sum((1,3)); al=al.reshape(H,n,W,n).sum((1,3)); solid=al>=n*n*.42; rgb=big/np.maximum(al,1)[...,None]
    # l'ombre au sol, tramee comme celle des personnages, et la terre remuee au pied
    gx,gy=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); f=gx.ravel()[:,None]*right-(gy.ravel()/s)[:,None]*far; q=np.full(W*H,1.); best=np.full(W*H,9.)
    for k in range(26): v=near(f+q[:,None]*light); best=np.minimum(best,v/q*7); q+=np.clip(v,.6,5)
    shade=((best<.5)&(np.linalg.norm(f,axis=1)<34)).reshape(H,W)&(np.add.outer(np.arange(H),np.arange(W))%2==0)&~solid; rgb[shade]=[17,14,12]; heap=(np.linalg.norm(f,axis=1).reshape(H,W)<9.5+2*np.sin(gx*.9))&~solid&(noise(gx,gy*2,gx*0,1.7,3)>.42); rgb[heap]=(np.array([70,58,44])*(.6+.8*noise(gx,gy*2,gx*0,1.2,5))[...,None])[heap]; solid|=shade|heap
    return quant(rgb,solid,pal),ax,ay-1
if __name__=='__main__':
    pal=palette(sys.argv[1]); from PIL import Image; made=[]
    for k,(name,scene) in enumerate((('telephone',phone),('lampe1',lampadaire(oil)),('lampe2',lampadaire(carbide)),('lampe3',lampadaire(torch)))):
        px,fx,fy=shoot(scene,pal,11+k*7,1 if k==1 else None); ys,xs=np.where(px>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; px=px[y0:y1,x0:x1]; frm(os.path.join(ROOT,'art/depot',name+'.frm'),px,fx-x0,fy-y0); made.append(px); print(name,px.shape[::-1])
    if len(sys.argv)>2:
        im=Image.new('RGB',(1500,620),(86,74,58)); x=20
        for px in made: g=Image.fromarray(np.where(px[...,None]>0,pal[px],[86,74,58]).astype(np.uint8)); im.paste(g.resize((g.width*5,g.height*5),0),(x,20)); x+=g.width*5+20
        im.save(sys.argv[2])
