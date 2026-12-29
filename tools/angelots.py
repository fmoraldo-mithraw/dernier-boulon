#!/usr/bin/env python3
"""Les decors de la quete du Docteur (scenario/LE-DOCTEUR.md), en volume (tools/volume.py) : les statues qui avancent quand on ne les regarde pas, dans deux poses et six directions ; la balancoire ; l'arret de bus ; et la cabine qui s'efface.
  python3 tools/angelots.py color.pal [apercu.png] [nom...]  -> art/depot/ange1 et ange2 (six directions), balance, arret, cabine1 a cabine4"""
import sys,os,struct
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,noise,frm,cone,egg,melt,quant,ROOT
from veilleur import box,tube,ring,wire
from volume import render,write,sheet,ink,lit,RUST
def dress(z): return 7.6-.062*z+2.2*np.exp(-z/7.)          # la robe, plus large en bas
def ange(p,pose,a):
    """Tournee de a : elle regarde vers -y quand a = 0."""
    s,c=np.sin(a),np.cos(a); q=np.stack([p[:,0]*c+p[:,1]*s,-p[:,0]*s+p[:,1]*c,p[:,2]],1); x,y,z=q.T; th=np.arctan2(y,x); f=-1.
    sock=np.minimum(box(q,(0,0,2.4),(10.5,10.5,2.4),.5),box(q,(0,0,6.),(8.6,8.6,1.4),.4)); zz=z-7
    fold=.55*np.sin(th*11+.05*zz)*np.clip(1-zz/44,0,1); r=np.hypot(x,y*1.12); robe=np.maximum(np.maximum(r-dress(zz)-fold,-zz),zz-36)*.72; chest=egg(q,(0,-.3,47),(6.2,4.3,9.5)); waist=egg(q,(0,0,40),(4.7,3.8,7)); body=melt(melt(robe,waist,3.),chest,3.)
    neck=cone(q,(0,0,54),(0,-.6,59),2.1,1.9); lean=-1.6 if pose==0 else -2.4; head=egg(q,(0,lean,64),(4.1,4.7,5.4)); hair=np.minimum(egg(q,(0,lean+1.5,65.4),(4.9,4.8,5.2)),egg(q,(0,lean+5.2,64),(2.4,2.2,2.4))); face=np.minimum(melt(neck,head,1.),hair)
    arms=[]
    for g in (-1,1):
        sh=(g*6.0,0,52.5)
        if pose==0: el=(g*7.6,-6.2,51.5); ha=(g*2.1,lean-4.6,63.6)
        else: el=(g*9.5,-7.5,53.5); ha=(g*5.4,-15.5,60.5)
        arms+= [cone(q,sh,el,2.2,1.8),cone(q,el,ha,1.8,1.2)]
        if pose==0: arms.append(egg(q,(g*1.9,lean-4.8,65),(1.9,1.0,3.0)))
        else: arms+=[cone(q,ha,(ha[0]+g*d,ha[1]-3.6,ha[2]+u),.75,.35) for d,u in ((-1.6,1.6),(-.3,2.4),(1.1,1.8),(1.9,.2))]
    arm=np.min(arms,0)
    # les ailes : trois rangs de plumes, repliees dans le dos
    wing=[]
    for g in (-1,1):
        for n in range(8):
            t=n/7.; top=np.array([g*(3.+4.5*t),4.6+1.2*t,60-3*t]); bot=np.array([g*(5.5+7.5*t),7.5+2.6*t,(17+10*t+9*t*t) if pose==0 else (22+16*t+12*t*t)])
            if pose==1: top=top+np.array([g*4*t,0,5*t]); bot=bot+np.array([g*8*t,1,6*t])
            wing.append(cone(q,top,bot,2.1-.4*t,.8))
        wing.append(cone(q,(g*2.5,4,58),(g*(8.5 if pose==0 else 13),6,64 if pose==0 else 70),2.4,2.0))
    wings=np.min(wing,0); return [(0,sock),(1,np.minimum(body,arm)),(2,face),(3,wings)]
