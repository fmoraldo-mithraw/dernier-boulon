#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blandine court les bras leves, meme en armure (Fabien : les vrais dessins des armures, pas une couleur sur sa robe).
Pour chacune des sept armures du jeu, toutes ses animations hors combat, sauf la course, montee comme un pantin : les jambes viennent de la course de l'armure, le buste d'une image bien degagee,
les deux bras d'une image ou ils se voient en entier, et ce sont les gestes de sa course en robe (epaule, coude, main, inclinaison du buste, image par image) qui les placent. Les releves sont dans tools/squelettes.json.
Fabrique a partir des fichiers du joueur a chaque ./build.sh, jamais dans git.
python3 tools/bras_leves.py <dossier de sortie>          les sept armures
python3 tools/bras_leves.py --grille hfcmbt ae image.png  toutes les images d'une animation, agrandies, avec leurs coordonnees : pour relever un nouveau mouvement"""
import struct,subprocess,os,sys,string,shutil,json
from collections import deque
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); D=os.environ.get('BRAS',R+'/work/bras')
# armure du jeu, place libre de critters.lst (131 a 135, 138, 151 : voir CLAUDE.md et src/Wear.cs), hauteur de la taille et largeur du corps
ARMURES=(('hfcmbt','nablue',.40,.24),('hfmaxx','blvaul',.40,.24),('hflthr','blleat',.40,.24),('hfmetl','blmeta',.40,.24),('hapowr','blpowr',.42,.36),('hanpwr','bladvp',.42,.38),('harobe','blrobe',.40,.30))   # places : 26, et 200 a 205 (Slots dans src/Depths.cs)
FINS=['frm']+['fr%d'%i for i in range(6)]
def extraire():
    os.makedirs(D,exist_ok=True); l=['art/critters/%s%s%s.%s'%(a,x,y,e) for a in [z[0] for z in ARMURES]+['mamtnt','nfbrlp'] for x in 'abcdefghijklmr' for y in string.ascii_lowercase for e in FINS]+['color.pal']
    for i in range(0,len(l),900): subprocess.run([T,'cat',D]+l[i:i+900],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if not os.path.exists(D+'/harobeaa.frm'): extraire()
PAL=np.minimum(np.frombuffer(open(D+'/color.pal','rb').read()[:768],np.uint8).reshape(256,3).astype(int)*4,255)
def lire(nom):
    b=open(D+'/'+nom+'.frm','rb').read(); n=struct.unpack('>H',b[8:10])[0]; off=struct.unpack('>6I',b[34:58]); R=[]
    for s in range(6):
        o=off[s]+62; r=[]
        for _ in range(n):
            w,h,z,dx,dy=struct.unpack('>HHIhh',b[o:o+12]); r.append(np.frombuffer(b[o+12:o+12+w*h],np.uint8).reshape(h,w).copy()); o+=12+z
        R.append(r)
    return R
SQ=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/squelettes.json',encoding='utf-8'))
def marge(a,m=40): b=np.zeros((a.shape[0]+2*m,a.shape[1]+2*m),a.dtype); b[m:-m,m:-m]=a; return b
def pieces(m):
    """les morceaux d'un seul tenant, du plus gros au plus petit"""
    H,W=m.shape; vu=np.zeros_like(m); r=[]
    for y,x in zip(*np.nonzero(m)):
        if vu[y,x]: continue
        q=deque([(y,x)]); vu[y,x]=1; c=[]
        while q:
            a,b=q.popleft(); c.append((a,b))
            for u in (a-1,a,a+1):
                for v in (b-1,b,b+1):
                    if 0<=u<H and 0<=v<W and m[u,v] and not vu[u,v]: vu[u,v]=1; q.append((u,v))
        r.append(c)
    return sorted(r,key=len,reverse=True)
def sommet(a): ys=np.nonzero((a>0).any(1))[0]; y=ys[0]; return y,np.nonzero(a[y:y+3])[1].mean()
def double(a):
    """agrandit par deux sans inventer de couleur (scale2x) : une rotation y perd beaucoup moins de detail"""
    p=np.pad(a,1); B,D,E,F,H=p[:-2,1:-1],p[1:-1,:-2],a,p[1:-1,2:],p[2:,1:-1]; k=(B!=H)&(D!=F); o=np.zeros((a.shape[0]*2,a.shape[1]*2),a.dtype)
    o[::2,::2]=np.where(k&(D==B),D,E); o[::2,1::2]=np.where(k&(B==F),F,E); o[1::2,::2]=np.where(k&(D==H),D,E); o[1::2,1::2]=np.where(k&(H==F),F,E); return o
def dedans(poly,h,w):
    """les pixels a l'interieur d'un contour, bord compris"""
    y,x=np.mgrid[0:h,0:w].astype(float); m=np.zeros((h,w),bool); n=len(poly)
    for k in range(n):
        (x1,y1),(x2,y2)=poly[k],poly[(k+1)%n]
        if y1!=y2: m^=((y1>y)!=(y2>y))&(x<(x2-x1)*(y-y1)/(y2-y1)+x1)
        L=max(1e-6,(x2-x1)**2+(y2-y1)**2); t=np.clip(((x-x1)*(x2-x1)+(y-y1)*(y2-y1))/L,0,1); m|=np.hypot(x-x1-t*(x2-x1),y-y1-t*(y2-y1))<.6
    return m
def vote(src,X,Y,garde):
    """pour chaque pixel d'arrivee, quatre lectures dans le dessin agrandi : la couleur la plus frequente, vide si la moitie est vide"""
    v=[]
    for dx,dy in ((-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)):
        x=np.floor((X(dx,dy)+.5)*4).astype(int); y=np.floor((Y(dx,dy)+.5)*4).astype(int); ok=(x>=0)&(y>=0)&(x<src.shape[1])&(y<src.shape[0]); r=np.zeros(x.shape,np.uint8); r[ok]=src[y[ok],x[ok]]; v.append(np.where(garde(dx,dy),r,0))
    v=np.stack(v); n=(v[:,None]==v[None]).sum(0)*(v>0); k=n.argmax(0); b=np.take_along_axis(v,k[None],0)[0]; return np.where((v>0).sum(0)>=2,b,0)
def pose(o,c): o[c>0]=c[c>0]
def segment(o,src,A,B,P,Q,large,avant,apres,miroir):
    """pose sur le segment P-Q du dessin o le membre qui va de A a B dans src (agrandi quatre fois) ; il depasse un peu aux deux bouts"""
    A,B,P,Q=(np.array(z,float) for z in (A,B,P,Q)); l=max(1.,np.hypot(*(B-A))); L=max(1.,np.hypot(*(Q-P))); u=(B-A)/l; v=np.array([-u[1],u[0]]); U=(Q-P)/L; V=np.array([-U[1],U[0]])*(-1 if miroir else 1); e=min(1.25,max(.8,L/l)); y,x=np.mgrid[0:o.shape[0],0:o.shape[1]].astype(float)
    def T(dx,dy):
        t=(x+dx-P[0])*U[0]+(y+dy-P[1])*U[1]; r=np.where(t<0,t,np.where(t>L,l+(t-L),t*l/L)); return r,(x+dx-P[0])*V[0]+(y+dy-P[1])*V[1]
    pose(o,vote(src,lambda a,b:A[0]+T(a,b)[0]*u[0]+T(a,b)[1]*v[0],lambda a,b:A[1]+T(a,b)[0]*u[1]+T(a,b)[1]*v[1],lambda a,b:(T(a,b)[0]>=-avant)&(T(a,b)[0]<=l+apres)&(np.abs(T(a,b)[1])<=large+.3)))
def sans_mains(l,y0,y1):
    """les mains de la vraie course trainent sur les hanches : la peau, sous la taille, prend la couleur du vetement voisin, ou disparait si elle depasse"""
    c=PAL[l]; peau=(l>0)&(c[...,0]>c[...,1]+28)&(c[...,1]>c[...,2]+8)&(c[...,0]>125)&(c[...,0]-c[...,2]>50); peau[:y0]=False; peau[y1:]=False
    for _ in range(12):
        if not peau.any(): return
        fait=[]
        for y,x in zip(*np.nonzero(peau)):
            v=l[y-2:y+3,x-2:x+3]; k=v[(v>0)&~peau[y-2:y+3,x-2:x+3]]; p=l[y-1:y+2,x-1:x+2]; m=p[(p>0)&~peau[y-1:y+2,x-1:x+2]]
            if len(m)>=2: fait.append((y,x,np.bincount(m).argmax() if len(k)>=8 else 0))
        if not fait: l[peau]=0; return
        for y,x,z in fait: l[y,x]=z; peau[y,x]=False
def lisse(z): z=np.array(z,float); return (np.roll(z,1,0)+2*z+np.roll(z,-1,0))/4   # la course est une boucle : la derniere image precede la premiere
GESTES={}
def geste(s):
    """les gestes de la course en robe, par rapport aux epaules, adoucis d'une image a l'autre ; l'inclinaison du buste"""
    if s not in GESTES:
        z=np.array(SQ['mouvements']['nfbrlp']['at']['sens'][s],float); c=lisse(z[:,0]-z[:,1]); GESTES[s]=(np.arctan2(c[:,0],-c[:,1]),[(lisse(z[:,3+3*k]-z[:,2+3*k]),lisse(z[:,4+3*k]-z[:,3+3*k])) for k in (0,1)])
    return GESTES[s]
def monter(base,LT=.40,lar=.24):
    f=next(z for z in SQ['silhouettes'].values() if base in z['armures']); an={k:lire(base+k) for k in ('aa','ae','at')}; robe=lire('nfbrlpaa')[0][0].shape[0]; out=[]; n=len(an['at'][0]); large4=lambda a:double(double(a))
    bras={k:(large4(an[b['anim']][b['sens']][b['image']]),b) for k,b in f['bras'].items()}
    for s in range(6):
        H=an['aa'][s][0].shape[0]; L=int(H*LT); w=H*lar; ech=H/robe; B=f['bustes'][s]; a=an[B['anim']][s][B['image']]; m=a*dedans(B['contour'],*a.shape); buste=large4(m); angle,gestes=geste(s); T=np.array(B['taille'],float); N=np.array(B['cou'],float)-T; propre=np.arctan2(N[0],-N[1]); row=[]
        dec=PHASE.get(s,0)
        for j,a in enumerate(an['at'][s]):
            a=marge(a); ty,tx=sommet(a); wy=ty+L; J=((j+dec)*10//n)%10
            def milieu(y,x):
                for k in (.8,.65,.6):   # la fenetre se recentre : la tete est en avant du bassin quand elle penche
                    q=np.nonzero(a[y:y+3])[1]; q=q[np.abs(q-x)<w*k]; x=(q.min()+q.max())/2 if len(q) else x
                return x
            # les jambes de l'armure, avec un peu de son ventre dessous : le buste se pose par-dessus, sans jour a la taille
            sous=int(H*.07); l=a.copy(); l[:wy-sous]=0; wx=milieu(wy+2,tx); Y,X=np.mgrid[0:l.shape[0],0:l.shape[1]]; sans_mains(l,wy-sous,wy+int(H*.2))
            t=(angle[J]-propre)*PENCHE.get(s,1.); co,si=np.cos(t),np.sin(t); C=np.array([wx,wy],float); tourne=lambda q:C+np.array([co*(q[0]-T[0])-si*(q[1]-T[1]),si*(q[0]-T[0])+co*(q[1]-T[1])])
            y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(float); b=vote(buste,lambda dx,dy:T[0]+co*(x+dx-C[0])+si*(y+dy-C[1]),lambda dx,dy:T[1]-si*(x+dx-C[0])+co*(y+dy-C[1]),lambda dx,dy:np.ones(x.shape,bool))
            # le haut du bassin s'arrondit vers la largeur du buste : pas de marche dans le dos
            q=np.nonzero(b[wy-1:wy+2])[1]; g0,d0=(q.min(),q.max()) if len(q) else (wx-w/2,wx+w/2); de=np.where(Y<wy,0,np.sqrt(np.maximum(0,Y-wy))*H*.032); l[(Y<wy+H*.13)&((X<g0-de)|(X>d0+de))]=0
            for c in pieces(l>0)[1:]:
                if np.mean([v for v,_ in c])<wy+H*.22:
                    for v,k in c: l[v,k]=0
            ordre=((1,'loin'),(0,'pres')); o=l
            for k,q in ordre:
                src,z=bras[q]; E,M=gestes[k]; p=tourne(B['epaule%d'%(k+1)]); e=p+E[J]*ech; h=e+M[J]*ech; sg=np.sign(np.cross(np.subtract(z['coude'],z['epaule']),np.subtract(z['main'],z['coude']))); mi=np.sign(np.cross(E[J],M[J]))*sg<0
                if s not in (1,4) or k==1: au=o
                else: pose(o,b); au=o   # de profil, le bras le plus pres passe devant le buste
                segment(au,src,z['epaule'],z['coude'],p,e,z['large'],1,1.5,mi); segment(au,src,z['coude'],z['main'],e,h,z['large'],1,6,mi)
            if s not in (1,4): pose(o,b)
            else:   # la tete passe devant le bras, comme ses cheveux
                tete=vote(large4(m*(np.arange(m.shape[0])[:,None]<B['cou'][1]-1)),lambda dx,dy:T[0]+co*(x+dx-C[0])+si*(y+dy-C[1]),lambda dx,dy:T[1]-si*(x+dx-C[0])+co*(y+dy-C[1]),lambda dx,dy:np.ones(x.shape,bool)); pose(o,tete)
            row.append(o)
        out.append(row)
    return out,an['at']
PHASE={}; PENCHE={1:.55,4:.7}   # de profil, le buste penche un peu moins qu'elle, sinon l'armure se plie en deux
def ecrire(base,out,cible):
    """meme fichier que la course du jeu, memes pas ; le cadre grandit autour du meme point du sol"""
    b=open(D+'/'+base+'at.frm','rb').read(); n=struct.unpack('>H',b[8:10])[0]; off=struct.unpack('>6I',b[34:58]); data=b''; offs=[]
    for s in range(6):
        o=off[s]+62; offs.append(len(data))
        for j in range(n):
            w,h,z,dx,dy=struct.unpack('>HHIhh',b[o:o+12]); o+=12+z; a=out[s][j]; ys,xs=np.nonzero(a); c=40+w//2; demi=max(c-xs.min(),xs.max()+1-c); y0=ys.min(); p=a[y0:40+h,c-demi:c+demi]; data+=struct.pack('>HHIhh',p.shape[1],p.shape[0],p.size,dx,dy)+p.astype(np.uint8).tobytes()
    open(cible,'wb').write(b[:34]+struct.pack('>6I',*offs)+struct.pack('>I',len(data))+data)
def grille(dessin,anim,sortie,z=6):
    from PIL import Image,ImageDraw
    if not os.path.exists('%s/%s%s.frm'%(D,dessin,anim)): subprocess.run([T,'cat',D,'art/critters/%s%s.frm'%(dessin,anim)],stdout=subprocess.DEVNULL)
    A=lire(dessin+anim); w=max(a.shape[1] for r in A for a in r)+2; h=max(a.shape[0] for r in A for a in r)+2; P=np.minimum(PAL*3//2+10,255).astype(np.uint8); P[0]=(70,64,52); W=Image.new('RGB',(len(A[0])*w*z,6*h*z)); d=ImageDraw.Draw(W)
    for s,r in enumerate(A):
        for k,a in enumerate(r):
            x,y=k*w*z,s*h*z; i=Image.fromarray(P[a]); W.paste(i.resize((i.width*z,i.height*z),0),(x,y))
            for v in range(0,w,10): d.line((x+v*z,y,x+v*z,y+h*z),fill=(120,120,160)); d.text((x+v*z+1,y),str(v),fill=(160,220,255))
            for v in range(10,h,10): d.line((x,y+v*z,x+w*z,y+v*z),fill=(120,120,160)); d.text((x+1,y+v*z),str(v),fill=(255,170,220))
            d.text((x+w*z-60,y+2),'s%d i%d'%(s,k),fill=(255,255,0))
    W.save(sortie); print(sortie,W.size)
def main():
    if sys.argv[1]=='--grille': return grille(*sys.argv[2:5])
    sortie=sys.argv[1]; os.makedirs(sortie,exist_ok=True); n=0
    for base,place,LT,lar in ARMURES:
        l=[f for f in os.listdir(D) if f.startswith(base)]
        if base in('hapowr','hanpwr'): eu={f[6:8] for f in l}; l+=[f for f in os.listdir(D) if f.startswith('mamtnt') and f[6:8] not in eu]   # ce que l'armure n'a pas, le jeu le prend a cette autre silhouette
        l=[f for f in l if f[6] in 'ac' or f[6:8] in ('ba','bb','ra','rb') or (f[6] in 'defghijklm' and f[7] in 'abcd')]   # hors du combat seulement : au combat elle reprend le dessin du jeu (src/Wear.cs)
        for f in l: shutil.copyfile(D+'/'+f,sortie+'/'+place+f[6:]); n+=1
        ecrire(base,monter(base,LT,lar)[0],sortie+'/'+place+'at.frm')
    print('bras leves : %d armures, %d fichiers'%(len(ARMURES),n))
    if n<60: sys.exit('bras leves : il manque des dessins')
if __name__=='__main__': main()
