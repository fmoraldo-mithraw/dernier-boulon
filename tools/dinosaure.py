#!/usr/bin/env python3
"""Le motel des derniers Khans (La Soif, fin de partie) : le dinosaure géant, la piscine vide et l'enseigne, dessinés par nous.
Le dinosaure est un volume (des formes simples, fondues les unes dans les autres) photographié sous l'angle du jeu, en béton peint qui s'écaille.
  python3 tools/dinosaure.py color.pal            -> art/depot/dinosaure.frm, piscine.frm, enseigne.frm, etendard.frm
"""
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def palette(p):
    d=open(p,'rb').read()[:768]; return np.array([min(255,v*4) for v in d],float).reshape(256,3)
def noise(x,y,z,s,seed=0):
    """Bruit continu dans l'espace, sans table : des hachages de cases, interpoles."""
    p=np.stack([x/s,y/s,z/s])+100; i=np.floor(p).astype(np.int64); f=p-i; f=f*f*(3-2*f); r=0
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):
                h=((i[0]+a)*73856093)^((i[1]+b)*19349663)^((i[2]+c)*83492791)^(seed*2654435); h=(h*1103515245+12345)&0x7fffffff; h=(h>>7)%1000/999.
                r=r+h*(f[0] if a else 1-f[0])*(f[1] if b else 1-f[1])*(f[2] if c else 1-f[2])
    return r