def pierre(p,g,b,base=(142,140,132)):
    c=np.array(base,float)*(.62+.34*b.n2+.16*b.n1)[:,None]; k=b.run>.60; c[k]*=.66; k=(b.n2*.55+b.n1*.45>.60); c[k]=np.array([96,104,82])*(.6+.6*b.n3[k])[:,None]; k=b.n3>.74; c[k]*=.72; low=np.clip(1-p[:,2]/16,0,1)*.45; c=c*(1-low[:,None])+np.array([70,64,48])*low[:,None]; return c,.04
def visage(pose,a):
    def f(p,g,b):
        c,s_=pierre(p,g,b,(156,153,144)); s,k=np.sin(a),np.cos(a); x=p[:,0]*k+p[:,1]*s; y=-p[:,0]*s+p[:,1]*k; z=p[:,2]; lean=-1.6 if pose==0 else -2.4
        if pose==1:
            e=(np.hypot(np.abs(x)-1.7,(z-65.0)*1.3)<1.05)&(y<lean-2.4); m=(np.hypot(x*.9,(z-60.9)*.95)<1.55)&(y<lean-2.2); c[e|m]=np.array([24,22,20]); t=m&(np.abs(z-61.9)<.45)&(np.abs((x*1.6)%1-.5)<.3); c[t]=np.array([176,172,158])
        return c,s_
    return f
def six(name,pose,pal):
    """Un dessin de decor a six directions : le jeu prend celle ou l'objet est tourne."""
    made=[]; W,H=78,118; body=b''; off=[]; sx=[]
    for r in range(6):
        # direction r du jeu : 0 en haut a droite, 1 a droite, 2 en bas a droite, 3 en bas a gauche, 4 a gauche, 5 en haut a gauche ; ici -y va en haut a gauche
        a=-np.radians(60*(r-5)); R=render(lambda p,a=a: ange(p,pose,a),{0:pierre,1:pierre,2:visage(pose,a),3:lambda p,g,b: pierre(p,g,b,(150,148,140))},W,H,39,98,seed=31+pose,n=3,bump=.26,dust=.35,shadow=30)
        rgb,on,fx,fy=R; px=quant(rgb,on,pal); ys,xs=np.where(px>0); y0,y1=ys.min(),ys.max()+1; half=max(fx-xs.min(),xs.max()+1-fx); px=px[y0:y1,fx-half:fx+half]; dy=y1-fy-1; off.append(len(body)); body+=struct.pack('>HHIhh',px.shape[1],px.shape[0],px.size,0,dy)+px.astype(np.uint8).tobytes(); made.append(px)
    open(os.path.join(ROOT,'art/depot',name+'.frm'),'wb').write(struct.pack('>IHHH',4,10,0,1)+bytes(24)+struct.pack('>6I',*off)+struct.pack('>I',len(body))+body); print(name,[m.shape[::-1] for m in made]); return made
def balance(p):
    """Une balancoire : deux A de tube, une poutre, un siege qui pend, l'autre ne tient plus que d'un cote."""
    x,y,z=p.T; o=[]; T=[]
    for s in (-1,1): T+=[cone(p,(s*44,-15,0),(s*41,0,64),1.5,1.5),cone(p,(s*44,15,0),(s*41,0,64),1.5,1.5),cone(p,(s*43.2,-8.8,26),(s*43.2,8.8,26),1.1,1.1)]
    T.append(cone(p,(-43,0,64),(43,.5,63.2),1.9,1.9)); o.append((0,np.min(T,0))); C=[]
    for c0,tilt in ((-20,0),(18,1)):
        for s in (-1,1):
            top=np.array([c0+s*7.,0,62.]); bot=np.array([c0+s*6.8,3.,19.]) if not tilt else (np.array([c0+s*7.,-1.,20.]) if s<0 else np.array([c0+4.,2.,3.]))
            if tilt and s>0: top=np.array([c0+7.,0,62.]); C.append(cone(p,top,top+np.array([.6,.5,-17]),.42,.42)); continue
            t=np.clip(((p-top)@(bot-top))/((bot-top)@(bot-top)),0,1); link=.24*np.sin(t*np.linalg.norm(bot-top)*2.4); C.append(np.linalg.norm(p-top-t[:,None]*(bot-top),axis=1)-.44-link)
    o.append((1,np.min(C,0))); o.append((2,box(p,(-20,3.,18.6),(8.2,3.4,.8),.3))); a=.95; q=p-np.array([19.,.4,11.5]); q=np.stack([q[:,0]*np.cos(a)-q[:,2]*np.sin(a),q[:,1],q[:,0]*np.sin(a)+q[:,2]*np.cos(a)],1); o.append((2,box(q,(0,0,0),(8.2,3.4,.8),.3)))
    o.append((3,np.min([egg(p,(s*44,t*15,.3),(3.6,3.,1.5)) for s in (-1,1) for t in (-1,1)],0))); return o
