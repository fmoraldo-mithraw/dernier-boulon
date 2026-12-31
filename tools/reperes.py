#!/usr/bin/env python3
"""Un grand repere par lieu de la deuxieme partie (Fabien : « fais un travail approfondi de personnalisation des lieux, comme la carriere »). Essais a lui montrer avant de refaire les cartes.
  python3 tools/reperes.py color.pal dossier [nom...]     FIN=1 (brouillon) a 3      -> dossier/NOM.png, sur fond transparent, avec le pied de l'objet dans dossier/NOM.txt
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,wire
from dinosaure import palette,cone,egg,noise
FIN=int(os.environ.get('FIN','1')); BIG=9e9
def mn(*a): return np.min(a,0)
def cyl(p,c,r,h): q=p-np.array(c,float); return np.maximum(np.hypot(q[:,0],q[:,1])-r,np.abs(q[:,2]-h/2)-h/2)
def poutre(p,a,b,w,h):
    """Une piece droite de a vers b, large de w, haute de h."""
    a=np.array(a,float); b=np.array(b,float); v=b-a; L=np.linalg.norm(v); v/=L; s=np.cross(v,[0,0,1.]) if abs(v[2])<.95 else np.array([0,1.,0]); s/=np.linalg.norm(s); u=np.cross(s,v); r=p-(a+b)/2; return np.max([np.abs(r@v)-L/2,np.abs(r@s)-w/2,np.abs(r@u)-h/2],0)
def roue(p,c,R,r,axe='y'):
    q=p-np.array(c,float); a,b=(q[:,0],q[:,2]) if axe=='y' else (q[:,1],q[:,2]); e=q[:,1] if axe=='y' else q[:,0]; d=np.hypot(np.hypot(a,b)-R,e)-r; t=np.arctan2(b,a); s=np.abs((t/(np.pi/3)+.5)%1-.5)*(np.pi/3)*np.hypot(a,b); return np.minimum(d,np.max([s-r*.6,np.hypot(a,b)-R,np.abs(e)-r*.6],0))
def loin(p,lo,hi,f):
    """N'evalue f que pres de sa boite : tout le reste reste loin."""
    lo=np.array(lo,float); hi=np.array(hi,float); g=np.linalg.norm(np.maximum(np.maximum(lo-p,p-hi),0),axis=1); d=g+6.; k=g<10
    if k.any(): d[k]=f(p[k])
    return d
# ---- matieres
def mat(base,rouille=0.,strie=None,tache=(60,46,34),clair=1.):
    def f(p,g,b):
        x,y,z=p.T; n1=noise(x,y,z,2.2,61); n2=noise(x,y,z,8,62); big=noise(x,y,z,42,63); run=noise(x,y,z*.10,5,64); c=np.array(base,float)*(.60+.26*n1+.22*n2+.22*(big-.5))[:,None]*clair
        if strie is not None: u=x*strie[0]+y*strie[1]+z*strie[2]; k=np.abs(u%1-.5)>.42; c[k]*=.58
        k=(run>.60)&(np.abs(g[:,2])<.6); c[k]=c[k]*.70+np.array(tache,float)*.20
        if rouille: k=(n2*.55+run*.45)>(1-rouille); c[k]=RUST*(.60+.75*n1[k])[:,None]
        t=g[:,2]>.6; c[t]=c[t]*.72+np.array([128,104,84])*.24; e=np.clip(1-z/9,0,1); c*=(1-.28*e)[:,None]; return c,.05+.25*bool(rouille)
    return f
BETON=mat((150,142,126)); ACIER=mat((112,104,94),.52); BLANC=mat((186,180,164),.38,(0,0,.055)); BOIS=mat((132,102,72),0); PLANCHE=mat((116,90,64),0,(.12,.12,0)); NOIR=mat((52,46,42)); BRIQUE=mat((132,72,54),0,(0,0,.16))
ROUGE=lambda p,g,b:(np.array([142,34,26])*(.55+.55*noise(*p.T,3,65)+.25*np.sin(p[:,0]*.35))[:,None],.05)
BLEU=mat((84,110,126),.44,(0,0,.09)); JAUNE=lambda p,g,b:(np.array([172,138,58])*(.6+.4*noise(*p.T,2,66))[:,None],.05)
def OS(p,g,b):
    """De vieux os : jaunis, fendus en long, de la terre dans les creux et au pied."""
    x,y,z=p.T; n1=noise(x,y,z,2,61); n2=noise(x,y,z,9,62); f=np.abs(noise(x*1.,y,z*.5,5,63)-.5)<.014; c=np.array([190,172,134])*(.48+.34*n1+.26*n2)[:,None]; c[f]*=.5; s=np.clip(1.05-z/26,0,1)*.65+np.clip((n2-.55)*2.6,0,1)*.45; s=np.clip(s,0,.85); return c*(1-s[:,None])+np.array([112,90,68])*(.5+.5*n1)[:,None]*s[:,None],.03
def EAU(p,g,b):
    x,y,z=p.T; w=noise(x+6*noise(x,y,z*0,18,67),y*1.7,z*0,9,68); c=np.array([52,98,104])*(.62+.62*w)[:,None]; k=w>.74; c[k]=c[k]*.6+np.array([120,150,148])*.38; return c,.18
def DORMANTE(p,g,b):
    """L'eau d'un bassin de pompage : elle dort. Vert-gris, sombre au milieu, un depot et de l'ecume le long du beton. La premiere etait d'un bleu de piscine (Fabien)."""
    x,y,z=p.T; w=noise(x+6*noise(x,y,z*0,18,67),y*1.7,z*0,9,68); n=noise(x,y,z*0,3,71); c=np.array([60,68,50])*(.66+.42*w+.16*n)[:,None]; k=w>.80; c[k]=c[k]*.75+np.array([96,104,88])*.25
    e=1.25; bord=np.minimum(66-np.abs(x/e-110),48-np.abs(y/e-30));   # e : ECH de la station
    s=np.clip(1-(bord-1)/11+(noise(x,y,z*0,7,72)-.5)*1.3,0,1)*.62; return c*(1-s[:,None])+np.array([108,98,66])*(.62+.42*n)[:,None]*s[:,None],.07
