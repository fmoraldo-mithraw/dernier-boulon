#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les combinaisons de l'Abri 47 : celles du 13 (hmjmps, hfjmps), toutes leurs animations, avec un 47 a la place du 13.
Fabrique a partir des fichiers du joueur a chaque ./build.sh, jamais dans git. python3 tools/combinaison.py <dossier de sortie>
Le 13 du jeu dit ou est le dos, a quelle taille et penche comment : sa tache donne la place et la largeur, la colonne (de la nuque a la ceinture) donne le sens ; on l'efface, et on dessine le 47 dans la meme deformation."""
import sys,os,struct,subprocess,string,hashlib
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); SRC=os.environ.get('COMBI',R+'/work/combinaison')
SUITS=(('hmjmps','nmjmpb'),('hfjmps','nmprmb'))   # places libres de critters.lst : 136 et 137 (voir notes/dessins.md)
FINS=['frm']+['fr%d'%i for i in range(6)]
def extraire():
    os.makedirs(SRC,exist_ok=True); l=['art/critters/%s%s%s.%s'%(a,x,y,e) for a,_ in SUITS for x in 'abcdefghijklmr' for y in string.ascii_lowercase for e in FINS]+['color.pal']
    for i in range(0,len(l),900): subprocess.run([T,'cat',SRC]+l[i:i+900],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def palette():
    p=np.frombuffer(open(SRC+'/color.pal','rb').read()[:768],np.uint8).reshape(256,3).astype(int)*4; return np.minimum(p,255)
NUM=os.environ.get('NUMERO','47'); TROUS=None; PAL=None; JAUNE=None; BLEU=None
def classes():
    global PAL,JAUNE,BLEU
    PAL=palette(); r,g,b=PAL.T; JAUNE=(r>b+24)&(g>b+20)&(abs(r-g)<52); JAUNE[0]=False; JAUNE[229:]=False; JAUNE[[89,90,91,74,72,75,79,73]]=True; BLEU=(b>r+8)&(b>=g); BLEU[0]=False; BLEU[229:]=False; lu=(PAL@np.array([3,5,2]))/10; CHEVEUX[:]=(lu>8)&(lu<74)&(r>=b)&(r<118)|((g>r)&(lu<26)&(lu>8)); CHEVEUX[0]=False; CHEVEUX[229:]=False
def voisins(m,n=1):
    for _ in range(n):
        q=np.pad(m,1); m=q[1:-1,1:-1]|q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:]|q[:-2,:-2]|q[2:,2:]|q[:-2,2:]|q[2:,:-2]
    return m
def ferme(m,n=2): return ~voisins(~np.pad(voisins(np.pad(m,n+1),n),1,constant_values=False),n)[n+2:-n-2,n+2:-n-2] if m.any() else m
FORT=np.zeros(256,bool); FORT[[58,59,60,62,63,64,65,66,67,80,81,82]]=True
CEINTURE=np.zeros(256,bool); CEINTURE[[57,120,143,144,145,157,158,159,160,161,162,163]]=True
def morceaux(m):
    """les taches d'un seul tenant (voisins par les coins aussi)"""
    reste=m.copy(); l=[]
    while reste.any():
        y,x=np.argwhere(reste)[0]; t=np.zeros_like(m); t[y,x]=True
        while True:
            n=voisins(t)&m
            if (n==t).all(): break
            t=n
        l.append(t); reste&=~t
    return l
OR=np.zeros(256,bool); OR[[57,58,59,60,61,62,63,64,65,66,67,71,80,81,120,143,144,145,157,158,159,160,161,162,163]]=True
def ceinture(p):
    """la vraie ceinture : une tache d'or ou les tons orange comptent pour un quart au moins (le numero, lui, est de jaune pur)"""
    c=np.zeros(p.shape,bool)
    for t in morceaux(OR[p]):
        n=t.sum(); o=(CEINTURE[p]&t).sum(); pur=(p[t]==58).sum()
        if n<5: continue
        if o>=n*.26 and pur<n*.3: c|=t
        elif pur>=8 and o>=4:   # elle touche le numero : on ne garde que ses tons orange, loin du jaune pur
            k=(p==58)&t; q=np.pad(k,1).astype(int); autour=sum(q[1+a:q.shape[0]-1+a,1+b:q.shape[1]-1+b] for a in (-1,0,1) for b in (-1,0,1)); z=CEINTURE[p]&t&(autour<3)
            for u in morceaux(voisins(z)&t&(autour<4)):
                yu,xu=np.nonzero(u); yk,xk=np.nonzero(k); loin=np.hypot(yu.mean()-yk.mean(),xu.mean()-xk.mean())
                if (u&z).sum()>=4 and loin>=5 and (yu.mean()>yk.mean()+3 or p.shape[1]>p.shape[0]*1.1): c|=u   # le col est au-dessus du numero, la ceinture en dessous
    return c