def tubes(p,g,b): c=np.array([118,58,48])*(.6+.6*b.n1)[:,None]; k=(b.n2*.55+b.n1*.45>.46); c[k]=RUST*(.6+.8*b.n3[k])[:,None]; k=b.n1>.66; c[k]=np.array([128,124,116])*(.6+.4*b.n3[k])[:,None]; return c,.35
def chaine(p,g,b): return RUST*(.8+.7*b.n3)[:,None],.3
def siege(p,g,b): c=np.array([66,58,50])*(.55+.8*noise(p[:,0]*.3,p[:,1]*2.4,p[:,2]*0,1.,5))[:,None]; return c,.1
def beton(p,g,b): return np.array([124,118,106])*(.55+.6*b.n1)[:,None],.05
BUS=ink(['BUS'],60); LINE=ink(['5 MIN.'],40)
def arret(p):
    """Un arret de bus au milieu de rien : un poteau, un panneau troue, un banc, un toit de tole sur deux pieds."""
    x,y,z=p.T; o=[]; o.append((0,np.min([cone(p,(-30,-10,0),(-30,-10,66),1.5,1.4),cone(p,(30,-10,0),(30.5,-10,62),1.5,1.4),cone(p,(-30,-10,60),(-29,12,63),1.1,1.),cone(p,(30,-10,58),(30,12,61),1.1,1.)],0)))
    zz=z-65-.06*y+1.2*np.exp(-((x-18)/7)**2-((y-8)/6)**2)*2.2+.7*np.sin(x*1.15); o.append((1,np.maximum(np.maximum(np.abs(x+.5)-37-.8*np.sin(y*.8),np.abs(y-1)-15),np.abs(zz)-.45)*.6))
    o.append((2,np.min([box(p,(0,-2.4,20.),(25,1.9,.9),.3),box(p,(0,1.9,20.2),(25,1.7,.9),.3),box(p,(-3,-8.4,31),(22,.9,2.6),.3)],0))); o.append((3,np.min([box(p,(s*19,-2,9.6),(1.5,5.,9.6),.4) for s in (-1,1)]+[cone(p,(s*19,-6.5,17),(s*19,-8.2,34),1.1,1.) for s in (-1,1)],0)))
    o.append((0,cone(p,(47,8,0),(46,8.6,74),1.2,1.1))); d=np.maximum(np.hypot(x-46,(z-70)*1.)-9.5,np.abs(y-10.4)-.5); d=np.maximum(d,1.5-np.hypot(x-50,z-74.5)); d=np.maximum(d,1.1-np.hypot(x-42.6,z-65)); o.append((4,d*.8)); o.append((5,box(p,(46,10.4,54),(8.2,.5,3.8),.3))); return o
def tole(p,g,b): c=np.array([132,122,108])*(.55+.55*b.n1)[:,None]; k=(b.n2*.6+b.run*.4>.47); c[k]=RUST*(.55+.8*b.n3[k])[:,None]; return c,.3
def bois(p,g,b): return np.array([120,96,66])*(.45+.85*noise(p[:,0]*.16,p[:,1]*2.6,p[:,2]*2.6,1.,5))[:,None],.05
def rond(p,g,b):
    x,y,z=p.T; c=np.array([44,86,142])*(.7+.45*b.n2)[:,None]; r=np.hypot(x-46,z-70); k=(r>7.7)&(r<8.7); c[k]=np.array([206,200,182]); t=lit(BUS,(x-46+6.6)/13.2,(74.6-z)/9.2); c=c*(1-t[:,None])+np.array([214,208,190])*t[:,None]; k=(b.n1*.5+b.n2*.5>.60); c[k]=RUST*(.6+.8*b.n3[k])[:,None]; return c,.35