def BRUNE(p,g,b): c,s=EAU(p,g,b); return c@np.array([[.42,.31,.18],[.42,.31,.18],[.16,.12,.07]]).astype(float),.05
def TERRE(p,g,b): x,y,z=p.T; n1=noise(x,y,z,2,69); n2=noise(x,y,z,8,70); return np.array([140,110,88])*(.50+.40*n1+.24*n2)[:,None],.02
def ROCHE(p,g,b):
    from carriere import roche
    x,y,z=p.T; n1=noise(x,y,z,2.0,51); n2=noise(x,y,z*.35,7,52); big=noise(x,y,z,55,53); f=noise(x,y,z*.08,5.5,54); side=g[:,2]<.62; c=np.array([180,147,119.])*(.50+.28*n1+.26*n2+.24*(big-.5))[:,None]; k=side&(f<.33); c[k]*=.55; b3=((z+16*noise(x,y,z*0,60,59))/43.)%1; k=side&(b3<.09); c[k]*=.66; t=~side; c[t]=np.array([140,107,89])*(.58+.42*n1+.22*n2)[t][:,None]; return c,.02
def GALET(p,g,b): x,y,z=p.T; n1=noise(x,y,z,1.6,71); n2=noise(x,y,z,13,72); c=np.array([150,126,102])*(.42+.42*n1+.30*n2)[:,None]; fis=np.abs(noise(x,y,z*0,11,73)-.5)<.035; c[fis]*=.45; return c,.02
def SUIE(p,g,b):
    """Des briques qui ont brule (Fabien : « la cheminee doit etre plus sale ») : noires en haut et autour du foyer, des coulures, des joints manges, des briques parties, du sel au pied."""
    x,y,z=p.T; n1=noise(x,y,z,2.0,91); n2=noise(x,y,z,8,92); run=noise(x,y,z*.07,4.5,93); u=np.where(np.abs(g[:,1])>np.abs(g[:,0]),x,y); rang=np.floor(z/6.2); br=np.floor((u+(rang%2)*6.5)/13.); h=((br*73856093+rang*19349663).astype(np.int64)*1103515245+12345>>7)%1000/999.
    c=np.array([116,66,50.])*(.46+.30*n1+.20*n2+.30*(h-.5))[:,None]; j=(np.abs((z/6.2)%1-.5)>.40)|(np.abs(((u+(rang%2)*6.5)/13.)%1-.5)>.45); c[j]=np.array([74,64,54])*(.5+.5*n1[j])[:,None]; k=(h>.90)&~j; c[k]*=.42
    s=np.clip((z-84)/46,0,1)*(.45+.8*n2)+np.clip(1-np.hypot((x+60)*.8,z-20)/40,0,1)*1.1+np.clip((run-.50)*3.4,0,1)*np.clip((z-20)/60,0,1)*.9; s=np.clip(s,0,.92); c=c*(1-s[:,None])+np.array([26,23,21])*(.7+.6*n1)[:,None]*s[:,None]
    e=np.clip(1-z/13,0,1)*(n2>.34); c=c*(1-.7*e[:,None])+np.array([150,138,120])*(.5+.4*n1)[:,None]*.7*e[:,None]; d=g[:,2]>.6; c[d]=c[d]*.6+np.array([60,52,46])*.4; return c,.01
def SEL(p,g,b): x,y,z=p.T; n1=noise(x,y,z,1.6,74); n2=noise(x,y,z,12,75); big=noise(x,y,z*0,46,78); c=np.array([138,122,104])*(.50+.32*n1+.24*n2)[:,None]; s=np.clip((big-.40)*2.4,0,1)*(.4+.6*n2); c=c*(1-.55*s[:,None])+np.array([172,160,142])*(.56+.34*n1)[:,None]*.55*s[:,None]; fis=np.abs(noise(x,y,z*0,17,76)-.5)<.03; c[fis]=np.array([104,86,70]); return c,.01      # terne et sale (Fabien : « le sel est trop clair »)
VERT=lambda p,g,b:(np.array([74,104,56])*(.45+.8*noise(*p.T,2,77))[:,None],.02)
def rocher(b,p,haut,ampl=1.):
    """Roche naturelle autour d'une distance b au bord, haute de haut : piliers, bancs, eboulis."""
    x,y,z=p.T; d=np.maximum(b,z-haut); k=(b<70)&(b>-70)&(z<np.max(haut)+26)
    if k.any():
        X,Y,Z,B=x[k],y[k],z[k],b[k]; h=haut[k] if np.ndim(haut) else haut; r=ampl*(28*noise(X,Y,Z*.16,28,41)+9*noise(X,Y,Z*.10,9,42)+5*noise(X,Y,Z*.5,5,44)-20-.05*Z); d[k]=np.maximum(B-r,Z-h+14*noise(X,Y,Z*0,40,45)+6*noise(X,Y,Z*0,9,46))*.55
    return np.maximum(d,-z)
