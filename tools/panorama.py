#!/usr/bin/env python3
"""Des scenes larges comme la carte (Fabien : une hauteur fermee ne marche pas dans ce moteur, un pont ou une riviere va d'un bord a l'autre). L'image est cousue de tuiles, toutes prises dans le meme espace : pas de raccord visible.
  python3 tools/panorama.py color.pal dossier nom...      FIN=1 a 3      -> dossier/NOM.png et .txt (la place du point 0,0 dans l'image)
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,wire
from dinosaure import palette,cone,egg,noise
import reperes as R
from reperes import mn,cyl,poutre,roue,loin,mat,BETON,ACIER,BOIS,PLANCHE,ROUGE,JAUNE,BLEU,EAU,VERT,GALET,NOIR,BRIQUE
FIN=int(os.environ.get('FIN','1')); TW,TH=192,220; H0=140.
def falaise(p,avance=16.,creuse=None):
    """La roche naturelle de la carriere, d'un bord a l'autre, son pied le long de y=0."""
    x,y,z=p.T; b=y-avance; d=np.maximum(b,z-H0); k=(b<75)&(b>-75)&(z<H0+30)&(z>-8); d=np.where(k,d,np.where(b>=75,b-62,d))
    if k.any():
        X,Y,Z,B=x[k],y[k],z[k],b[k]; pil=noise(X,Y,Z*.16,30,41); fis=noise(X,Y,Z*.10,9,42); f=((Z+12*noise(X,Y,Z*0,40,43))/31.)%1; marche=5.5*np.clip((f-.72)/.28,0,1)**2
        r=52*(noise(X,Y*0,Z*.05,105,40)-.5)+30*pil+9*fis+5*noise(X,Y,Z*.5,5,44)-marche-17-.10*Z; bord=np.clip((B+66)/44,0,1); haut=Z-H0+bord*(4+18*noise(X,Y,Z*0,46,45)+8*noise(X,Y,Z*0,9,46))
        t=Z-(30-np.maximum(B-6,0)*.58)*np.clip(1.9*noise(X,Y,Z*0,44,47)-.42,0,1.2)-9*(noise(X,Y,Z,9,48)-.5); d[k]=np.minimum(np.maximum(B-r,haut),np.where(B>-8,t,9e9))*.55
    if creuse is not None: d=np.maximum(d,-creuse(p))
    return np.maximum(d,-z)
def roche(p,g,b):
    x,y,z=p.T; n1=noise(x,y,z,2.0,51); n2=noise(x,y,z*.35,7,52); big=noise(x,y,z,55,53); f=noise(x,y,z*.08,5.5,54); s=((z+12*noise(x,y,z*0,40,43)+5*noise(x,y,z,14,55))/7.6)%1; top=g[:,2]>.62; c=np.array([180,147,119.])*(.50+.28*n1+.26*n2+.24*(big-.5))[:,None]; side=~top
    k=side&(f<.33); c[k]*=.55; k=side&(f>.33)&(f<.40); c[k]*=.80; q=noise(x,y,z*.6,26,56)>.56; k=side&(s<.13)&q; c[k]*=.76; b3=((z+16*noise(x,y,z*0,60,59))/43.)%1; k=side&(b3<.09); c[k]*=.66; k=side&(b3>.55); c[k]*=.93; ox=noise(x,y,z*.4,20,57)>.62; c[ox]=c[ox]*.80+np.array([150,98,58])*.17; c[side&(g[:,1]>np.abs(g[:,0]))]*=.90
    terre=np.where(top,np.clip((-y-6)/34+(n2-.5),0,1),0); pied=np.clip(1-z/20,0,1)*.75; terre=np.maximum(terre*(z>40),np.where(z<34,pied,0)); return c*(1-terre[:,None])+np.array([140,107,89])*(.60+.42*n1+.22*n2)[:,None]*terre[:,None],.02
def mouillee(p,g,b):
    """La meme roche, noire et verte la ou l'eau coule depuis longtemps."""
    c,s=roche(p,g,b); x,y,z=p.T; w=np.clip(1-(np.abs(x+6*np.sin(z*.05))-13-9*noise(x,y,z*.2,9,81))/24,0,1)*(z<122); c=c*(1-.52*w[:,None]); m=(noise(x,y,z,6,82)>.52)&(w>.25); c[m]=c[m]*.45+np.array([62,88,46])*.42; return c,.04