def plaque(p,g,b): x,y,z=p.T; c=np.array([196,188,164])*(.65+.4*b.n2)[:,None]; t=lit(LINE,(x-46+7.2)/14.4,(57-z)/6.); c=c*(1-t[:,None]*.85)+np.array([40,38,34])*t[:,None]*.85; k=b.n1>.68; c[k]=RUST*(.7+.6*b.n3[k])[:,None]; return c,.15
def fondu(pal):
    """La cabine qui s'en va : la meme, de plus en plus trouee, et de plus en plus claire avant de disparaitre."""
    d=open(os.path.join(ROOT,'art/depot/cabine.frm'),'rb').read(); w,h=struct.unpack('>HH',d[62:66]); a=np.frombuffer(d[74:74+w*h],np.uint8).reshape(h,w); P=np.asarray(pal,float); y,x=np.mgrid[0:h,0:w]
    bay=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[y%4,x%4]; made=[]
    for n,(keep,light) in enumerate(((12,.10),(8,.22),(5,.34),(2,.46)),1):
        on=(a>0)&(bay<keep); rgb=P[a]*(1-light)+np.array([150,176,196])*light; o=quant(rgb,on,pal); o[~on]=0; e=bytearray(d); e[74:74+w*h]=o.astype(np.uint8).tobytes(); open(os.path.join(ROOT,'art/depot','cabine%d.frm'%n),'wb').write(bytes(e)); made.append(o)
    print('cabine qui s\'efface : 4'); return made
def antenne(p):
    """Le mat de la station meteo : un treillis qui penche, trois haubans, une girouette, un anemometre qui a perdu une coupelle, une parabole."""
    x,y,z=p.T; o=[]; T=[]; c=[(5*np.cos(a),5*np.sin(a)) for a in (.5,2.6,4.7)]; L=lambda k,h: (c[k][0]*(1-h/150)+h*.045,c[k][1]*(1-h/150),h)
    for k in range(3): T.append(cone(p,L(k,0),L(k,104),1.0,.8))
    for h in range(0,104,13):
        for k in range(3): T.append(cone(p,L(k,h),L((k+1)%3,h+13),.55,.5))
    T+=[cone(p,(4.6,0,103),(5.2,0,122),.9,.6),cone(p,(-4,0,112),(14,0,113),.55,.5)]; o.append((0,np.min(T,0)))
    o.append((1,np.min([cone(p,(4,0,92),(q[0],q[1],0),.30,.30) for q in ((-34,18,0),(38,14,0),(6,-40,0))],0))); o.append((3,np.min([box(p,(q[0],q[1],.8),(3,3,1.6),.4) for q in ((-34,18),(38,14),(6,-40))]+[box(p,(0,0,1.),(8,8,1.2),.4)],0)))
    cups=[egg(p,(5.2+7*np.cos(a),7*np.sin(a),121),(1.9,1.9,1.9)) for a in (.4,2.5)]+[cone(p,(5.2,0,121),(5.2+7*np.cos(a),7*np.sin(a),121),.4,.4) for a in (.4,2.5,4.6)]; o.append((1,np.min(cups,0)))
    f=np.maximum(np.abs(y-.2*x)-.35,np.maximum(np.abs(z-113)-(x-9)*.42,x-15)); o.append((1,np.maximum(f,8-x)*.7)); q=p-np.array([8.5,7.,70.]); n=np.array([.45,.80,.40]); d=q@n; r=np.linalg.norm(q-d[:,None]*n,axis=1); o.append((2,np.maximum(np.abs(d-.045*r*r+2.)-.45,r-10.5)*.6)); o.append((0,cone(p,(3.5,1,68),(8.5,7,70),.9,.7))); return o
