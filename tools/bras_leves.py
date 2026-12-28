#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blandine court les bras leves, meme en armure (Fabien : les vrais dessins des armures, pas une couleur sur sa robe).
Pour chacune des sept armures du jeu : toutes ses animations, sauf la course, dont le buste vient de l'animation d'echelle de la meme armure (ae), ou les bras sont en l'air pour de vrai, et les jambes de sa course (at).
De face, le second bras vient de l'autre profil, et le flanc ou l'autre main etait restee reprend le flanc degage en miroir. Fabrique a partir des fichiers du joueur a chaque ./build.sh, jamais dans git.
python3 tools/bras_leves.py <dossier de sortie>"""
import struct,subprocess,os,sys,string,shutil
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); D=os.environ.get('BRAS',R+'/work/bras')
# armure du jeu, place libre de critters.lst (131 a 135, 138, 151 : voir CLAUDE.md et src/Wear.cs), hauteur de la taille et largeur du corps
ARMURES=(('hfcmbt','nmmyca',.40,.24),('hfmaxx','nmltbb',.40,.24),('hflthr','nmmetb',.40,.24),('hfmetl','nmmypa',.40,.24),('hapowr','nmcalj',.42,.36),('hanpwr','nmcana',.42,.38),('harobe','nmcmbt',.40,.30))
FINS=['frm']+['fr%d'%i for i in range(6)]
def extraire():
    os.makedirs(D,exist_ok=True); l=['art/critters/%s%s%s.%s'%(a,x,y,e) for a in [z[0] for z in ARMURES]+['mamtnt'] for x in 'abcdefghijklmr' for y in string.ascii_lowercase for e in FINS]+['color.pal']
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
def marge(a,m=40): b=np.zeros((a.shape[0]+2*m,a.shape[1]+2*m),a.dtype); b[m:-m,m:-m]=a; return b
def corps(a):
    """sans l'ombre portee : on remonte depuis le corps, l'ombre est faite de deux ou trois noirs bleutes ou rouges au ras du sol"""
    d=PAL[a].sum(-1); return (a>0)
def cherche(tpl,a,ymax,pres=None,poids=9.):
    """ou est la tete ? le meilleur accord entre la tete du dessin debout et cette image"""
    h,w=tpl.shape; t=PAL[tpl]; mt=tpl>0; best=None
    for y in range(0,min(ymax,a.shape[0]-h)):
        for x in range(0,a.shape[1]-w):
            p=a[y:y+h,x:x+w]; mp=p>0
            if mp[mt].mean()<.75: continue
            e=(np.abs(PAL[p]-t).sum(-1)*(mt&mp)).sum()+260*(mt&~mp).sum()+110*(mp&~mt).sum()
            if pres is not None: e+=poids*((y-pres[0])**2+(x-pres[1])**2)*max(1,h*w/110)
            if best is None or e<best[0]: best=(e,y,x)
    return best
from collections import deque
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
NOIR=lambda a:(a>0)&(PAL[a].sum(-1)<=66)
def sommet(a):
    """le haut du crane, quand aucun bras ne le depasse"""
    ys=np.nonzero((a>0).any(1))[0]; y=ys[0]; x=np.nonzero(a[y:y+3])[1]; return y,x.mean()
# les poses de l'echelle ou les deux bras sont en l'air et la taille degagee, pour les dix images de la course ; de face, le second bras vient de l'autre profil
POSES={0:[2,2,2,2,6,6,6,6,6,2],1:[2,2,2,2,6,6,6,6,6,2],2:[3,3,4,4,4,5,5,5,4,4],3:[1,1,0,0,0,7,7,7,0,0],4:[2,2,2,2,6,6,6,6,6,2],5:[2,2,2,2,6,6,6,6,6,2]}
MODELE={}
def monter(base,LT=.40,lar=.24,ecart=3):
    aa,ae,at=lire(base+'aa'),lire(base+'ae'),lire(base+'at'); out=[]; tetes={}; n=len(at[0])
    def tete(s,k):
        if (s,k) not in tetes:
            st=aa[s][0]; y,x=sommet(st); H=st.shape[0]; hh=max(8,int(H*.15)); r=st[y:y+hh]; cx=np.nonzero(r)[1]; x0,x1=cx.min(),cx.max()+1; a=marge(ae[s][k]); hh2,ww2=ae[s][k].shape; ref=None if base=='harobe' else MODELE.get((s,k)); pres=None if ref is None else (40+hh2-ref[0]*H,40+ww2/2+ref[1]*H-(x-x0)); b=cherche(r[:,x0:x1],a,40+int(hh2*.45),pres,70. if base[:2]=='hf' else 9.); tetes[s,k]=(b[1],b[2]+x-x0)
            if base=='hfcmbt': MODELE[s,k]=((40+hh2-b[1])/H,(b[2]+x-x0-40-ww2/2)/H)
        return tetes[s,k]
    for s in range(6):
        H=aa[s][0].shape[0]; L=int(H*LT); w=H*lar; row=[]
        for j,a in enumerate(at[s]):
            a=marge(a); ty,tx=sommet(a); wy=ty+L; k=POSES[s][j*10//n]; b=marge(ae[s][k]); hy,hx=tete(s,k); by=int(hy+L)
            def milieu(m,y,x):
                q=np.nonzero(m[y])[0]; q=q[np.abs(q-x)<w*.8]; return q.mean() if len(q) else x
            # le buste : au-dessus de la taille, sans le genou qui depasse sur les cotes
            yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]]; bx=milieu(b,by-3,hx)
            if s in (2,3):   # de face, l'autre main est restee sur le ventre : ce flanc-la reprend le flanc degage, en miroir
                b=b.copy(); sg=-1 if s==2 else 1; haut_=int(hy+H*.20); src=b.copy(); axe=(bx+hx)/2
                for y in range(haut_,by+1):
                    ax=axe+(bx-axe)*(y-haut_)/max(1,by-haut_)
                    for q in range(0,int(w*1.6)):
                        x=int(round(ax+sg*q)); m=int(round(ax-sg*q))
                        lim=w*(.54-.13*(y-haut_)/max(1,by-haut_))
                        if 0<=x<b.shape[1] and 0<=m<b.shape[1] and q>0:
                            b[y,x]=src[y,m] if q<=lim else 0
                            if q>lim and y>haut_+H*.05: b[y,m]=0
            u=(b>0)&(yy<=by); u&=~((yy>by-7)&(np.abs(xx-bx)>w/2+1)); g=pieces(u); u=np.zeros_like(u); 
            for y,x in g[0]: u[y,x]=1
            # les jambes : sous la taille, sans les mains de la course restees en l'air
            l=a.copy(); l[:wy]=0; ps=pieces(l>0)
            for c in ps[1:]:
                if np.mean([y for y,_ in c])<wy+H*.22:
                    for y,x in c: l[y,x]=0
            wx=milieu(a,wy+1,tx); Yl,Xl=np.mgrid[0:l.shape[0],0:l.shape[1]]; l[(Yl<wy+5)&(np.abs(Xl-wx)>w/2+2+(Yl-wy)*.6)]=0; ps=pieces(l>0)
            for c in ps[1:]:
                if np.mean([y for y,_ in c])<wy+H*.22:
                    for y,x in c: l[y,x]=0
            dy,dx=wy-by,int(round(wx-bx)); o=l
            Y,X=np.nonzero(u); y2,x2=Y+dy,X+dx; ok=(y2>=0)&(y2<o.shape[0])&(x2>=0)&(x2<o.shape[1]); o[y2[ok],x2[ok]]=b[Y[ok],X[ok]]
            if s in (2,3):
                t=5-s; k2=POSES[t][j*10//n]; c=marge(ae[t][k2]); cy,cx=tete(t,k2); Yc,Xc=np.mgrid[0:c.shape[0],0:c.shape[1]]; cote=(Xc-cx)*(1 if t==2 else -1)
                br=(c>0)&(cote>ecart+2)&(Yc<cy+H*.22); g=pieces(br); oy,ox=(hy+dy)-cy,(hx+dx)-cx
                for y,x in (g[0] if g else []):
                    q,r=int(round(y+oy)),int(round(x+ox))
                    if 0<=q<o.shape[0] and 0<=r<o.shape[1] and o[q,r]==0: o[q,r]=c[y,x]
            row.append(o)
        out.append(row)
    return out,at

def ecrire(base,out,cible):
    """meme fichier que la course du jeu, memes pas ; le cadre grandit autour du meme point du sol"""
    b=open(D+'/'+base+'at.frm','rb').read(); n=struct.unpack('>H',b[8:10])[0]; off=struct.unpack('>6I',b[34:58]); data=b''; offs=[]
    for s in range(6):
        o=off[s]+62; offs.append(len(data))
        for j in range(n):
            w,h,z,dx,dy=struct.unpack('>HHIhh',b[o:o+12]); o+=12+z; a=out[s][j]; ys,xs=np.nonzero(a); c=40+w//2; demi=max(c-xs.min(),xs.max()+1-c); y0=ys.min(); p=a[y0:40+h,c-demi:c+demi]; data+=struct.pack('>HHIhh',p.shape[1],p.shape[0],p.size,dx,dy)+p.astype(np.uint8).tobytes()
    open(cible,'wb').write(b[:34]+struct.pack('>6I',*offs)+struct.pack('>I',len(data))+data)
def main():
    sortie=sys.argv[1]; os.makedirs(sortie,exist_ok=True); n=0; monter('hfcmbt')
    for base,place,LT,lar in ARMURES:
        l=[f for f in os.listdir(D) if f.startswith(base)]
        if base in('hapowr','hanpwr'): eu={f[6:8] for f in l}; l+=[f for f in os.listdir(D) if f.startswith('mamtnt') and f[6:8] not in eu]   # ce que l'armure n'a pas, le jeu le prend a cette autre silhouette
        l=[f for f in l if f[6] in 'ac' or f[6:8] in ('ba','bb','ra','rb') or (f[6] in 'defghijklm' and f[7] in 'abcd')]   # hors du combat seulement : au combat elle reprend le dessin du jeu (src/Wear.cs)
        for f in l: shutil.copyfile(D+'/'+f,sortie+'/'+place+f[6:]); n+=1
        ecrire(base,monter(base,LT,lar)[0],sortie+'/'+place+'at.frm')
    print('bras leves : %d armures, %d fichiers'%(len(ARMURES),n))
    if n<300: sys.exit('bras leves : il manque des dessins')
if __name__=='__main__': main()