def numero(p):
    """les pixels du 13 : une tache de jaune plus large qu'une ceinture ou qu'une fermeture. Rend le masque, ou None."""
    ceint=ceinture(p); f=FORT[p]&~voisins(ceint); best=None
    for t in morceaux(f):
        y,x=np.nonzero(t); h,w=y.max()-y.min()+1,x.max()-x.min()+1; pur=(p[t]==58).sum(); n=t.sum()
        if pur>=5 and (w>=2 and h>=3) or n>=20 and min(h,w)>=6: best=t if best is None else best|t if pur>=5 else best
    if best is None: return None
    clair=(p!=0)&~BLEU[p]&~ceint&((PAL[p]@np.array([3,5,1]))/9>60)
    return best|(ferme(best)&(p!=0)&~BLEU[p]&~ceint)|(clair&voisins(best)&voisins(p==58))|(JAUNE[p]&voisins(best,2)&~ceint)
ENCRES=[58,59,60,62]   # du jaune pur au jaune a l'ombre
# ---- le 13 de reference et le 47, dans un carre de 1 sur 1
def grille(rows): return np.array([[c=='#' for c in r] for r in rows],float)
QUATRE_SEPT=grille(['##...##..#########.','##...##..##########','##...##.........###','##...##........###.','##...##.......###..','##...##.......###..','#########....###...','#########....###...','.....##.....###....','.....##.....###....','.....##.....###....','.....##.....###....'])
# le meme, au pixel pres : a cette taille, un dessin tourne et reduit ne se lit plus
PIXELS={'hmjmps':('#..#.####','#..#....#','#..#...#.','####...#.','...#..#..','...#..#..','...#..#..'),'hfjmps':('#.#.###','#.#...#','###..#.','..#..#.','..#.#..','..#.#..')}; NOM='hmjmps'
# L'Abri 48 : le meme 4, et un 8. Ses habitants gardent le dessin sans numero du jeu (nmvalt, nfvalt) ; seuls debout et la marche changent, ranges sous la pose de la mitrailleuse (l), que ces deux dessins n'ont pas :
# la place dans critters.lst est la leur, il n'en restait plus de libre (voir notes/dessins.md, npc_armor)
if os.environ.get('NUMERO')=='48':
    HUIT=['.########.','##########','##......##','##......##','##......##','.########.','.########.','##......##','##......##','##......##','##########','.########.']
    QUATRE_SEPT=grille([('##...##..' if k<6 else '#########' if k<8 else '.....##..')+HUIT[k] for k in range(12)]); SUITS=(('hmjmps','nmvalt'),('hfjmps','nfvalt'))
    # o : l'interieur des boucles du 8, ou le tissu reste sombre ; sans cela, le jaune y deteint et le chiffre se bouche (Fabien)
    PIXELS={'hmjmps':('#..#..##.','#..#.#oo#','#..#.#oo#','####..##.','...#.#oo#','...#.#oo#','...#..##.'),'hfjmps':('#.#.###','#.#.#o#','#.#.#o#','###.###','..#.#o#','..#.#o#','..#.###')}
def pixels(A,m,shape):
    """le 47 au pixel pres, decale le long du dos (lignes) et des epaules (colonnes). None quand le dos est trop couche ou trop de profil."""
    g,v=A[:,0],A[:,1]; e=v/np.linalg.norm(v); u=g/np.linalg.norm(g)
    if e[1]<.74 or u[0]<.6: return None
    global TROUS; TROUS=np.zeros(shape,bool); R=PIXELS[NOM]; H,W=len(R),len(R[0]); y,x=np.nonzero(m); large=x.max()-x.min()+1
    if large<W-1: return None
    dx=np.clip(e[0]/e[1],-.75,.75); dy=np.clip(u[1]/u[0],-.45,.45); c=A[:,2]+(g+v)/2; o=np.zeros(shape)
    for i in range(H):
        for j in range(W):
            if R[i][j] not in '#o': continue
            a=i-(H-1)/2; b=j-(W-1)/2; marche=0 if j<W/2 else round(W*.55*dy)   # un chiffre ne se casse pas : c'est le 7 entier qui monte ou descend
            X=int(np.floor(c[0]+b+round(a*dx))); Y=int(np.floor(c[1]+a+marche-round(W*.55*dy)/2))
            if 0<=X<shape[1] and 0<=Y<shape[0]:
                if R[i][j]=='#': o[Y,X]=1
                else: TROUS[Y,X]=True
    return o