# ---- la derniere de sa serie : une poivriere de bronze, des bossages, un oeil au bout d'une tige, et quatre chaines
def autel(p,cle=True):
    """L'autel des Colonnes : deux marches, un bloc aux angles arrondis, une table de pierre ebrechee, et la cle posee dessus."""
    x,y,z=p.T; ebr=np.linalg.norm(p-np.array([-21,12,27]),axis=1)-6.2; ebr2=np.linalg.norm(p-np.array([23,-13,28]),axis=1)-4.4; ebr3=np.linalg.norm(p-np.array([25,17,5]),axis=1)-6
    o=[(0,np.maximum(box(p,(0,0,2),(27,17,2.4),.7),-ebr3)),(0,box(p,(0,0,6),(22,13,2.2),.6))]
    corps=np.maximum(box(p,(0,0,15),(15.5,8.6,8),1.),-(np.maximum(np.abs(np.abs(x)-0)-10.5,np.maximum(np.abs(z-15)-4.6,8.0-np.abs(y)))*.9)); o.append((0,corps))
    for a in (-1,1):
        for b in (-1,1): o.append((0,cone(p,(a*15.5,b*8.6,7),(a*15.5,b*8.6,24),2.5,2.1)))
    table=np.maximum(np.maximum(box(p,(0,0,26.4),(22,12.6,2.2),.7),-ebr),-ebr2); table=np.maximum(table,-(np.maximum(np.abs(np.hypot(x*.62,y)-7.4)-.5,28.0-z)*.8)); o.append((0,table))
    if cle:
        K=np.array([1.,1.5,29.6]); u=np.array([.86,.5,0]); w=np.array([-.5,.86,0]); q=p-K; s,t_,h=q@u,q@w,q[:,2]
        o.append((1,np.min([np.maximum(np.abs(np.hypot(s+5.6,t_)-2.7)-.95,np.abs(h)-.75),np.maximum(np.maximum(np.abs(s-1.8)-5.2,np.abs(t_)-.75),np.abs(h)-.75),np.maximum(np.maximum(np.abs(s-6.0)-.7,np.abs(t_-1.7)-1.6),np.abs(h)-.75),np.maximum(np.maximum(np.abs(s-3.4)-.7,np.abs(t_-1.4)-1.3),np.abs(h)-.75)],0)*.8))
    return o