# ---- les lieux
def pont_autoroute(p):
    """Le camp khan : un echangeur effondre. Le tablier casse net, un morceau a glisse jusqu'au sol."""
    x,y,z=p.T; n=noise(x,y,z,9,1)*5; o=[]
    tab=np.maximum(np.min([box(p,(-150,0,158),(190,52,8),1),box(p,(-150,-50,173),(190,3.2,9),.6),box(p,(-150,50,173),(190,3.2,9),.6)],0),x-22-9*noise(x*0,y,z,12,2)*2)
    a=np.radians(-37); c_,s_=np.cos(a),np.sin(a); X=(x-118)*c_-(z-78)*s_; Z=(x-118)*s_+(z-78)*c_; q=np.stack([X,y+6,Z],1); chute=np.maximum(np.min([box(q,(0,0,0),(98,50,8),1),box(q,(0,-48,14),(98,3.2,8),.6),box(q,(0,48,14),(98,3.2,8),.6)],0),np.abs(X)-92+n)
    pil=np.min([np.min([cyl(p,(px,0,0),17,140),box(p,(px,0,143),(17,48,8),2)],0) for px in (-270,-110)]+[np.maximum(np.min([cyl(p,(262,0,0),17,150),box(p,(262,0,143),(17,48,8),2)],0),z-150+n)],0); bloc=np.min([box(p,(bx,by,r*.5),(r,r*.8,r*.6),1.) for bx,by,r in ((192,30,13),(214,-24,9),(186,-44,8),(228,40,7),(40,44,8),(62,58,6),(204,62,6))],0)
    o.append((0,mn(tab,chute,pil,bloc))); fer=np.min([wire(p,[(22,yy,157+(yy%3)),(36+(yy*7%9),yy+2,150-(yy*5%13))],1.0) for yy in (-42,-28,-13,2,17,31,44)],0); o.append((1,fer))
    o.append((2,np.minimum(np.max([np.abs(x+190)-24,np.abs(y-54.5+1.5*np.sin(z*.13))-.9,-(z-92-5*noise(x,y*0,z*0,5,3)),z-166],0),np.max([np.abs(x+20)-19,np.abs(y-54.5+1.5*np.sin(z*.11+1))-.9,-(z-104-5*noise(x,y*0,z*0,5,4)),z-166],0))))
    o.append((3,np.max([np.abs(y)-1.3,np.abs(z-166.4)-.5,np.abs((x/34.)%1-.5)*34-9,x-14,-x-330],0))); return o
def chateau_eau(p):
    """La Station : un chateau d'eau qu'on voit de la ville, un bassin de beton, et le tuyau qui part."""
    x,y,z=p.T; o=[]; q=p-np.array([-70,0,0.]); X,Y,Z=q.T; r=np.hypot(X,Y)
    pieds=[cone(q,(sx*50,sy*50,0),(sx*36,sy*36,150),4.6,4.) for sx in (-1,1) for sy in (-1,1)]; e=[]
    for h0,h1 in ((8,76),(80,146)):
        f0,f1=50-14*h0/150,50-14*h1/150
        for s in (-1,1): e+=[wire(q,[(-f0,s*f0,h0),(f1,s*f1,h1)],1.5),wire(q,[(f0,s*f0,h0),(-f1,s*f1,h1)],1.5),wire(q,[(s*f0,-f0,h0),(s*f1,f1,h1)],1.5),wire(q,[(s*f0,f0,h0),(s*f1,-f1,h1)],1.5)]
        e+=[wire(q,[(-f1,-f1,h1),(f1,-f1,h1),(f1,f1,h1),(-f1,f1,h1),(-f1,-f1,h1)],1.9)]
    o.append((1,np.min(pieds+e+[np.maximum(np.abs(r-66)-6,np.abs(Z-152)-2.),np.max([np.hypot(np.abs(r-71)-.1,np.abs((Z-161)%9-4.5))-1.,-(Z-154),Z-172],0),cyl(q,(0,0,0),7,150),wire(q,[(58,18,0),(58,18,150)],1.4),wire(q,[(58,27,0),(58,27,150)],1.4)]+[wire(q,[(58,18,k),(58,27,k)],1.) for k in range(8,150,10)],0)))
    o.append((0,mn(np.maximum(r-59,np.abs(Z-190)-36),np.maximum(r*.50+(Z-256)*.866,-(Z-226)),np.maximum(r-63,np.abs(Z-227)-2)))); 
    ours=np.max([np.abs(Y-59*np.sqrt(np.clip(1-(X/59)**2,0,1)))-1.2,np.abs(Z-190)-12,np.abs(X)-44,-Y],0); o.append((4,np.max([ours,np.abs(Z-190)-5],0)))
    B=p-np.array([110,30,0.]); mur=np.maximum(box(B,(0,0,13),(74,56,13),1.5),-box(B,(0,0,20),(66,48,18),1.)); o.append((2,mn(mur,box(p,(-6,38,7),(5,9,7),1),box(p,(196,38,7),(5,9,7),1)))); o.append((3,box(B,(0,0,9),(66,48,9),.3)))
    o.append((1,np.min([wire(p,[(-70,0,9),(-70,38,15),(40,38,15)],8.),wire(p,[(180,38,15),(330,38,15)],8.),np.hypot(np.hypot(y-38,z-15)-8.5,(x+30)%52-26)-2.2+np.where((x>38)&(x<182)|(x<-66)|(x>326),50,0)],0))); return o
def source(p):
    """La Source : un cirque de roche, une fente, et l'eau qui en tombe."""
    x,y,z=p.T; r=np.hypot(x,y*1.05); a=np.arctan2(-y,x); ouvert=np.clip((np.cos(a-1.35)+.62)/.9,0,1); haut=150*ouvert+4; bord=np.maximum(138-r+0*x,np.where(ouvert>0,-1,60)); ext=r-250-26*noise(x,y,z*0,60,7); b=np.maximum(bord,ext*.8); o=[(0,rocher(b,p,haut,.62))]
    P=np.max([np.hypot(x-6,y-12)-104-10*noise(x,y,z*0,24,8),z-2.2,-z-1],0); o.append((1,P)); o.append((2,np.max([np.hypot(x-6,y-12)-118-12*noise(x,y,z*0,20,9),z-1.2,-z-1],0)))
    ch=np.max([np.abs(x-26-5*np.sin(z*.05))-9-3*noise(x,y*0,z*.2,6,10),np.abs(y+126-(110-z)*.24)-3,z-112,-z],0); o.append((3,ch*.8)); o.append((4,np.min([egg(p,(26+dx,-92+dy,2),(9,7,4)) for dx,dy in ((-14,6),(0,12),(13,4))],0)))
    t=[(-92,46),(-104,18),(-70,80),(98,60),(112,28),(72,92),(-20,108),(20,112),(-52,98)]; o.append((5,np.min([cone(p,(tx+k%3*4-4,ty+k%2*5,0),(tx+k%3*4-4+(k*7%9-4)*1.6,ty+k%2*5+(k*5%7-3),22+k*4%13),1.5,.4) for tx,ty in t for k in range(7)],0))); return o