def lire(g,u,v):
    h,w=g.shape; x=np.floor(u*w).astype(int); y=np.floor(v*h).astype(int); ok=(x>=0)&(y>=0)&(x<w)&(y<h); o=np.zeros(u.shape); o[ok]=g[y[ok],x[ok]]; return o
def points(shape,n=3):
    h,w=shape; a=(np.arange(w*n)+.5)/n; b=(np.arange(h*n)+.5)/n; return np.meshgrid(a,b)
def poser(g,A,shape,n=3):
    """couverture de chaque pixel par le dessin g, deforme par A (2x3 : du carre vers l'image)"""
    X,Y=points(shape,n); M=A[:,:2]; d=np.linalg.det(M)
    if abs(d)<1e-6: return np.zeros(shape)
    I=np.linalg.inv(M); x=X-A[0,2]; y=Y-A[1,2]; c=lire(g,I[0,0]*x+I[0,1]*y,I[1,0]*x+I[1,1]*y); return c.reshape(shape[0],n,shape[1],n).mean((1,3))
def moments(m):
    y,x=np.nonzero(m); x=x+.5; y=y+.5; c=np.array([x.mean(),y.mean()]); return c,np.cov(np.vstack([x,y]))+np.eye(2)*.08
def deforme(m,bas):
    """du carre vers le dos : les jambes des chiffres suivent la colonne (bas), leur largeur et leur pente viennent de la tache du 13"""
    c,C=moments(m); C=C+np.eye(2)*.02; e=bas/np.linalg.norm(bas); e=np.array([0,1.]) if e[1]>.978 else e; L2=1/float(e@np.linalg.inv(C)@e); v=e*np.sqrt(12*L2); w,V=np.linalg.eigh(C-np.outer(e,e)*L2*.999); g=V[:,1]*np.sqrt(12*max(w[1],.05)); droite=np.array([e[1],-e[0]])
    if g@droite<0: g=-g
    n=np.linalg.norm(g); u=g/n; pente=abs(float(e[0])); u=u*max(.15,.75-pente)+droite; u/=np.linalg.norm(u)   # les chiffres gardent presque leurs angles droits : penches et ecrases, ils ne se liraient plus
    haut=np.linalg.norm(v); n=max(n,min(7.5,haut*.95)*(1 if n>4.5 else .8)); g=u*n
    if u@droite<.77: u=droite*.77+(e*np.sign(u@e))*.64; g=u*n   # jamais plus de quarante degres de travers
    return np.stack([g,v,c-g/2-v/2],1)
TAILLES={'hmjmps':.80,'hfjmps':.66}; TAILLE=.8   # Fabien : aussi grand que le 13, le 47 parait trop gros, et encore plus sur le dos etroit des femmes
CHEVEUX=np.zeros(256,bool)
def tete(p,m,c):
    """la tete : la plus grosse tache de peau et de cheveux pres du haut du dos (les mains sont petites, les chaussures loin)"""
    n=(p!=0)&~BLEU[p]&~voisins(m)&~ceinture(p); r,g,b=(PAL[p][...,k] for k in range(3)); n&=~FORT[p]&~((r>84)&(g>r*.70)&(b<r*.68)); best=None   # ni peau ni cheveux : un reflet jaune
    for t in morceaux(n):
        k=t.sum()
        if k<14 or CHEVEUX[p[t]].sum()<6: continue
        y,x=np.nonzero(t); d=np.hypot(x-c[0],y-c[1]); pres=d<17
        if pres.sum()<10: continue
        q=min(k,45)-1.6*d[pres].mean()
        if best is None or q>best[0]: best=(q,np.array([x[pres].mean(),y[pres].mean()]))
    return None if best is None else best[1]