def grain(p,g,b): c,s_=pierre(p,g,b,(150,140,122)); k=(b.big*.6+b.n1*.4<.40); c[k]=c[k]*.55+np.array([84,88,62])*.35; return c,s_
def laiton_(p,g,b): return np.array([224,184,86])*(.75+.4*b.n3)[:,None],1.
def machine(p,a,mort=False):
    s,c=np.sin(a),np.cos(a); q=np.stack([p[:,0]*c+p[:,1]*s,-p[:,0]*s+p[:,1]*c,p[:,2]],1); x,y,z=q.T; o=[]
    # la jupe : douze pans qui s'evasent vers le bas, avancee devant (-y)
    th=np.arctan2(y+1.5,x); k=np.pi/6; f=(th+k/2)%k-k/2; r=np.hypot(x,y+1.5)*np.cos(f); R=13.2-.135*(z-4)+1.8*np.exp(-((th+np.pi/2)/.55)**2); skirt=np.maximum(np.maximum(r-R,4-z),z-36)*.8; base=np.maximum(np.maximum(r-16.2-1.2*np.exp(-((th+np.pi/2)/.6)**2),-z),z-4.4)*.8
    o.append((0,skirt)); o.append((1,base)); B=[]
    for n in range(12):
        t0=n*k
        for row in range(4):
            zz=10.5+row*6.9; rr=13.2-.135*(zz-4)+(1.8 if n==9 else .7 if n in(8,10) else 0)
            if (n,row) in ((8,3),(10,1),(3,2)): continue      # il en manque
            B.append(egg(q,(rr*np.cos(t0),rr*np.sin(t0)-1.5,zz),(2.5,2.5,2.5)))
    o.append((2,np.min(B,0)))
    r1=np.hypot(x,y); o.append((1,np.min([tube(q,(0,0,37),2,10.4,1.2,.4),tube(q,(0,0,44.5),2,10.1,1.1,.4)],0))); body=np.maximum(np.maximum(r1-9.6,36-z),z-52); slats=np.maximum(np.maximum(np.maximum(np.abs(((th*9/np.pi)%1)-.5)*3.2-.95,r1-10.7),38-z),z-51); o.append((0,np.minimum(body,slats*.8)))
    # le cou : trois anneaux et un grillage ; le dome
    dz=-2.2 if mort else 0; tilt=.16 if mort else .03; w=q-np.array([0,0,52.]); w=np.stack([w[:,0],w[:,1]*np.cos(tilt)+w[:,2]*np.sin(tilt),-w[:,1]*np.sin(tilt)+w[:,2]*np.cos(tilt)-dz],1); o.append((3,np.maximum(np.hypot(w[:,0],w[:,1])-6.6,np.abs(w[:,2]-4)-5)*.9)); o.append((1,np.min([tube(w,(0,0,h),2,rr,.55,.25) for h,rr in ((1.2,9.2),(4.4,8.8),(7.6,8.4))],0)))
    dome=np.maximum(egg(w,(0,0,9.6),(8.6,8.6,8.8)),9.4-w[:,2]); o.append((0,dome)); o.append((4,np.min([tube(w,(g*5.6,1.5,17.6),2,1.25,1.9,.4) for g in (-1,1)],0)))
    e0=np.array([0,-5.,14.]); e1=np.array([0,-19.,15. if not mort else 8.]); o.append((1,cone(w,e0,e1,.75,.7))); d=(e1-e0)/np.linalg.norm(e1-e0); o.append((3,np.min([np.maximum(np.linalg.norm(np.cross(w-e0,d),axis=1)-2.6,np.abs((w-e0)@d-m)-.3) for m in (5.5,7.3,9.1)],0))); o.append((1,egg(w,e1,(2.5,2.9,2.5)))); eye=np.maximum(np.linalg.norm(np.cross(w-e1,d),axis=1)-1.9,np.abs((w-e1)@d-2.6)-.5); o.append((5,eye))
    # les deux bras, dans leurs boites : l'un finit en ventouse, l'autre ne finit plus
    for g,L in ((-1,17.),(1,9.)):
        o.append((1,box(q,(g*4.6,-9.6,41),(3.,2.,2.8),.4))); o.append((3,egg(q,(g*4.6,-11.4,41),(2.1,2.1,2.1)))); en=np.array([g*5.4,-11.4-L,40-(3 if mort else 0)]); o.append((1,cone(q,(g*4.6,-11.4,41),en,.8,.7)))
        if g<0: o.append((3,np.maximum(np.abs(np.linalg.norm(q-en-np.array([0,2.2,0]),axis=1)-3.6)-.45,q[:,1]-en[1]-.6)*.8))
        else: o.append((6,np.min([cone(q,en,en+np.array([dx,-2.4,dzz]),.3,.12) for dx,dzz in ((-.8,.7),(.7,.9),(.2,-1.))],0)))
    # quatre chaines, du ventre a quatre pieux : elles ne tournent pas avec elle
    C=[]
    for X,Y in ((-46,-26),(44,-34),(-40,36),(46,30)):
        A=np.array([X*.2,Y*.2,40.]); Z=np.array([X,Y,7.]); v=Z-A; t=np.clip(((p-A)[:,:2]@v[:2])/(v[:2]@v[:2]),0,1); at=A+t[:,None]*v; at[:,2]-=9*np.sin(np.pi*t)*(1-.35*t); g=p-at; s_=t*np.linalg.norm(v)/3.6; big=np.abs(np.sin(np.pi*s_)); alt=np.floor(s_)%2; wide=np.where(alt>0,np.hypot(g[:,0]*.62,g[:,2]*1.5),np.hypot(g[:,0]*1.5,g[:,2]*.62)); C.append((np.hypot(wide,g[:,1]*.8)-.75-.80*big)*.50)      # les maillons, un a plat, un debout
        C.append(cone(p,(X,Y,0),(X*1.03,Y*1.03,13),1.5,1.3)); C.append(ring(p,(X,Y,8),2,2.0,.5) if False else egg(p,(X,Y,8),(2.1,2.1,1.1)))
    C.append(np.maximum(np.abs(np.hypot(p[:,0],p[:,1])-11.4)-.8,np.abs(p[:,2]-41-.8*np.sin(np.arctan2(p[:,1],p[:,0])*16))-.7)); o.append((6,np.min(C,0)*.75)); return o