def quant(rgb,on,pal):
    use=np.array([i for i in range(1,229) if pal[i].sum()>0]); P=pal[use]; w=np.array([3.,5.,2.]); h,wd,_=rgb.shape; out=np.zeros((h,wd),np.uint8); q=(np.clip(rgb,0,255)//4).astype(int); key=q[...,0]*4096+q[...,1]*64+q[...,2]
    u,inv=np.unique(key[on],return_inverse=True); c=np.stack([u//4096,(u//64)%64,u%64],1)*4+2.; best=np.array([use[(((P-k)**2)*w).sum(1).argmin()] for k in c],np.uint8); out[on]=best[inv]; return out
def frm(path,px,footx,footy):
    """Une image, la meme dans les six directions ; le pied est au point (footx, footy)."""
    h,w=px.shape; b=lambda v,n: int(v).to_bytes(n,'big',signed=True); ox=w//2-footx; oy=h-1-footy
    head=b(4,4)+b(10,2)+b(0,2)+b(1,2)+b(ox,2)*6+b(oy,2)*6+b(0,4)*6+b(12+w*h,4)
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'wb').write(head+b(w,2)+b(h,2)+b(w*h,4)+b(0,2)*2+px.tobytes())

# ---- le dinosaure. x devant, y a sa gauche, z en haut ; dix unites de haut.
def cone(p,a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float); d=b-a; t=np.clip(((p-a)@d)/(d@d),0,1); return np.linalg.norm(p-a-t[:,None]*d,axis=1)-(ra+(rb-ra)*t)
def egg(p,c,r):
    r=np.array(r,float); q=(p-np.array(c,float)); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/r/r,axis=1)+1e-9; return k0*(k0-1)/k1
def melt(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def skin(p):
    d=cone(p,(-.35,0,3.1),(.55,0,5.9),1.75,1.22); d=melt(d,cone(p,(.55,0,6.0),(.85,0,7.9),1.05,.78),.6)
    for a,b,ra,rb in (((-.9,0,2.9),(-2.9,0,1.35),1.35,.85),((-2.9,0,1.35),(-4.6,.5,.55),.85,.45),((-4.6,.5,.55),(-6.1,1.3,.38),.45,.10)): d=melt(d,cone(p,a,b,ra,rb),.4)
    for s in (1,-1):
        d=melt(d,egg(p,(-.05,s*1.35,2.65),(1.35,.85,1.75)),.35); d=melt(d,cone(p,(.15,s*1.5,1.5),(-.25,s*1.5,.55),.62,.46),.3); d=melt(d,egg(p,(.65,s*1.5,.32),(1.15,.62,.40)),.25)
        for k in (-1,0,1): d=melt(d,egg(p,(1.72+(k==0)*.16,s*1.5+k*.40,.24),(.36,.22,.24)),.10)
        d=melt(d,cone(p,(1.15,s*1.05,5.75),(1.75,s*1.45,4.95),.36,.28),.2); d=melt(d,cone(p,(1.75,s*1.45,4.95),(2.45,s*.95,5.15),.28,.24),.12)
    d=melt(d,egg(p,(1.25,0,8.75),(1.15,.88,.82)),.4); d=melt(d,egg(p,(2.55,0,8.78),(1.35,.70,.50)),.35)      # crane, museau
    q=p-np.array([1.0,0,8.1]); a=.30; q=np.stack([q[:,0]*np.cos(a)-q[:,2]*np.sin(a),q[:,1],q[:,0]*np.sin(a)+q[:,2]*np.cos(a)],1); d=melt(d,egg(q,(1.35,0,-.12),(1.40,.60,.26)),.16)   # machoire
    for s in (1,-1): d=melt(d,egg(p,(1.75,s*.55,9.28),(.42,.26,.20)),.12); d=melt(d,egg(p,(3.55,s*.28,9.12),(.18,.14,.12)),.10)
    return d
teeth=[(2.05+.30*k,s*(.60-.02*k**1.6),8.36,.13) for k in range(5) for s in (1,-1)]+[(3.72,.24,8.42,.12),(3.72,-.24,8.42,.12),(3.80,0,8.42,.12)]
def parts(p):
    """0 peau, 1 gueule, 2 dents et griffes, 3 blanc de l'oeil, 4 pupille, 5 thermometre, 6 son rouge."""
    out=[skin(p),egg(p,(1.95,0,8.22),(1.15,.50,.36))]
    t=np.min([cone(p,(x,y,z+.06),(x+.02,y,z-.20),r,.02) for x,y,z,r in teeth],0)
    for s in (1,-1):
        for k in (-1,0,1): t=np.minimum(t,cone(p,(1.98+(k==0)*.16,s*1.5+k*.42,.20),(2.24+(k==0)*.16,s*1.5+k*.44,.05),.13,.02)); t=np.minimum(t,cone(p,(2.55,s*.92+k*.10,5.12),(2.78,s*.88+k*.12,4.95),.08,.02))
    out.append(t); out.append(np.minimum(egg(p,(1.98,.62,9.12),(.30,.20,.27)),egg(p,(1.98,-.62,9.12),(.30,.20,.27)))); out.append(np.minimum(egg(p,(2.17,.72,9.10),(.14,.13,.16)),egg(p,(2.17,-.72,9.10),(.14,.13,.16))))
    out.append(cone(p,(2.75,.92,3.7),(2.75,.92,7.1),.33,.33)); out.append(egg(p,(2.78,.92,3.66),(.46,.46,.46))); return np.stack(out)
def dinosaur(pal,scale=35.,yaw=-38.,sup=2):
    """Camera du jeu : on regarde de trente degres au-dessus. La lumiere vient d'en haut a gauche."""
    el=np.radians(30); ya=np.radians(yaw); W,H=470,440; ax,ay=225,388; n=sup; X,Y=np.meshgrid((np.arange(W*n)+.5)/n-ax,(np.arange(H*n)+.5)/n-ay)
    right=np.array([1,0,0.]); up=np.array([0,np.sin(el),np.cos(el)]); look=np.array([0,np.cos(el),-np.sin(el)])       # x droite, y au loin, z haut
    c,s=np.cos(ya),np.sin(ya); R=np.array([[c,-s,0],[s,c,0],[0,0,1]])                                                    # du dinosaure vers la scene : x devant -> droite et vers nous
    F=np.array([[1,0,0],[0,1,0],[0,0,1.]]); M=(R@F).T
    o=(X.ravel()[:,None]*right-Y.ravel()[:,None]*up)/scale-look*14; o=o@M.T; d=look@M.T; light=np.array([-.55,-.45,.75]); light=light/np.linalg.norm(light)@M.T
    # seulement les rayons qui passent pres
    t=np.zeros(len(o)); live=np.arange(len(o)); hit=np.zeros(len(o),bool)
    for k in range(70):
        p=o[live]+t[live,None]*d; v=parts(p).min(0); t[live]+=v*.92; done=v<.012; hit[live[done]]=True; live=live[~done&(t[live]<30)]
        if len(live)==0: break
    h=np.where(hit)[0]; p=o[h]+t[h,None]*d; every=parts(p); kind=every.argmin(0); e=.03; g=np.stack([parts(p+np.eye(3)[i]*e).min(0)-parts(p-np.eye(3)[i]*e).min(0) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9
    # ombre portee et creux
    sh=np.ones(len(h)); q=.12*np.ones(len(h))
    for k in range(16): v=parts(p+g*.05+q[:,None]*light).min(0); sh=np.minimum(sh,np.clip(9*v/q,0,1)); q+=np.clip(v,.08,.7)
    ao=np.clip(parts(p+g*.45).min(0)/.45,0,1)*.5+np.clip(parts(p+g*.16).min(0)/.16,0,1)*.5
    x,y,z=p.T; body=np.array([[92,128,62],[92,26,24],[222,212,176],[228,222,200],[20,18,16],[214,206,182],[188,44,34]],float)[kind]; sk=kind==0
    belly=sk&(((x-(z-3)*.28>.62)&(np.abs(y)<.98+.1*np.sin(z*3))&(z>1.9)&(z<8.1))|((z<8.12)&(x>1.5)&(z>7.3)&(np.abs(y)<.6))); body[belly]=[196,176,96]; line=belly&(np.sin(z*9.5)>.86); body[line]*=.80
    stripe=sk&~belly&(np.sin(x*2.1+z*1.25+noise(x,y,z,1.4)*1.6)>.70)&((x<.9)|(z>8.9)); body[stripe]=[62,92,46]
    # le thermometre se lit de face, d'ou qu'on regarde (Fabien : « c'est quoi le truc blanc que tient le dino ? ») : la colonne rouge, jusqu'a un ete tres chaud, et des graduations, dont quelques-unes sont parties
    th=kind==5; u=((p-np.array([2.75,.92,0]))@(right@M.T))/.33; col_=th&(np.abs(u+.22)<.24)&(z<6.05); fond=th&(np.abs(u+.22)<.36)&~col_; body[fond]=[150,144,126]; body[col_]=[204,34,26]
    g5=(z-3.9)/.215; n5=np.round(g5); trait=th&(np.abs(g5-n5)<.17)&(n5>=1)&(n5<=14)&(u>np.where(n5%5==0,.18,.42))&(u<.92)&(((n5*37)%11)!=4); body[trait]=[34,28,24]
    n1=noise(x,y,z,.55,1); n2=noise(x,y,z,.16,2); n3=noise(x,y,z,1.6,3); chip=sk&(n1*.62+n2*.38>.655)&(n3>.34); edge=sk&~chip&(n1*.62+n2*.38>.625)&(n3>.34); body[chip]=[148,142,130]; body[edge]*=.66
    run=sk&(noise(x,y,z*.12,.17,5)>.80)&(z<8.4); body[run]=body[run]*.66+np.array([74,48,28])*.34; grime=np.clip(1-(z/2.6),0,1)*.5*n3; body=body*(1-grime[:,None])+np.array([112,88,60])*grime[:,None]
    dif=np.clip(g@light,0,1)*sh; sky=.5+.5*g[:,2]; l=(.24+.17*sky)*(.42+.58*ao)+.72*dif; col=body*l[:,None]*.96+(n2[:,None]-.5)*16
    big=np.zeros((H*n*W*n,3)); al=np.zeros(H*n*W*n); big[h]=col; al[h]=1; big=big.reshape(H,n,W,n,3).sum((1,3)); al=al.reshape(H,n,W,n).sum((1,3)); on=al>=n*n/2; rgb=big/np.maximum(al,1)[...,None]
    # au sol, seulement ce qu'il touche et ce qu'il couvre, sans direction (Fabien : « l'ombre du dino n'est pas terrible ») : l'ombre portee est celle de l'eclairage HD-2D, qui la tourne selon l'heure (Statue, dans HD2DLight.inl)
    gx,gy=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); s0=gx/scale; s1=-gy/scale/np.sin(el); f=np.stack([s0.ravel(),s1.ravel(),np.zeros(W*H)],1)@M.T
    near_=(parts(f).min(0)<.13).reshape(H,W); over=np.full(W*H,9.)
    for z in np.arange(.15,2.6,.15): over=np.minimum(over,parts(f+np.array([0,0,z])).min(0)+z*.10)
    checker=(np.add.outer(np.arange(H),np.arange(W))%2==0); shade=~on&(near_|((over<.18).reshape(H,W)&checker)); rgb[shade]=[17,14,12]; on|=shade
    return quant(rgb,on,pal),ax,ay

# ---- la piscine : dix-huit cases sur dix. Une case selon x va de 24 a droite et 6 en haut, une case selon y de 16 a droite et 12 en bas.
def pool(pal):
    W,H=640,300; X,Y=np.meshgrid(np.arange(W)+.5-W/2,np.arange(H)+.5-H/2); Z0=X*0; A,B,D=9.,5.,34.
    def ab(x,y): return (12*x-16*y)/384,(6*x+24*y)/384
    a,b=ab(X,Y); rgb=np.zeros((H,W,3)); on=np.zeros((H,W),bool); n1=noise(X,Y*2,Z0,3.); n2=noise(X,Y*2,Z0,11.,4); n3=noise(X,Y*2,Z0,34.,6)
    out=(np.abs(a)<A+.75)&(np.abs(b)<B+.75); hole=(np.abs(a)<A)&(np.abs(b)<B); rim=out&~hole
    c=150+(n1-.5)*26+(n2-.5)*30; joint=((np.abs(((a+20)%1.5)-.75)>.71)&(np.abs(b)>=B))|((np.abs(((b+20)%1.5)-.75)>.69)&(np.abs(a)>=A)); rgb[rim]=np.stack([c,c*.98,c*.90],-1)[rim]; rgb[rim&joint]*=.62; rgb[rim&(n2>.72)]*=.72
    # le fond est plus bas a droite (le grand bain) : on cherche ou le rayon le touche
    deep=lambda q: 10+D*np.clip((q+2)/7,0,1); u=np.zeros_like(X)
    da,db=a.copy(),b.copy()
    for k in range(6): da,db=ab(X,Y-deep(da))
    floor=hole&(np.abs(da)<A)&(np.abs(db)<B)
    tile=lambda p,q: (np.abs(((p*3+90)%1)-.5)>.44)|(np.abs(((q*3+90)%1)-.5)>.42)
    base=np.stack([118+(n1-.5)*20,150+(n1-.5)*20,146+(n1-.5)*20],-1)*(1-.30*np.clip((da+2)/7,0,1))[...,None]; base[tile(da,db)]*=.80; dirt=np.clip((n3*.7+n2*.5-.52)*3.4,0,1)[...,None]; base=base*(1-dirt*.72)+np.array([104,84,56.])*dirt*.72; crack=(np.abs(da*.9+np.sin(db*1.7)*.5+(n2-.5)*1.2+1.5)<.035)|(np.abs(db*.8-da*.35+(n2-.5)*1.4-1.)<.03); base[crack]*=.45
    slime=(da>3.2+(n3-.5)*3.5)&(np.abs(db)<4.4+(n2-.5)*2); g=np.stack([52+(n1-.5)*12,66+(n1-.5)*14,34+0*n1],-1); base[slime]=g[slime]; base[slime&(n2>.70)&(n1>.45)]+=16; base[slime&(noise(X*.5,Y*3,Z0,5.,8)>.80)]+=26
    rgb[floor]=base[floor]
    # les murs qu'on voit : celui du fond (b=-B) et celui de gauche (a=-A)
    back=hole&~floor; wx=(X+16*B)/24; wz=-(Y+12*B-0)-6*wx; wz=(Y+12*B)+6*wx; isback=back&(np.abs(wx)<=A)&(wz>=0)&(wz<=deep(wx)+1.5); lb=(X+24*A)/16; lz=(Y-6*A)-12*lb; isleft=back&~isback
    w=np.stack([96+(n1-.5)*18,132+(n1-.5)*18,132+(n1-.5)*18],-1); w[(np.abs(((wx*3+90)%1)-.5)>.44)|((wz.astype(int)%7)==0)]*=.78; w[wz<5]=w[wz<5]*.6+np.array([60,86,120.])*.5; w[(noise(X,Y*.2,Z0,4.,9)>.72)]*=.70; rgb[isback]=w[isback]
    v=np.stack([72+(n1-.5)*16,100+(n1-.5)*16,102+(n1-.5)*16],-1); v[(np.abs(((lb*3+90)%1)-.5)>.42)]*=.78; rgb[isleft]=v[isleft]
    on=out&~(rim&(n2>.93)); return quant(rgb,on,pal),W//2,H//2

# ---- l'enseigne : un poteau, un panneau du temps des neons, et ce que les Khans ont ecrit dessus. Le panneau suit l'axe x du jeu (il monte d'un pixel sur quatre).
def sign(pal):
    def font(s):
        for f in ('C:/Windows/Fonts/impact.ttf','/mnt/c/Windows/Fonts/impact.ttf','C:/Windows/Fonts/ariblk.ttf'):
            if os.path.exists(f): return ImageFont.truetype(f,s)
        raise SystemExit('police introuvable')
    k=4; w,h=132,88; im=Image.new('RGB',(w*k,h*k),(40,96,96)); d=ImageDraw.Draw(im); d.rectangle((0,0,w*k-1,h*k-1),outline=(196,176,120),width=3*k); d.rectangle((5*k,5*k,(w-5)*k,(h-26)*k),outline=(28,66,68),width=k)
    for s,f,y,c in (('DINO',46,2,(232,206,120)),('MOTEL',20,45,(226,104,70))): F=font(f*k); q=d.textbbox((0,0),s,font=F); d.text(((w*k-q[2]-q[0])/2+k,y*k+k),s,font=F,fill=(20,44,46)); d.text(((w*k-q[2]-q[0])/2,y*k),s,font=F,fill=c)
    d.rectangle((8*k,(h-20)*k,(w-8)*k,(h-6)*k),fill=(222,212,184)); F=font(11*k); d.text((14*k,(h-20)*k),'VACANCY',font=F,fill=(42,38,34)); d.line((10*k,(h-9)*k,(w-54)*k,(h-18)*k),fill=(150,28,22),width=3*k); d.text(((w-50)*k,(h-20)*k),'KHANS',font=F,fill=(150,28,22))
    a=np.array(im.resize((w,h),Image.LANCZOS),float); y,x=np.mgrid[:h,:w]; z=x*0; n1=noise(x,y,z,2.2,1); n2=noise(x,y,z,9.,2); n3=noise(x*3,y*.25,z,5.,3); a+=((n1-.5)*26)[...,None]; chip=(n1*.5+n2*.5)>.66; a[chip]=np.array([112,82,58])+((n1-.5)*50)[chip][:,None]; a[n3>.74]=a[n3>.74]*.72+np.array([70,40,22])*.28
    W,H=176,232; out=np.zeros((H,W,3)); on=np.zeros((H,W),bool); X0=24; top=46
    def post(cx,y0,y1,r):
        for yy in range(y0,y1):
            for xx in range(cx-r,cx+r+1): l=.55+.55*(1-abs(xx-cx+r*.4)/(r+1)); m=noise(np.array([xx*1.]),np.array([yy*.4]),np.array([0.]),3.)[0]; out[yy,xx]=np.array([120,104,86] if m<.6 else [118,70,42])*l; on[yy,xx]=True
    post(X0+30,60,H-12,4); post(X0+102,42,H-30,4)
    for xx in range(w):
        lift=xx//4
        for yy in range(h): out[top+yy-lift+33-20,X0+xx]=a[yy,xx]; on[top+yy-lift+33-20,X0+xx]=True
        for t in range(1,5): out[top-lift+13-t,X0+min(w-1,xx)+t//2]=[176-t*8,160-t*8,120-t*6]; on[top-lift+13-t,X0+min(w-1,xx)+t//2]=True
    # la fleche et ses ampoules
    return quant(out,on,pal),X0+66,H-22

# ---- l'etendard des Khans : une perche, un vrai crane de brahmine (celui des squelettes du jeu : front large, long museau, orbites creuses, naseaux ouverts), et des crins noirs qui pendent
def bone(p):
    """x vers nous, y de cote, z en haut ; le crane pend, le museau vers le bas."""
    q=p*np.array([1,1,1.]); d=egg(q,(-.05,0,.62),(.50,.66,.52)); d=melt(d,cone(q*np.array([1.35,1,1]),(.10,0,.40),(.20,0,-1.05),.50,.27),.22); d=melt(d,egg(q,(.14,0,-1.28),(.24,.35,.26)),.14)
    for s in (1,-1): d=melt(d,egg(q,(.20,s*.50,.50),(.22,.26,.16)),.12); d=melt(d,egg(q,(.10,s*.47,-.04),(.24,.17,.30)),.12); d=melt(d,cone(q,(0,s*.50,.86),(0,s*.86,.96),.24,.19),.12)
    for s in (1,-1): d=np.maximum(d,-egg(q,(.44,s*.52,.22),(.34,.21,.22)))                 # orbites
    for s in (1,-1): d=np.maximum(d,-egg(q,(.44,s*.10,-.86),(.30,.085,.34)))               # naseaux
    d=np.maximum(d,-egg(q,(.42,0,-1.52),(.30,.055,.22))); return d                         # la fente entre les deux os du museau
def horns(p):
    d=np.full(len(p),9.)
    for s in (1,-1):
        c=[(0,s*.80,.95),(.02,s*1.30,1.00),(.06,s*1.74,1.26),(.12,s*1.98,1.72),(.16,s*2.02,2.16)]; r=[.185,.165,.13,.085,.02]
        for k in range(4): d=melt(d,cone(p,c[k],c[k+1],r[k],r[k+1]),.05)
    return d
def skull(scale,yaw=-24.,sup=6):
    """Le crane, vu comme le jeu voit le monde. Rend les couleurs, le masque et le point ou il est accroche."""
    el=np.radians(24); ya=np.radians(yaw); W,H=74,64; ax,ay=37,34; n=sup; X,Y=np.meshgrid((np.arange(W*n)+.5)/n-ax,(np.arange(H*n)+.5)/n-ay); c,s=np.cos(ya),np.sin(ya)
    right=np.array([-s,c,0.]); look=-np.array([c*np.cos(el),s*np.cos(el),np.sin(el)]); up=np.cross(right,look); up*=np.sign(up[2]); light=np.array([.45*c+.55*s,.45*s-.55*c,.80]); light/=np.linalg.norm(light)
    o=(X.ravel()[:,None]*right-Y.ravel()[:,None]*up)/scale-look*8; t=np.zeros(len(o)); live=np.arange(len(o)); hit=np.zeros(len(o),bool); all_=lambda p: np.minimum(bone(p),horns(p))
    for k in range(70):
        v=all_(o[live]+t[live,None]*look); t[live]+=v*.8; done=v<.006; hit[live[done]]=True; live=live[~done&(t[live]<14)]
        if len(live)==0: break
    h=np.where(hit)[0]; p=o[h]+t[h,None]*look; e=.012; g=np.stack([all_(p+np.eye(3)[i]*e)-all_(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9; horn=horns(p)<bone(p)
    ao=np.clip(all_(p+g*.20)/.20,0,1)*.6+np.clip(all_(p+g*.07)/.07,0,1)*.4; sh=np.ones(len(h)); q=np.full(len(h),.05)
    for k in range(12): v=all_(p+g*.02+q[:,None]*light); sh=np.minimum(sh,np.clip(7*v/q,0,1)); q+=np.clip(v,.04,.3)
    x,y,z=p.T; col=np.where(horn[:,None],np.array([104,80,54.]),np.array([206,186,140.])); tip=np.clip((np.abs(y)-1.2)/.9,0,1)[:,None]; col=np.where(horn[:,None],col*(1-tip*.62),col); n1=noise(x,y,z,.11,3); n2=noise(x,y,z,.34,4)
    stain=np.clip((n2-.48)*3,0,1)[:,None]*(~horn)[:,None]; col=col*(1-stain*.34)+np.array([112,78,44.])*stain*.34; deep=((np.abs(np.abs(y)-.52)<.24)&(np.abs(z-.22)<.25)&(ao<.72))|((np.abs(y)<.20)&(np.abs(z+.86)<.38)&(ao<.62)); crack=(~horn)&(np.abs(y+.05*np.sin(z*14)+(n1-.5)*.05)<.022)&(z>.15)&(z<1.0); col[crack]*=.45
    lum=(.20+.16*(.5+.5*g[:,2]))*(.25+.75*ao)+.86*np.clip(g@light,0,1)*sh; orb=np.minimum(egg(p,(.36,.50,.22),(.30,.19,.20)),egg(p,(.36,-.50,.22),(.30,.19,.20)))<.035; lum=np.where(orb&~horn,lum*.13,np.where(deep,lum*.16,lum)); c3=col*lum[:,None]*1.12+(n1[:,None]-.5)*18
    big=np.zeros((H*n*W*n,3)); al=np.zeros(H*n*W*n); big[h]=c3; al[h]=1; big=big.reshape(H,n,W,n,3).sum((1,3)); al=al.reshape(H,n,W,n).sum((1,3)); return big/np.maximum(al,1)[...,None],al>=n*n*.42,ax,ay
def tug(pal):
    W,H=84,164; cx,foot=42,156; y,x=np.mgrid[:H,:W].astype(float)+.5; z=x*0; out=np.zeros((H,W,3)); on=np.zeros((H,W),bool); n1=noise(x,y,z,1.6,1); n2=noise(x,y*.25,z,1.3,2)
    pole=(np.abs(x-cx)<1.7)&(y>30)&(y<foot); out[pole]=(np.array([112,84,54])*(.62+.55*np.clip((cx+1.2-x)/3+.5,0,1)[...,None]))[pole]; on|=pole
    hair=(np.abs(x-cx)<7.6+1.9*np.sin(y*.21)-np.clip((y-88)/8,0,7.5))&(y>56)&(y<102+7*np.sin(x*1.9)); l=16+34*n2+18*np.clip((cx-x)/9,0,1); out[hair]=np.stack([l*1.05,l*.90,l*.78],-1)[hair]; on|=hair
    band=(np.abs(x-cx)<5.2)&(y>54)&(y<59); out[band]=np.stack([140+n1*34,34+n1*20,26+n1*14],-1)[band]; on|=band
    rgb,m,ax,ay=skull(12.5); oy,ox=33-ay,cx-ax
    for j in range(rgb.shape[0]):
        for i in range(rgb.shape[1]):
            if m[j,i] and 0<=j+oy<H and 0<=i+ox<W: out[j+oy,i+ox]=rgb[j,i]; on[j+oy,i+ox]=True
    sh=(np.abs((x-cx)*.45+(y-foot)*1.)<2.2)&(x>cx)&(x<cx+22)&((x.astype(int)+y.astype(int))%2==0)&~on; out[sh]=[16,13,11]; on|=sh
    return quant(out,on,pal),cx,foot-1

# ---- un fil tendu entre deux piquets, a ras du sol : on ne le voit que si on le cherche
def wire(pal):
    W,H=84,40; y,x=np.mgrid[:H,:W].astype(float)+.5; z=x*0; out=np.zeros((H,W,3)); on=np.zeros((H,W),bool); n1=noise(x,y,z,1.5,1)
    for a,b in ((12,31),(72,16)): m=(np.abs(x-a)<1.6)&(y>b-9)&(y<b+1); out[m]=np.stack([92+n1*30,68+n1*22,44+n1*14],-1)[m]; on|=m
    ly=26-(x-12)*.25+1.2*np.sin((x-12)/60*np.pi); m=(np.abs(y-ly)<.55)&(x>12)&(x<72)&((x.astype(int)%7)!=3); out[m]=np.where((x[m].astype(int)%19<4)[:,None],[196,190,170],[104,98,86]); on|=m
    return quant(out,on,pal),42,24

# ---- le meme, en boules, pour son ombre en HD-2D : x a droite, y vers le bas de l'ecran, z en haut, rayon ; en pixels du sol, depuis le pied
def balls(scale=35.,yaw=-38.):
    c,s=np.cos(np.radians(yaw)),np.sin(np.radians(yaw)); B=[]
    def bar(a,b,ra,rb):
        a,b=np.array(a,float),np.array(b,float); n=max(1,int(np.ceil(np.linalg.norm(b-a)/(.55*(ra+rb)/2))))
        for i in range(n+1): B.append((*(a+(b-a)*i/n),ra+(rb-ra)*i/n))
    bar((-.35,0,3.1),(.55,0,5.9),1.75,1.22); bar((.55,0,6.),(.85,0,7.9),1.05,.78); bar((-.9,0,2.9),(-2.9,0,1.35),1.35,.85); bar((-2.9,0,1.35),(-4.6,.5,.55),.85,.45); bar((-4.6,.5,.55),(-6.1,1.3,.38),.45,.12)
    for k in (1,-1): bar((-.5,k*1.35,3.1),(.35,k*1.35,2.3),.95,.9); bar((.15,k*1.5,1.5),(-.25,k*1.5,.55),.62,.46); bar((-.1,k*1.5,.4),(1.95,k*1.5,.3),.5,.38); bar((1.15,k*1.05,5.75),(1.75,k*1.45,4.95),.36,.28); bar((1.75,k*1.45,4.95),(2.45,k*.95,5.15),.28,.24)
    bar((.75,0,8.75),(1.6,0,8.75),.82,.8); bar((1.9,0,8.78),(3.4,0,8.78),.56,.5); bar((1.3,0,8.),(3.3,0,7.75),.45,.3); bar((2.75,.92,3.66),(2.75,.92,7.1),.36,.33)
    return [(round((c*x-s*y)*scale),round(-(s*x+c*y)*scale*.5/.4330127),round(z*scale*.8660254/.9013878),max(3,round(r*scale))) for x,y,z,r in B]

if __name__=='__main__':
    if sys.argv[1:]==['boules']: q=balls(); print(len(q),'{ '+', '.join('{ %d, %d, %d, %d }'%v for v in q)+' }'); sys.exit()
    pal=palette(sys.argv[1]); only=sys.argv[2:]
    for name,make in (('dinosaure',dinosaur),('piscine',pool),('enseigne',sign),('etendard',tug),('fil',wire)):
        if only and name not in only: continue
        px,fx,fy=make(pal); ys,xs=np.where(px>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; px=px[y0:y1,x0:x1]; frm(os.path.join(ROOT,'art/depot',name+'.frm'),px,fx-x0,fy-y0); print(name,px.shape[::-1],'pied',fx-x0,fy-y0)