def source(p):
    x,y,z=p.T; fente=lambda p: np.maximum(np.abs(x+6*np.sin(z*.05))-(19+7*noise(x*0,y*0,z,16,83))*np.clip((126-z)/34,0,1)-1.2,-(z-30)); ouvre=lambda p: np.maximum(np.maximum(np.abs(x)-60,-(y+34)),fente(p))
    o=[(0,falaise(p,creuse=ouvre))]; o.append((1,np.max([np.abs(x+6*np.sin(z*.05))-12-4*noise(x,y*0,z*.2,6,84)-(64-np.minimum(z,64))*.07,np.abs(y-14-(76-np.minimum(z,76))*.22)-3.4,z-80,-z],0)*.8))
    m=np.hypot((x-14)*.62,y-104); bord=84+22*noise(x,y,z*0,46,85)+7*noise(x,y,z*0,9,86); o.append((1,np.max([m-bord,z-1.6,-z-1],0))); o.append((2,np.max([m-bord-10-6*noise(x,y,z*0,12,87),z-.9,-z-1],0)))
    ruis=np.maximum(np.abs(x-120-30*np.sin(y*.02)-(y-130)*.35)-7-5*noise(x,y,z*0,18,88),np.maximum(150-y,z-1.4)); o.append((1,np.max([ruis,y-430,-z-1],0)))
    tf=[(14+np.cos(a)*r1,104+np.sin(a)*r2) for a,r1,r2 in ((.2,140,84),(.5,132,92),(.9,110,96),(1.3,60,100),(1.8,-10,104),(2.2,60,98),(2.6,128,86),(3.0,142,80),(-.2,146,80),(3.4,150,76))]; d=np.full(len(p),60.)
    for i,(tx,ty) in enumerate(tf):
        k=(np.abs(x-tx)<26)&(np.abs(y-ty)<26)
        if k.any(): d[k]=np.minimum(d[k],np.min([cone(p[k],(tx+j%3*5-5,ty+j%2*6,0),(tx+j%3*5-5+(j*7%9-4)*1.7,ty+j%2*6+(j*5%7-3),20+(i+j*4)%15),1.6,.4) for j in range(8)],0))
    o.append((3,d)); return o
def freres(p):
    """Une seule falaise, deux entrees, a trois cent soixante pixels l'une de l'autre ; devant chacune, son chevalement et ses rails."""
    x,y,z=p.T; E=(-215,215); G=lambda p: np.min([np.maximum(box(p,(e,-10,33),(32,70,36),7),-(y+70)) for e in E],0); o=[(0,falaise(p,creuse=G))]; e_=[]; w=[]; r_=[]
    noirci=np.min([box(p,(e,-62,30),(36,3,40),1) for e in E],0); o.append((4,noirci))
    def bati(q,s):
        L=[poutre(q,(-35,40,0),(-35,40,68),10,10),poutre(q,(35,40,0),(35,40,68),10,10),poutre(q,(-46,40,73),(46,40,73),11,11),poutre(q,(-32,10,0),(-32,10,64),9,9),poutre(q,(32,10,0),(32,10,64),9,9),poutre(q,(-38,10,68),(38,10,68),9,9),poutre(q,(-29,40,56),(-10,40,72),5,5),poutre(q,(29,40,56),(10,40,72),5,5)]
        T=np.array([s*132,88,0.]); t=q-T
        for sx in (-1,1):
            for sy in (-1,1): L.append(poutre(t,(sx*28,sy*26,0),(sx*9,sy*9,158),6.5,6.5))
        for h in (44,98,150): f=28-19*h/158; L+=[poutre(t,(-f,f,h),(f,f,h),4,4.5),poutre(t,(-f,-f,h),(-f,f,h),4,4.5)]
        L+=[poutre(t,(-25,23,8),(17,16,96),3,3.4),poutre(t,(-22,-20,40),(-14,14,96),3,3.4),poutre(t,(s*92,0,0),(s*4,0,152),7,7),box(t,(0,0,158),(17,17,2.6),.4),box(t,(0,0,10),(17,17,9),1.)]
        return np.min(L,0),np.min([roue(t,(0,0,180),20,2.1,'y'),wire(t,[(20,0,180),(14,0,18)],.9),box(t,(-9,0,170),(1.7,5,11),.3),box(t,(9,0,170),(1.7,5,11),.3)],0)
    for e in E:
        s=1 if e>0 else -1; q=p-np.array([e,0,0.]);
        k=(np.abs(q[:,0]-s*90)<230)&(q[:,1]>-40)&(q[:,1]<175); d1=np.full(len(p),40.); d2=np.full(len(p),40.)
        if k.any(): u,v=bati(q[k],s); d1[k]=u; d2[k]=v
        e_.append(d1); w.append(d2)
        fil=[wire(p,[(e-7,-40,2.8),(e-7,190,2.8)],1.1),wire(p,[(e+7,-40,2.8),(e+7,190,2.8)],1.1)]; w.append(np.min(fil,0)); r_.append(np.max([np.abs(x-e)-12,np.abs((y/13.)%1-.5)*13-2.6,z-1.7,-z-.5,-40-y,y-190],0))
        C=p-np.array([e,132 if s<0 else 92,0.]); w.append(np.maximum(box(C,(0,0,18),(12,17,11),2),-box(C,(0,0,26),(10,15,14),1)))
    o.append((1,np.min(e_,0))); o.append((2,np.min(w,0))); o.append((3,np.min(r_,0))); return o