def gue(p):
    """Le Gue : la riviere partie, son lit de galets, et le pont tombe dedans."""
    x,y,z=p.T; m=26*np.sin(y*.011+.6); L=118+16*noise(x*0,y,z*0,60,11); lit=np.abs(x-m)-L; creux=-22*np.clip(-lit/34,0,1); fond=(z-creux-3*noise(x,y,z*0,14,12)-1.5*noise(x,y,z*0,4,13))*.7; fond=np.where(lit>8,np.maximum(fond,z+4),fond); o=[(0,fond)]
    h=np.abs(x-m-24-16*np.sin(y*.026))-15-9*noise(x*0,y,z*0,22,14); o.append((1,np.maximum(h,(z+20.5-3*noise(x,y,z*0,3,15)-2*noise(x,y,z*0,9,16)))*.7))
    def trav(q): 
        X,Y,Z=q.T; e=[]
        for s in (-1,1):
            e+=[poutre(q,(-105,s*34,0),(105,s*34,0),5,7),poutre(q,(-78,s*34,58),(78,s*34,58),5,6)]
            for k in range(-3,4): e.append(poutre(q,(k*26,s*34,0),(k*26,s*34,58),3.4,3.4))
            for k in range(-3,3): e.append(poutre(q,(k*26,s*34,58 if k%2 else 0),((k+1)*26,s*34,0 if k%2 else 58),2.6,2.6))
            e+=[poutre(q,(-105,s*34,0),(-78,s*34,58),4,5),poutre(q,(105,s*34,0),(78,s*34,58),4,5)]
        for k in range(-3,4): e.append(poutre(q,(k*26,-34,58),(k*26,34,58),2.6,3))
        return np.min(e,0),np.maximum(np.max([np.abs(X)-105,np.abs(Y)-31,np.abs(Z-3)-1.8],0),4.-np.hypot((X-30)*.5,Y-8)*.25)
    f1=loin(p,(-250,-60,-10),(-20,60,90),lambda q:trav(q-np.array([-134,0,14.]))[0]); g1=loin(p,(-250,-60,-10),(-20,60,90),lambda q:trav(q-np.array([-134,0,14.]))[1])
    a=np.radians(25); c_,s_=np.cos(a),np.sin(a); q2=np.stack([(x-68)*c_-(z+2)*s_,y-4,(x-68)*s_+(z+2)*c_],1); f2=trav(q2)[0]; g2=trav(q2)[1]; o.append((2,mn(f1,f2))); o.append((3,mn(g1,g2)))
    o.append((4,mn(box(p,(-244,0,4),(16,44,10),1),box(p,(-24,0,-6),(9,42,16),1),box(p,(190,0,4),(18,44,12),1)))); return o
def os_geants(p):
    """Le camp des os : une bete que des gens d'avant-guerre avaient commence a deterrer. Les Khans dorment dans la cage thoracique."""
    x,y,z=p.T; o=[]; e=[]
    for i in range(9):
        cx=-150+i*38; f=.62+.42*np.sin((i+1.2)/10*np.pi); casse={2:.62,5:.45,7:.7}.get(i,1.)
        for s in (-1,1):
            fin=casse if s==(1 if i%2 else -1) else 1.; pts=[(cx+10*np.sin(t*1.4),s*84*f*np.sin(t*np.pi*.62+.12),132*f*np.cos(t*np.pi*.5)**.8 if t<1 else 0) for t in np.linspace(0,fin,7)]
            for k in range(6): e.append((min(pts[k][0],pts[k+1][0]),pts[k],pts[k+1],6.4*f*(1-.10*k),6.4*f*(1-.10*(k+1))))
    e2=[(cx-9,(cx-9,0,136*f),(cx+9,0,136*f),9*f,8*f) for cx,f in ((-150+i*19,.62+.42*np.sin((i/2+1.2)/10*np.pi)) for i in range(17))]; e2+=[(170+k*24,(170+k*24,4*k,max(0,78-k*k*3.4)),(192+k*24,4*k+4,max(0,78-(k+1)**2*3.4)),8-k*.9,7-k*.9) for k in range(5)]
    d=np.full(len(p),40.)
    for x0,a,b,r0,r1 in e+e2:
        k=(np.abs(x-a[0])<46)
        if k.any(): d[k]=np.minimum(d[k],cone(p[k],a,b,r0,r1))
    H=p-np.array([-232,14,0.]); X,Y,Z=H.T; cr=mn(egg(H,(16,0,34),(46,30,30)),egg(H,(-40,0,24),(46,20,18))); cr=np.maximum(cr,-mn(egg(H,(10,28,40),(14,12,12)),egg(H,(-4,-28,40),(14,12,12)),egg(H,(-66,14,32),(8,8,6)),egg(H,(38,24,30),(12,12,10)))); cr=np.maximum(cr,-(Z-10-.06*(X+80))); dents=np.min([cone(H,(-78+k*11,s*(8+k*1.5),14),(-79+k*11,s*(8.6+k*1.5),-1),3.,.6) for k in range(7) for s in (-1,1)],0); mach=mn(cone(H,(30,16,8),(-70,9,3),6,4),cone(H,(30,-16,8),(-70,-9,3),6,4)); o.append((0,mn(d,cr,dents,mach)))
    o.append((1,np.max([np.abs(y-3)-1.,np.abs(x-34)-30-0*x,-(z-62-7*noise(x,y*0,z*0,6,20)),z-118],0))); foss=(z-9*np.exp(-((np.abs(y)-104)/20)**2)*(noise(x,y,z*0,26,21)+.3)*((np.abs(x)<215)))*.7; o.append((2,np.where((np.abs(y)<140)&(np.abs(x)<228),np.maximum(foss,.8-z+0*z),30.))); return o