def bas(p,m):
    """la direction du bas du dos : de la nuque a la ceinture, quelle que soit la pose"""
    y,x=np.nonzero(m); c=np.array([x.mean(),y.mean()]); best=None
    for t in morceaux(ceinture(p)&~m):
        if t.sum()<4: continue
        y,x=np.nonzero(t); d=np.array([x.mean(),y.mean()]); r=np.hypot(*(d-c))
        if r<18 and (best is None or t.sum()>best[0]): best=(t.sum(),d)
    h=tete(p,m,c); b=None if best is None else best[1]
    if h is not None and b is not None and float((h-c)@(b-c))>0: h=None   # du meme cote que la ceinture : ce n'est pas la tete
    if h is not None and b is not None:   # debout, la nuque dit tout ; penche, la tete part en avant et c'est le milieu du dos qui dit vrai
        a1=(b-h)/max(1e-6,np.linalg.norm(b-h)); a2=(b-c)/max(1e-6,np.linalg.norm(b-c)); t=np.degrees(np.arccos(np.clip(a1[1],-1,1))); k=float(np.clip(1-(t-14)/24,.15,1)); v=a1*k+a2*(1-k); return v/max(1e-6,np.linalg.norm(v))
    elif b is not None: v=b-c
    elif h is not None: v=c-h
    else: return None
    n=np.linalg.norm(v); return v/n if n>3 else None
def flou(v,w,n=2):
    """moyenne de proche en proche des valeurs connues (w)"""
    v=v*w[...,None]; w=w.astype(float)
    for _ in range(n):
        a=np.pad(v,((1,1),(1,1),(0,0))); b=np.pad(w,1); K=((0,0,4),(0,1,2),(1,0,2),(0,-1,2),(-1,0,2),(1,1,1),(-1,-1,1),(1,-1,1),(-1,1,1)); h,l=w.shape
        v=sum(k*a[1+y:h+1+y,1+x:l+1+x] for y,x,k in K)/16; w=sum(k*b[1+y:h+1+y,1+x:l+1+x] for y,x,k in K)/16
    return v/np.maximum(w,1e-6)[...,None],w
POIDS=np.array([3.,5.,2.]); JAUNE_PUR=np.array([228.,216.,12.]); LIBRES=None
def proche(c):
    global LIBRES
    if LIBRES is None: LIBRES=np.arange(1,229)
    d=((PAL[LIBRES][None]-c[:,None])**2*POIDS).sum(2); return LIBRES[d.argmin(1)]
def image(p,avant):
    """une image : rend (nouvelle image, deformation, note)"""
    m=numero(p)
    if m is None: return p,avant,None
    o=p.copy(); y,x=np.nonzero(m); large=min(x.max()-x.min(),y.max()-y.min())+1; rgb=PAL[p].astype(float); drap=BLEU[p]&~voisins(m)
    if drap.sum()<12: drap=BLEU[p]&~m
    if drap.sum()<6: return p,avant,None
    # le tissu sous le numero : le bleu d'alentour, qui avance de proche en proche, avec ses plis
    tissu=rgb.copy(); connu=drap.copy(); trou=(p!=0)&~drap&(m|voisins(m))
    for _ in range(40):
        reste=trou&~connu
        if not reste.any(): break
        v,w=flou(tissu,connu,1); neuf=reste&(w>.2)
        if not neuf.any(): neuf=reste&(w>0)
        if not neuf.any(): break
        tissu[neuf]=v[neuf]; connu|=neuf
    o[m]=proche(tissu[m])
    if m.sum()<16 or large<4: A=avant; note=0
    else:
        sens=bas(p,m)
        if sens is None: sens=avant[:,1]/np.linalg.norm(avant[:,1]) if avant is not None else np.array([0,1.])
        elif avant is not None:   # d'une image a l'autre, le dos tourne sans saut
            z=avant[:,1]/np.linalg.norm(avant[:,1]); sens=sens+(.6*z if z@sens>.3 else 0); sens/=np.linalg.norm(sens)
        A=deforme(m,sens); note=1
    if note==0:   # de profil : le trait jaune du 13, plus fin
        coeur=m&(p==58)|(m&(p==59)); o[coeur]=p[coeur]; return o,avant,0
    # la lumiere : celle que le 13 recevait (son jaune le plus franc, alentour), adoucie, puis les plis du tissu
    lu=(rgb@POIDS)/10; pur=(JAUNE_PUR@POIDS)/10; fort=m&np.isin(p,[58,59,60,62,63,64]); L=np.where(fort,lu/pur,0); q=np.pad(L,1); L=np.max([q[1+a:q.shape[0]-1+a,1+b:q.shape[1]-1+b] for a in (-1,0,1) for b in (-1,0,1)],0)
    L,_=flou(L[...,None],L>0,3); L=L[...,0]; moyen=np.median((tissu[m]@POIDS)/10); plis=np.clip(((tissu@POIDS)/10)/max(moyen,1),.72,1.18); L=np.clip(L*plis**.8,.30,1.)
    B=A.copy(); B[:,2]=A[:,2]+(A[:,0]+A[:,1])*(1-TAILLE)/2; B[:,:2]*=TAILLE
    net=pixels(A,m,p.shape)
    if net is not None and NUM=='48':   # au bord d'un dos etroit, la derniere colonne du 8 tombait hors du dos : le numero se decale d'un pixel ou deux pour rester entier
        global TROUS
        vu=voisins(ferme(m))&(p!=0)&(BLEU[p]|m); best=None
        for a in (0,-1,1,-2,2):
            for b in (0,-1,1,-2,2):
                n2=np.roll(np.roll(net,a,0),b,1); s=(n2*vu).sum()-1.4*(abs(a)+abs(b))
                if best is None or s>best[0]+1e-6: best=(s,n2,np.roll(np.roll(TROUS,a,0),b,1))
        net,TROUS=best[1],best[2]
    if net is not None:   # un vetement, pas une affiche : le jaune suit les plis, s'eteint vers le bas et du cote de l'ombre, et deteint sur ses bords
        yy,xx=np.nonzero(net); q=np.pad(net,1); bord=np.maximum(np.maximum(q[1:-1,:-2],q[:-2,1:-1]),np.maximum(q[1:-1,2:],q[2:,1:-1])*.6)*(1-net)*(1-(TROUS&(net==0))); lt=(tissu@POIDS)/10; ref=np.percentile(lt[yy,xx],80); creux=np.clip(lt/max(ref,1),.55,1.12)**1.35
        hauteur=np.clip((np.arange(p.shape[0])-yy.min())/max(1,yy.max()-yy.min()),0,1)[:,None]; grain=np.array([[((x*7+y*13)%5)/5 for x in range(p.shape[1])] for y in range(p.shape[0])]); L=np.clip(L*creux*(.95-.16*hauteur)-.08*grain,.40,.97)
    v=net*.90+bord*.20 if net is not None else np.clip((poser(QUATRE_SEPT,B,p.shape,6)-.17)*1.5,0,1)
    v=v*(voisins(ferme(m))&(p!=0)&(BLEU[p]|m)); ou=v>.08
    c=v[...,None]*JAUNE_PUR*L[...,None]+(1-v[...,None])*tissu; o[ou]=proche(c[ou])
    if net is not None:
        t=TROUS&(net==0)&(p!=0)&(BLEU[p]|m)
        if t.any(): o[t]=proche(tissu[t]*.74)
    return o,A,note