def autoroute(p):
    """L'echangeur, d'un bord a l'autre : il casse au-dessus du camp."""
    x,y,z=p.T; per=150.; cx=(x/per-np.round(x/per))*per; n=noise(x,y,z,9,1)*5; casse=np.maximum(-120-x-9*noise(x*0,y,z,12,2)*2,x-150+9*noise(x*0,y,z,12,5)*2); vide=-np.maximum(-casse,-9e9)
    tab=np.min([np.maximum(np.abs(y)-52,np.abs(z-158)-8),np.maximum(np.abs(np.abs(y)-50)-3.2,np.abs(z-173)-9)],0); tab=np.maximum(tab,np.minimum(120+x,150-x)+4*noise(x,y,z,10,3))
    pil=np.max([np.min([np.hypot(cx,y)-17,np.maximum(np.maximum(np.abs(cx)-17,np.abs(y)-48),np.abs(z-143)-8)],0),z-151,-z],0); tronc=(np.abs(x)<75); pil=np.where(tronc,np.maximum(pil,z-64-14*noise(x,y,z*0,12,6)),pil)
    def dalle(p,X0,Z0,ang,L):
        a=np.radians(ang); c_,s_=np.cos(a),np.sin(a); X=(x-X0)*c_-(z-Z0)*s_; Z=(x-X0)*s_+(z-Z0)*c_; return np.maximum(np.min([np.maximum(np.abs(y+4)-50,np.abs(Z)-8),np.maximum(np.abs(np.abs(y+4)-48)-3.2,np.abs(Z-14)-8)],0),np.abs(X)-L+n)
    chute=mn(dalle(p,-52,76,33,92),dalle(p,112,58,-44,70)); bl=np.min([box(p,(bx,by,r*.5),(r,r*.8,r*.6),1.) for bx,by,r in ((40,70,13),(64,-40,10),(18,84,8),(78,62,7),(-6,72,9),(150,76,9),(-120,78,7),(30,40,11))],0); o=[(0,np.maximum(mn(tab,pil,chute,bl),-z))]
    o.append((1,np.min([wire(p,[(-120,yy,157),(-106+(yy*7%9),yy+2,150-(yy*5%13))],1.) for yy in (-42,-28,-13,2,17,31,44)]+[wire(p,[(150,yy,157),(136-(yy*7%9),yy+2,151-(yy*5%11))],1.) for yy in (-36,-20,-4,12,27,40)],0)))
    ban=np.min([np.max([np.abs(x-bx)-bw,np.abs(y-54.6+1.5*np.sin(z*.13+bx))-.9,-(z-bh-5*noise(x,y*0,z*0,5,3)),z-166],0) for bx,bw,bh in ((-250,26,88),(-176,20,104),(236,24,92))],0); o.append((2,ban)); o.append((3,np.maximum(np.max([np.abs(y)-1.3,np.abs(z-166.4)-.5,np.abs((x/34.)%1-.5)*34-9],0),np.minimum(132+x,162-x)))); return o