def citernes(p):
    """Trois-Citernes : deux debout, la troisieme eventree."""
    x,y,z=p.T; o=[]
    def cuve(q,fer=1.):
        X,Y,Z=q.T; r=np.hypot(X,Y); pied=np.min([poutre(q,(sx*30,sy*30,0),(sx*28,sy*28,78),7,7) for sx in (-1,1) for sy in (-1,1)]+[poutre(q,(-30,s*30,8),(28,s*28,72),3.4,3.4) for s in (-1,1)]+[poutre(q,(s*30,-30,8),(s*28,28,72),3.4,3.4) for s in (-1,1)]+[box(q,(0,0,81),(46,46,4),.6)],0); c=np.maximum(r-(47-.05*(Z-85)),np.abs(Z-128)-43); toit=np.maximum(r*.54+(Z-196)*.84,-(Z-170)); cer=np.min([np.hypot(r-(47.6-.05*(h-85)),Z-h)-1.3 for h in (93,107,122,138,155,167)],0); return pied,c,toit,cer
    A=cuve(p-np.array([-190,-10,0.])); B=cuve(p-np.array([-28,6,0.])); C=p-np.array([152,20,46.]); q=np.stack([C[:,2],C[:,1],-C[:,0]],1); r=np.hypot(q[:,0],q[:,1]); vide=np.maximum(np.maximum(r-47,np.abs(q[:,2])-46),-np.maximum(r-42.5,-(q[:,2]+60))); a=np.arctan2(q[:,1],q[:,0]); vide=np.maximum(vide,-(np.maximum(np.abs(a-1.0)-.42,-(q[:,2]+80))*30)); cer=np.min([np.hypot(r-47.8,q[:,2]-h)-1.3 for h in (-40,-20,8,34)],0)
    pl=np.min([poutre(p,(a0,b0,2),(a1,b1,3),8,3) for a0,b0,a1,b1 in ((214,60,262,84),(206,84,256,70),(226,26,280,38),(96,78,140,96),(212,-10,262,4))]+[poutre(p,(62,-36,0),(72,-30,60),7,7),poutre(p,(66,40,3),(120,72,5),7,7)],0)
    o.append((0,mn(A[1],B[1],vide,pl))); o.append((1,mn(A[0],B[0]))); o.append((2,mn(A[3],B[3],cer,A[2],B[2],wire(p,[(-190,47,92),(-190,52,40),(-190,66,8)],3.2),wire(p,[(-28,63,92),(-28,68,40),(-28,82,8)],3.2)))); o.append((3,np.max([np.hypot((x-210)*.75,y-40)-60-16*noise(x,y,z*0,24,30),z-1.2,-z-1],0))); return o
def saltfork(p):
    """Salt Fork : une croute de sel, une cheminee debout, des poutres noires, une eolienne qui ne tourne plus."""
    x,y,z=p.T; o=[(0,np.max([np.hypot(x*.62,y)-168-30*noise(x,y,z*0,40,31)-10*noise(x,y,z*0,9,32),z-1.3-1.2*noise(x,y,z*0,5,33),-z-1],0))]
    ch=np.maximum(np.min([box(p,(-60,-30,70),(17,13,70),1.),box(p,(-60,-30,18),(34,20,18),1.5),box(p,(-60,-30,138),(20,16,4),.8)],0),-mn(box(p,(-60,-8,13),(17,14,12),1.),box(p,(-60,-30,140),(11,7,20),.5))); o.append((1,ch))
    pt=[((-150,-60,0),(-150,-60,78)),((-150,-60,74),(-86,-52,62)),((30,-50,0),(34,-48,96)),((30,-50,92),(-40,-46,84)),((-150,60,0),(-146,60,52)),((-150,-60,50),(-148,60,46)),((28,58,0),(24,62,34)),((-120,40,3),(-40,66,30)),((-20,30,2),(50,10,6)),((-100,70,3),(-30,84,4)),((-92,-10,3),(-10,20,24)),((30,-50,60),(28,58,30))]; o.append((2,np.min([poutre(p,a,b,7,7) for a,b in pt],0)))
    E=p-np.array([170,-10,0.]); e=[cone(E,(sx*28,sy*28,0),(sx*5,sy*5,168),2.6,1.8) for sx in (-1,1) for sy in (-1,1)]
    for h0,h1 in ((6,56),(60,108),(112,158)):
        f0,f1=28-23*h0/168,28-23*h1/168
        for s in (-1,1): e+=[wire(E,[(-f0,s*f0,h0),(f1,s*f1,h1)],1.),wire(E,[(s*f0,-f0,h0),(s*f1,f1,h1)],1.)]
        e.append(wire(E,[(-f1,-f1,h1),(f1,-f1,h1),(f1,f1,h1),(-f1,f1,h1),(-f1,-f1,h1)],1.2))
    X,Y,Z=(E-np.array([0,14,176.])).T; rr=np.hypot(X,Z); t=np.arctan2(Z,X); sec=((t/(2*np.pi/14))%1); pale=np.max([np.abs(sec-.5)*rr*.45-rr*.10,rr-40,12-rr,np.abs(Y+(sec-.5)*rr*.16)-1.1],0); num=np.floor(t/(2*np.pi/14)); pale=np.where(np.isin(num,(2,3,-5)),30,pale*.7); e+=[pale,wire(E,[(0,16,176),(0,-46,176)],2.),np.max([np.abs(E[:,0])-1.2,np.abs(E[:,1]+58)-17,np.abs(E[:,2]-178)-13],0),np.hypot(np.hypot(X,Z)-27,Y)-1.]; o.append((3,np.min(e,0)))
    o.append((1,np.maximum(np.maximum(np.hypot(x-104,y-74)-20,np.maximum(z-17,-z)),-np.maximum(np.hypot(x-104,y-74)-14,-(z+9))))); return o