def direction(b,q,n):
    out=bytearray(); A=None; notes=[]
    for i in range(n):
        w,h,s,dx,dy=struct.unpack('>HHIhh',b[q:q+12]); p=np.frombuffer(b[q+12:q+12+w*h],np.uint8).reshape(h,w); o,A,k=image(p,A); notes.append(k); out+=b[q:q+12]+o.tobytes()+b[q+12+w*h:q+12+s]; q+=12+s
    return bytes(out),q,notes
def fichier(b):
    n=struct.unpack('>H',b[8:10])[0]; off=struct.unpack('>6I',b[34:58]); fait={}; o=bytearray(b); notes=[]
    for d in range(6):
        if off[d] in fait or 62+off[d]>=len(b): continue
        r,q,k=direction(b,62+off[d],n); o[62+off[d]:q]=r; fait[off[d]]=1; notes+=k
    return bytes(o),notes
def un(a):
    global TAILLE,NOM
    src,dst,nom,sortie=a; TAILLE=TAILLES[nom]; NOM=nom; classes(); r,k=fichier(open(src,'rb').read()); open(sortie+'/'+dst,'wb').write(r); return [z for z in k if z is not None]
def main():
    from concurrent.futures import ProcessPoolExecutor
    sortie=sys.argv[1]; os.makedirs(sortie,exist_ok=True)
    if not os.path.exists(SRC+'/hmjmpsaa.frm'): extraire()
    l=[(SRC+'/'+f,b+f[6:] if NUM!='48' else b+'l'+f[7:],a,sortie) for a,b in SUITS for f in sorted(os.listdir(SRC)) if f.startswith(a) and (NUM!='48' or f[6:8] in('aa','ab'))]; notes=[]
    with ProcessPoolExecutor(max(1,min(6,(os.cpu_count() or 2)-1))) as ex:
        for k in ex.map(un,l,chunksize=4): notes+=k
    v=[z for z in notes if z>0]; print('combinaisons : %d fichiers, %d images avec un %s, %d de profil'%(len(l),len(v),NUM,notes.count(0)))
    if len(l)<(4 if NUM=='48' else 150) or len(v)<(80 if NUM=='48' else 500): sys.exit('combinaisons : il manque des dessins')
if __name__=='__main__': main()