def voie(p):
    """La gorge : la voie sort de la falaise et traverse tout ; elle est coupee au milieu, et un wagon pend au bout. Elle va le long de y."""
    q=np.stack([p[:,1],-p[:,0],p[:,2]],1); x,y,z=q.T; per=64.; i=np.round(x/per); cx=x-i*per; trou=(x>-40)&(x<215); L=[]
    r=np.stack([cx,y,z],1)
    for t in (-1,1): L+=[poutre(r,(0,t*42,0),(0,t*15,166),7,7),poutre(r,(0,t*15,0),(0,t*8,166),6,6)]
    for h in (40,88,132): f=42-27*h/166; L.append(poutre(r,(4,-f-3,h),(4,f+3,h),3.4,6))
    L+=[poutre(r,(5,-35,42),(5,22,130),3,5)]; b=np.min(L,0); lo=np.min([poutre(np.stack([((x+per/2)%per)-per/2,y,z],1),(-32,s*34,40),(32,s*26,88),3.4,5) for s in (-1,1)]+[np.maximum(np.abs(np.abs(y)-14)-4,np.abs(z-170)-4)],0); b=np.minimum(b,lo); b=np.where((x>-46)&(x<222),np.maximum(b,np.minimum(x+46,222-x)),b)
    rest=np.min([np.maximum(poutre(q,(64,42,0),(64,22,110),7,7),z-96),poutre(q,(64,-42,0),(66,-22,104),7,7),poutre(q,(128,42,0),(127,28,70),7,7),poutre(q,(128,-42,0),(130,-18,140),7,7),poutre(q,(128,-32,44),(128,32,40),4,6)]+[poutre(q,(a0,b0,2),(a1,b1,4),6,6) for a0,b0,a1,b1 in ((20,46,84,66),(70,-30,140,-10),(150,34,206,20),(96,60,166,48),(30,-10,60,24))],0); o=[(0,np.maximum(mn(b,rest),-z))]
    tr=np.max([np.abs(((x)/11.)%1-.5)*11-3.,np.abs(y)-24,np.abs(z-176)-2.4],0); o.append((1,np.maximum(tr,np.minimum(x+42,218-x)))); rl=np.min([np.maximum(np.hypot(y-s*9,z-180)-1.6,np.minimum(x+46,222-x)) for s in (-1,1)]+[wire(q,[(-46,s*9,180),(-20,s*9+2,168),(-8,s*9+3,146)],1.6) for s in (-1,1)],0)
    a=np.radians(63); c_,s_=np.cos(a),np.sin(a); Q=q-np.array([6,2,96.]); v=np.stack([Q[:,0]*c_-Q[:,2]*s_,Q[:,1],Q[:,0]*s_+Q[:,2]*c_],1); w=np.maximum(box(v,(0,0,6),(62,23,25),1.2),-box(v,(8,-22,4),(15,8,19),.5)); o.append((3,w)); o.append((2,mn(rl,np.min([box(v,(0,0,-22),(66,20,3),.6)]+[roue(v,(k,s*17,-29),7,2.2) for k in (-48,-34,34,48) for s in (-1,1)],0)))); return o
def riviere(p):
    """Le Gue : le lit a sec, d'un bord a l'autre, le long de y ; la route le traversait, le pont est tombe dedans."""
    x,y,z=p.T; m=44*np.sin(y*.0052+.6)+18*np.sin(y*.013); L=104+26*noise(x*0,y,z*0,90,11); lit=np.abs(x-m)-L; creux=-24*np.clip(-lit/36,0,1); fond=(z-creux-3*noise(x,y,z*0,14,12)-1.5*noise(x,y,z*0,4,13))*.7; fond=np.where(lit>8,np.maximum(fond,z+4),fond); h=np.abs(x-m-26-20*np.sin(y*.018))-13-10*noise(x*0,y,z*0,22,14); o=[(0,fond),(1,np.maximum(h,(z+22.5-3*noise(x,y,z*0,3,15)-2*noise(x,y,z*0,9,16)))*.7)]
    k=np.abs(y)<120; g=[np.full(len(p),60.) for _ in range(3)]
    if k.any():
        q=p[k]; m0=44*np.sin(.6); S=R.gue(q-np.array([m0,0,0.])+np.array([26*np.sin(.6),0,0.]))
        for i,(_,d) in enumerate(S[2:5]): g[i][k]=d
    o+=[(2,g[0]),(3,g[1]),(4,g[2])]; return o