def deux_freres(p):
    """Les Trois-Freres... qui ne sont que deux : une seule colline, un chevalement de chaque cote, et une molette qui grince."""
    x,y,z=p.T; r=np.hypot(x*.62,(y+20)*1.0); haut=np.clip(128-(r*.86)**1.0*1.0,2,124)+18*noise(x,y,z*0,70,34)-6; b=r-128-14*noise(x,y,z*0,40,35); col=np.maximum((z-haut+10*noise(x,y,z,18,36)+4*noise(x,y,z,6,37))*.6,b*.8); G=[]
    for s in (-1,1): G.append(np.maximum(box(p,(s*96,66,22),(20,46,24),4),-(y-14)))
    col=np.maximum(col,-np.min(G,0)); o=[(0,np.maximum(col,-z))]; e=[]; w=[]
    for s in (-1,1):
        cx=s*96; e+=[poutre(p,(cx-22,74,0),(cx-22,74,44),7,7),poutre(p,(cx+22,74,0),(cx+22,74,44),7,7),poutre(p,(cx-28,74,46),(cx+28,74,46),8,8)]
        T=(s*170,64); e+=[poutre(p,(T[0]-26,T[1]-24,0),(T[0]-9,T[1]-9,150),6,6),poutre(p,(T[0]+26,T[1]-24,0),(T[0]+9,T[1]-9,150),6,6),poutre(p,(T[0]-26,T[1]+24,0),(T[0]-9,T[1]+9,150),6,6),poutre(p,(T[0]+26,T[1]+24,0),(T[0]+9,T[1]+9,150),6,6),poutre(p,(T[0]-s*92,T[1],0),(T[0],T[1],146),6,6)]
        for h in (46,96,146): f=26-17*h/150; e+=[poutre(p,(T[0]-f,T[1]+f,h),(T[0]+f,T[1]+f,h),4,4),poutre(p,(T[0]-f,T[1]-f,h),(T[0]-f,T[1]+f,h),4,4)]
        e+=[poutre(p,(T[0]-24,T[1]+22,6),(T[0]+16,T[1]+15,94),3,3),box(p,(T[0],T[1],150),(16,16,2.4),.4)]; w+=[roue(p,(T[0],T[1],170),19,2.,'y'),wire(p,[(T[0]+19,T[1],170),(T[0]+19,T[1],0)],.9),box(p,(T[0]-9,T[1],160),(1.6,5,10),.3),box(p,(T[0]+9,T[1],160),(1.6,5,10),.3)]
    o.append((1,np.min(e,0))); rail=[]
    for s in (-1,1): rail+=[wire(p,[(s*96-7,40,2.6),(s*96-7,168,2.6)],1.1),wire(p,[(s*96+7,40,2.6),(s*96+7,168,2.6)],1.1)]
    o.append((2,np.min(w+rail,0))); o.append((3,np.maximum(np.minimum(np.abs(x-96),np.abs(x+96))-12,np.max([np.abs(((y)/13.)%1-.5)*13-2.6,z-1.6,-z-.5,40-y,y-168],0)))); C=p-np.array([-96,136,0.]); o.append((2,np.maximum(box(C,(0,0,18),(12,17,11),2),-box(C,(0,0,25),(10,15,13),1)))); return o
def tresteau(p):
    """La gorge : un viaduc de bois coupe en deux, et un wagon qui pend encore au bout."""
    x,y,z=p.T; e=[]
    for i,cx in enumerate((-250,-190,-130,-70)):
        for t in (-1,1): e+=[poutre(p,(cx,t*40,0),(cx,t*15,166),7,7),poutre(p,(cx,t*14,0),(cx,t*8,166),6,6)]
        for h in (40,88,132): f=40-25*h/166; e.append(poutre(p,(cx+4,-f-3,h),(cx+4,f+3,h),3.4,6))
        e+=[poutre(p,(cx+5,-34,42),(cx+5,22,130),3,5)]
        if i<3: e+=[poutre(p,(cx,34,40),(cx+60,26,88),3.4,5),poutre(p,(cx,27,88),(cx+60,34,40),3.4,5)]
    e+=[poutre(p,(250,40,0),(247,22,96),7,7),poutre(p,(250,-40,0),(252,-20,120),7,7),poutre(p,(250,-32,48),(250,32,44),4,6),poutre(p,(-280,14,170),(-52,14,170),8,8),poutre(p,(-280,-14,170),(-52,-14,170),8,8)]; o=[(0,np.min(e,0))]
    tr=np.max([np.abs(((x)/11.)%1-.5)*11-3.,np.abs(y)-24,np.abs(z-176)-2.4,-x-282,x+44],0); o.append((1,tr)); rl=[wire(p,[(-282,s*9,180),(-48,s*9,180),(-22,s*9+2,168),(-10,s*9+3,146)],1.5) for s in (-1,1)]; o.append((2,np.min(rl,0)))
    a=np.radians(63); c_,s_=np.cos(a),np.sin(a); Q=p-np.array([4,2,96.]); q=np.stack([Q[:,0]*c_-Q[:,2]*s_,Q[:,1],Q[:,0]*s_+Q[:,2]*c_],1); w=np.maximum(box(q,(0,0,6),(62,23,25),1.2),-box(q,(8,22,4),(15,8,19),.5)); o.append((3,w)); o.append((2,np.min([box(q,(0,0,-22),(66,20,3),.6)]+[roue(q,(k,s*17,-29),7,2.2) for k in (-48,-34,34,48) for s in (-1,1)],0)))
    o.append((0,np.min([poutre(p,(a0,b0,2),(a1,b1,4),6,6) for a0,b0,a1,b1 in ((30,40,96,62),(60,-30,130,-12),(110,30,170,18),(150,58,210,44),(84,8,120,54))],0))); return o