def bronze(p,g,b): c=np.array([146,104,58])*(.50+.62*b.n1)[:,None]; k=(b.n2*.55+b.n1*.45>.47); c[k]=RUST*(.55+.85*b.n3[k])[:,None]; k=b.run>.60; c[k]*=.55; k=(b.n2*.5+b.n3*.5>.66); c[k]=np.array([78,96,82])*(.6+.5*b.n3[k])[:,None]; return c,.55
def fer(p,g,b): c=np.array([92,86,78])*(.5+.6*b.n1)[:,None]; k=b.n2*.5+b.n1*.5>.48; c[k]=RUST*(.5+.8*b.n3[k])[:,None]; return c,.4
def bosse(p,g,b): c=np.array([176,134,72])*(.55+.55*b.n1)[:,None]; k=(b.n2*.6+b.n3*.4>.56); c[k]=RUST*(.6+.8*b.n3[k])[:,None]; return c,.9
def noir_(p,g,b): return np.array([40,38,36])*(.6+.7*b.n1)[:,None],.3
def lampe(mort): return lambda p,g,b: (np.array([70,60,52] if mort else [236,196,120])*(.8+.3*b.n3)[:,None],.8)
def oeil(ouvert): return lambda p,g,b: ((np.array([110,170,214]) if ouvert else np.array([84,60,46]))*(.8+.3*b.n3)[:,None],.9)
def dalek(pal,parts=None):
    """Le personnage : debout (six directions, trois images ou la tete cherche), et eteinte, la tige baissee."""
    out=os.path.join(ROOT,'art/critters'); os.makedirs(out,exist_ok=True); made=[]
    def bande(name,frames,mort,ouvert=False):
        body=b''; off=[]
        for r in range(6):
            off.append(len(body))
            for w in frames:
                a=-np.radians(60*(r-5))+w; rgb,on,fx,fy=render(lambda p,a=a: machine(p,a,mort),{0:bronze,1:fer,2:bosse,3:noir_,4:lampe(mort),5:oeil(ouvert),6:chaine},170,130,85,104,seed=41,n=2,bump=.2,dust=.45,shadow=46); px=quant(rgb,on,pal); ys,xs=np.where(px>0); y0,y1=ys.min(),ys.max()+1; h=max(fx-xs.min(),xs.max()+1-fx); px=px[y0:y1,fx-h:fx+h]; body+=struct.pack('>HHIhh',px.shape[1],px.shape[0],px.size,0,y1-fy-1)+px.astype(np.uint8).tobytes()
                if r==3: made.append(px)
        open(out+'/machine_'+name+'.frm','wb').write(struct.pack('>IHHH',4,2,0,len(frames))+bytes(24)+struct.pack('>6I',*off)+struct.pack('>I',len(body))+body); print('dalekk'+name)
    if not parts or 'aa' in parts: bande('aa',(0,.14,0,-.16),False)
    if not parts or 'ra' in parts: bande('ra',(0,),True)
    return made
if __name__=='__main__':
    pal=palette(sys.argv[1]); only=sys.argv[3:]; made=[]; want=lambda n: not only or n in only
    if want('ange1'): made+=six('ange1',0,pal)
    if want('ange2'): made+=six('ange2',1,pal)
    if want('balance'): made.append(write('balance',render(balance,{0:tubes,1:chaine,2:siege,3:beton},150,110,75,84,seed=5,n=3,shadow=70),pal))
    if want('arret'): made.append(write('arret',render(arret,{0:tubes,1:tole,2:bois,3:beton,4:rond,5:plaque},150,130,70,100,seed=9,n=3,shadow=70),pal))
    if want('antenne'): made.append(write('antenne',render(antenne,{0:tubes,1:lambda p,g,b:(np.array([120,116,108])*(.5+.6*b.n1)[:,None],.4),2:tole,3:beton},130,170,60,146,seed=15,n=3,shadow=60),pal))
    if want('autel'): made+=[write('autel'+str(i+1),render(lambda p,c=c: autel(p,c),{0:grain,1:laiton_},100,90,50,60,seed=23,n=3,shadow=60),pal) for i,c in enumerate((True,False))]
    if 'dalek' in only: made+=dalek(pal,only[1:])
    if want('cabine'): made+=fondu(pal)
    if len(sys.argv)>2: sheet(made,pal,sys.argv[2],z=4)