def bords_lit(P): x,y=P[:,0],P[:,1]; m=44*np.sin(y*.0052+.6)+18*np.sin(y*.013); L=104+26*noise(x*0,y,x*0,90,11)+12*noise(x,y,x*0,7,17)-4; return np.abs(x-m)<L
def recul(P,haut=H0,lim=118): return None
SCENES={ # scene, matieres, largeur, hauteur, place du point (0,0)
 'source':(source,{0:mouillee,1:EAU,2:GALET,3:VERT},2496,1000,1180,500,'falaise'),
 'freres':(freres,{0:roche,1:BOIS,2:ACIER,3:PLANCHE,4:NOIR},2496,1000,1180,500,'falaise'),
 'autoroute':(autoroute,{0:BETON,1:ACIER,2:ROUGE,3:JAUNE},2496,1000,1180,480,None),
 'voie':(voie,{0:BOIS,1:PLANCHE,2:ACIER,3:BLEU},1296,1000,640,420,None),
 'riviere':(riviere,{0:GALET,1:VERT,2:ACIER,3:PLANCHE,4:BETON},2496,1700,1200,820,'lit')}
def tuile(a):
    name,i,j=a; f,m,W,H,ax,ay,mode=SCENES[name]; right,far,up,look=axes(); X0=i*TW-ax; Y0=(j+1)*TH-ay; B=X0*right-(Y0/np.sin(EL))*far; g=lambda F: (lambda p,n,b: F(p+B,n,b))
    rgb,on,_,_=render(lambda p:f(p+B) if len(p) else [(k,np.zeros(0)) for k in m],{k:g(F) for k,F in m.items()},TW,TH,0,TH,seed=3,n=FIN,dust=.05,bump=.14,shadow=0,amb=.30,depth=(580,1100))
    if not on.any(): return i,j,None
    gx,gy=np.meshgrid(np.arange(TW)+.5,np.arange(TH)+.5-TH)
    if mode=='falaise':
        P=gx.ravel()[:,None]*right-((gy.ravel()+H0*np.cos(EL))/np.sin(EL))[:,None]*far+B; dd=(-P[:,1]).reshape(TH,TW); r=(118+34*noise(P[:,0],P[:,1],P[:,0]*0,34,8)+20*noise(P[:,0],P[:,1],P[:,0]*0,9,9)).reshape(TH,TW); on&=~((dd>r)|((dd>r-16)&(np.add.outer(np.arange(TH),np.arange(TW))%2==0)))
    if mode=='lit':
        G=gx.ravel()[:,None]*right-(gy.ravel()/np.sin(EL))[:,None]*far+B; k=bords_lit(G).reshape(TH,TW); pont=((np.abs(G[:,1]+20)<84)&(np.abs(G[:,0]-44*np.sin(.6))<262)).reshape(TH,TW); on&=k|(pont&((rgb[...,0]-rgb[...,1]>30)|(rgb.max(-1)-rgb.min(-1)<26)))
    return i,j,(rgb,on)
if __name__=='__main__':
    from multiprocessing import Pool; from PIL import Image; import time
    pal=palette(sys.argv[1]); out=sys.argv[2]
    with Pool(12) as q:
        for name in sys.argv[3:]:
            t0=time.time(); f,m,W,H,ax,ay,mode=SCENES[name]; im=np.zeros((-(-H//TH)*TH,-(-W//TW)*TW,4),np.uint8)
            for i,j,r in q.imap_unordered(tuile,[(name,i,j) for j in range(-(-H//TH)) for i in range(-(-W//TW))]):
                if r is not None: px=quant(r[0],r[1],pal); im[j*TH:(j+1)*TH,i*TW:(i+1)*TW]=np.dstack([pal[px],np.where(px>0,255,0)])
            Image.fromarray(im[:H,:W],'RGBA').save(os.path.join(out,'grand_'+name+'.png')); open(os.path.join(out,'grand_'+name+'.txt'),'w').write('%d %d'%(ax,ay)); print(name,round(time.time()-t0),flush=True)