def seul(f,garde,coupe=None):
    """La meme scene, dont on ne garde que certaines matieres, et une moitie."""
    def h(p):
        o=[(m,d) for m,d in f(p) if m in garde]; return o if coupe is None else [(m,np.maximum(d,coupe(p))) for m,d in o]
    return h
def pont(p): return seul(gue,(2,3,4))(p+np.array([26*np.sin(.6),0,0.]))
def poutres(p): return [(m,np.maximum(d,-(np.hypot(p[:,0]+60,p[:,1]+30)-46)) if m==2 else d) for m,d in saltfork(p) if m==2]
def cheminee(p): x,y,z=p.T; k=np.maximum(np.abs(x+60)-46,np.abs(y+26)-40); return [(1,np.maximum(d,k)) for m,d in saltfork(p) if m==1]
def eolienne(p): return [(3,d) for m,d in saltfork(p) if m==3]
LIEUX={ # nom : (scene, matieres, largeur, hauteur, x du pied, y du pied, profondeur)
 'camp_khan':(pont_autoroute,{0:BETON,1:ACIER,2:ROUGE,3:JAUNE},660,370,350,250,(420,900)),
 'station':(chateau_eau,{0:BLANC,1:ACIER,2:BETON,3:DORMANTE,4:ROUGE},560,400,190,300,(360,800)),
 'source':(source,{0:ROCHE,1:EAU,2:GALET,3:EAU,4:EAU,5:VERT},620,430,310,270,(420,900)),
 'gue':(gue,{0:GALET,1:VERT,2:ACIER,3:PLANCHE,4:BETON},640,430,320,215,(420,900)),
 'camp_os':(os_geants,{0:OS,1:ROUGE,2:TERRE},640,360,330,235,(420,900)),
 'trois_citernes':(citernes,{0:BOIS,1:BOIS,2:ACIER,3:GALET},640,360,290,260,(380,850)),
 'saltfork':(saltfork,{0:SEL,1:SUIE,2:NOIR,3:ACIER},640,400,320,280,(400,900)),
 'freres':(deux_freres,{0:ROCHE,1:BOIS,2:ACIER,3:PLANCHE},640,400,310,240,(400,900)),
 'station_brune':(chateau_eau,{0:BLANC,1:ACIER,2:BETON,3:BRUNE,4:ROUGE},560,400,190,300,(360,800)),
 'pont':(pont,{2:ACIER,3:PLANCHE,4:BETON},640,430,320,215,(420,900)),
 'os_loin':(seul(os_geants,(0,1),lambda p:p[:,1]-1.),{0:OS,1:ROUGE},640,360,330,235,(420,900)), 'os_pres':(seul(os_geants,(0,),lambda p:-(p[:,1]-1.)),{0:OS},640,360,330,235,(420,900)), 'os_fosse':(seul(os_geants,(2,)),{2:TERRE},640,360,330,235,(420,900)),
 'poutres':(poutres,{2:NOIR},640,400,320,280,(400,900)), 'cheminee':(cheminee,{1:SUIE},640,400,320,280,(400,900)), 'eolienne':(eolienne,{3:ACIER},640,400,320,280,(400,900)),
 'gorge':(tresteau,{0:BOIS,1:PLANCHE,2:ACIER,3:BLEU},640,400,300,285,(400,850))}
ECH={'station':1.25,'station_brune':1.25,'trois_citernes':1.35,'pont':1.75,'os_loin':1.4,'os_pres':1.4,'os_fosse':1.4,'cheminee':1.6,'poutres':1.35,'eolienne':1.6}      # la taille d'un personnage : 67 unites (Fabien : « trop petits par rapport au reste »)
def peau(p):
    """La carte du camp des os : une peau de brahmine tendue sur une caisse, attachee aux coins, avec les pattes qui pendent."""
    x,y,z=p.T; o=[(0,box(p,(0,0,17),(30,22,16),.8))]; u,v=x/40.,y/31.; r=np.hypot(u,v*1.0)*(1-.22*np.abs(np.sin(2*np.arctan2(v,u)))**3)-.98-.10*(noise(x,y,z*0,9,131)-.5); bord=np.maximum(np.abs(x)-31,np.abs(y)-23); h=35.5-np.clip(bord,0,40)*1.75+1.3*noise(x,y,z*0,12,132); d=np.maximum(np.abs(z-h)*.48-.9,r*26); o.append((1,np.maximum(d,-z)))
    o.append((2,np.min([wire(p,[(sx*24,sy*17,37),(sx*33,sy*25,30),(sx*33,sy*25,6)],.8) for sx in (-1,1) for sy in (-1,1)],0))); return o
def PEAU(p,g,b):
    """Du cuir brun et blanc, le poil parti par plaques ; la route au charbon, le puits, les quatre maisons, et la tache a la place de la ville."""
    x,y,z=p.T; n1=noise(x,y,z,1.6,133); n2=noise(x,y,z*.4,13,134); c=np.array([176,136,96])*(.46+.42*n1)[:,None]; k=n2>.60+.13*(z>33); c[k]=np.array([92,56,38])*(.5+.5*n1[k])[:,None]; k=n2<.30-.10*(z>33); c[k]=np.array([196,176,146])*(.5+.42*n1[k])[:,None]
    ch=np.abs(y-9*np.sin(x*.085+.6)-1)-1.15; m=np.min([ch+99*((x<-27)|(x>21))]+[np.maximum(np.abs(x-a)-2.6,np.abs(y-b_)-2.2) for a,b_ in ((23,8),(27,2),(21,1),(27,10))]+[np.abs(np.hypot(x-15,y-13)-3.)-.8],0); k=(m<0)&(z>30); c[k]=np.array([24,20,18]); t=np.hypot(x+9,(y+11)*1.2)<6.5+3*n1; k=t&(z>30); c[k]*=.42; e=np.clip(1-z/16,0,1)*.45; return c*(1-e[:,None])+np.array([100,80,62])*.6*e[:,None],.03
LIEUX['peau']=(peau,{0:BOIS,1:PEAU,2:ACIER},150,110,75,70,(260,560))
def emiette(rgb,on):
    """La terre remuee le long des cotes. Les deux talus avaient des bords coupes net, comme des tapis (Fabien : « le sable sur les bords est etrange ») : dense au milieu, elle se defait en mottes, puis en grains, dans la couleur du sol."""
    R=np.random.default_rng(12); H,W=on.shape; m=np.zeros_like(on); 
    for y,x in zip(*np.where(on)): m[y,x]=True
    for _ in range(2): m=m&np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1)      # le lisere noir s'en va
    d=np.zeros((H,W)); k=m.copy(); i=0
    while k.any() and i<40: d[k]+=1; k=k&np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1); i+=1
    f=np.clip(d/15,0,1)
    def doux(z):   # un bruit lisse, de la taille demandee
        g=R.random((H//z+3,W//z+3)); yy,xx=np.mgrid[0:H,0:W]/z; j,l=yy.astype(int),xx.astype(int); u,v=yy-j,xx-l; return (g[j,l]*(1-v)+g[j,l+1]*v)*(1-u)+(g[j+1,l]*(1-v)+g[j+1,l+1]*v)*u
    n=.5*doux(17)+.3*doux(6)+.2*R.random((H,W)); garde=m&(f*1.15>n)
    lum=.80+.22*doux(4)+.16*(R.random((H,W))-.5); c=np.array([126,100,82])[None,None]*lum[...,None]; c=c*.55+np.where(m[...,None],rgb,c)*.45*.93
    o=np.zeros_like(garde); 
    ys,xs=np.where(m&(d<9)); q=R.choice(len(ys),420,replace=False)
    for y,x in zip(ys[q],xs[q]):   # des mottes : claires en haut a gauche, sombres dessous
        x+=int(R.integers(-12,13)); y+=int(R.integers(-8,9)); a_,b_=R.uniform(1.,3.4),R.uniform(.8,2.2); s=R.uniform(.8,1.12)
        for j in range(-3,5):
            for i in range(-4,5):
                if not(0<=y+j<H and 0<=x+i<W): continue
                r=(i/a_)**2+(j/b_)**2
                if r<=1: o[y+j,x+i]=True; c[y+j,x+i]=np.array([134,106,86])*s*(1.10-.20*(i/a_+j/b_)+.08*(R.random()-.5))
                elif ((i-1)/a_)**2+((j-1)/b_)**2<=1 and not o[y+j,x+i]: o[y+j,x+i]=True; c[y+j,x+i]=np.array([74,58,48])
    return c,garde|o
def faire(a):
    name,pal,out=a; from PIL import Image; import time; t0=time.time(); f0,m,W,H,ax,ay,depth=LIEUX[name]; e=ECH.get(name,1.); W,H,ax,ay=(int(round(v*e)) for v in (W,H,ax,ay)); depth=tuple(v*e for v in depth); f=lambda p:[(k,d*e) for k,d in f0(p/e)]; m={k:((lambda p,n,b,F=F:F(p/e,n,b)) if F is SUIE else F) for k,F in m.items()}
    rgb,on,ax,ay=render(f,m,W,H,ax,ay,seed=3,n=FIN,dust=.10,bump=.14,shadow=0 if name in ('source','gue','pont','os_loin','os_pres','os_fosse') else 420*e,amb=.30,depth=depth)
    if name=='gue':        # le sol de la carte reste ce qu'il est : on ne garde que le lit et le pont
        right,far,up,look=axes(); gx,gy=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); G=gx.ravel()[:,None]*right-(gy.ravel()/np.sin(EL))[:,None]*far; x,y,_=G.T; m_=26*np.sin(y*.011+.6); L=118+16*noise(x*0,y,x*0,60,11)+9*noise(x,y,x*0,7,17); lit_=(np.abs(x-m_)<L).reshape(H,W); pont=((np.abs(y+20)<78)&(np.abs(x)<275)).reshape(H,W); d=np.abs(rgb-np.array([140,118,96])*.62).sum(-1)
        on&=lit_|(pont&(np.minimum(rgb[...,0]-rgb[...,1],99)>34))|(pont&(rgb.max(-1)-rgb.min(-1)<26))
    if name=='os_fosse': rgb,on=emiette(rgb,on)
    px=quant(rgb,on,pal); im=np.dstack([pal[px],np.where(px>0,255,0)]).astype(np.uint8); Image.fromarray(im,'RGBA').save(os.path.join(out,name+'.png')); open(os.path.join(out,name+'.txt'),'w').write('%d %d'%(ax,ay)); return name,round(time.time()-t0)
if __name__=='__main__':
    from multiprocessing import Pool
    pal=palette(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True); names=sys.argv[3:] or list(LIEUX)
    with Pool(min(9,len(names))) as q:
        for r in q.imap_unordered(faire,[(n,pal,out) for n in names]): print(*r,flush=True)
