#!/usr/bin/env python3
"""Le Docteur (scenario/LE-DOCTEUR.md) : le smoking du jeu (nmnice) repris image par image. Veste de tweed brun, bretelles et noeud papillon rouges, pantalon ardoise remonte sur les bottines, et surtout les cheveux : bruns, hauts, avec la grande meche qui tombe sur le front.
Fabrique a partir des fichiers du joueur a chaque ./build.sh, jamais dans git.
  python3 tools/docteur.py SORTIE [apercu.png]"""
import os,sys,struct,string,subprocess
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=os.environ.get('TOWN',R+'/bin/Debug/net8.0/town'); D=os.environ.get('DOCT',R+'/work/docteur_base')
FINS=['frm']+['fr%d'%i for i in range(6)]
def extraire():
    os.makedirs(D,exist_ok=True); l=['art/critters/nmnice%s%s.%s'%(x,y,e) for x in 'abcdefghijklmnopqrs' for y in string.ascii_lowercase for e in FINS]+['color.pal']
    for i in range(0,len(l),900): subprocess.run([T,'cat',D]+l[i:i+900],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def noise(h,w,c,s):
    g=np.random.RandomState(s).rand(h//c+3,w//c+3); y,x=np.mgrid[0:h,0:w]/c; i=y.astype(int); j=x.astype(int); fy=y-i; fx=x-j; return (g[i,j]*(1-fx)+g[i,j+1]*fx)*(1-fy)+(g[i+1,j]*(1-fx)+g[i+1,j+1]*fx)*fy
class Doc:
    def __init__(s,pal): s.pal=pal.astype(float); s.memo={}
    def near(s,c):
        k=tuple(int(v)//3 for v in c)
        if k not in s.memo: d=((s.pal[1:229]-np.array(c))**2*np.array([3,5,2])).sum(1); s.memo[k]=int(d.argmin())+1
        return s.memo[k]
    def tete(s,a):
        """Ou est la tete : la peau la plus proche du col blanc, du cote oppose aux jambes ; debout, c'est tout en haut."""
        p=s.pal[a]; on=a>0; skin=on&(p[...,0]>p[...,2]+34)&(p[...,0]>70); white=on&(p.min(-1)>120); ys,xs=np.nonzero(on)
        if len(ys)==0: return None
        if a.shape[0]>44: y0=ys.min(); k=(ys<y0+9); return y0+5,xs[k].mean()
        wy,wx=np.nonzero(white); sy,sx=np.nonzero(skin)
        if len(wy)==0 or len(sy)==0: return None
        c=np.array([wy.mean(),wx.mean()]); d=np.hypot(sy-c[0],sx-c[1]); k=d<d.min()+7; return sy[k].mean(),sx[k].mean()
    def image(s,a,rot,k,anim):
        h=s.tete(a); H,W=a.shape; m=5; b=np.zeros((H+2*m,W+2*m),np.uint8); b[m:-m,m:-m]=a; o=b.copy(); p=s.pal[b]; on=b>0
        if h is None: return o[m:-m,m:-m],0
        hy,hx=h[0]+m,h[1]+m; y,x=np.mgrid[0:b.shape[0],0:b.shape[1]]; up=H>44; lum=p@np.array([.3,.5,.2]); shade=on&(lum<9)&(p[...,1]>=p[...,0])
        skin=on&(p[...,0]>p[...,2]+34)&(p[...,0]>60); white=on&(p.min(-1)>110); far=np.hypot((y-hy),(x-hx)*(.75 if up else 1.)); cloth=on&~skin&~white&~shade; g=noise(b.shape[0],b.shape[1],2,7); fil=((x+y*2)%5==0)
        head=(far<(7.5 if up else 8.5))&((y<hy+(3.5 if rot in(1,2,3,4) else 4.5)) if up else True)&((np.abs(x-hx)<4.6) if up else True); jacket=cloth&~head&(far<27.5 if up else far<28); legs=cloth&~head&~jacket
        for (j,i) in zip(*np.nonzero(jacket)):
            l=lum[j,i]; t=16+l*1.42+(g[j,i]-.5)*20+(9 if fil[j,i] else 0); o[j,i]=s.near((t*1.06+8,t*.80+3,t*.54))
        for (j,i) in zip(*np.nonzero(legs)):
            l=lum[j,i]; t=8+l*.95+(g[j,i]-.5)*8; o[j,i]=s.near((t*.88,t*.90,t*1.0+2))
        for (j,i) in zip(*np.nonzero(skin&(far<12))): c=p[j,i]; o[j,i]=s.near((min(214,c[0]*1.07+10),min(172,c[1]*1.10+10),min(136,c[2]*1.12+14)))
        for (j,i) in zip(*np.nonzero(skin&(far>=12))): c=p[j,i]; o[j,i]=s.near((min(220,c[0]*1.08+8),c[1]*1.1+8,c[2]*1.15+12))
        # les cheveux : chatains, plus hauts, une meche qui part du front et tombe d'un cote
        hair=on&(lum<30)&head&~skin
        def poil(j,i,v): o[j,i]=s.near((22+52*v,16+37*v,10+21*v))
        for (j,i) in zip(*np.nonzero(hair)): poil(j,i,.35+.6*g[j,i]-.04*(j-hy))
        if up:
            top=int(min(np.nonzero(hair)[0])) if hair.any() else int(hy-5); cols=np.nonzero(hair[top:top+3].any(0))[0]
            if len(cols):
                l,r_=cols.min(),cols.max(); side={0:-1,1:1,2:-1,3:1,4:-1,5:1}[rot]; front={0:0,1:1,2:0,3:0,4:-1,5:0}[rot]
                for i in range(l,r_+1): poil(top-1,i,(1.1 if (i-l)%3==0 else .6)+.3*g[top-1,i])
                for i in range(l+1,r_+(front>0)): poil(top-2,i-(front<0),(1.25 if (i-l)%3==1 else .75)+.25*g[top-2,i])
                if front:
                    for n in range(1,4): poil(top-3,(r_+1-n) if front>0 else (l-1+n),1.2-.15*n)
                if front: poil(top-1,(r_+2) if front>0 else (l-2),.8); poil(top,(r_+2) if front>0 else (l-2),.6); poil(top+1,(r_+2) if front>0 else (l-2),.45)
                elif rot in(2,3):       # de face : la meche en travers du front, et une pointe qui depasse
                    e=r_+1 if side>0 else l-1
                    for j in range(0,5): poil(top+j,e,.8-.12*j)
                    poil(top-2,e,.8); mid=(l+r_)//2
                    for n in range(1,4): poil(top-3,e-side*n,1.2-.15*n)     # la vague, d'un seul cote
                    for n in range(5): poil(top+2+n//2,mid-side+side*n,(1.0 if n%2 else .6))
                    poil(top+4,e-side,.4)
                else:                    # de dos : la nuque plus longue
                    for i in range(l,r_+1): poil(int(hy)+3,i,.3+.4*g[int(hy)+3,i])
            if rot in(2,3):              # le noeud papillon, et les bretelles sur la chemise
                wy,wx=np.nonzero(white&(far<16)&(y>hy+3))
                if len(wy):
                    y0=wy.min()+1; cx=int(round(wx[wy<=y0+2].mean()))
                    sh=white&(y>y0+1)
                    for (j,i) in zip(*np.nonzero(sh)): v=lum[j,i]; o[j,i]=s.near((v*.86+10,v*.80,v*.74))
                    for i,j,c in ((-2,-1,(150,24,28)),(-2,0,(120,16,22)),(-1,0,(168,32,34)),(0,0,(92,10,16)),(1,0,(168,32,34)),(2,0,(120,16,22)),(2,-1,(150,24,28)),(-2,1,(96,12,18)),(2,1,(96,12,18))): o[y0+1+j,cx+i]=s.near(c)
            # les bottines : le pantalon s'arrete un peu haut
            ys,xs=np.nonzero(legs)
            if len(ys):
                yb=ys.max()
                for (j,i) in zip(ys,xs):
                    if j>yb-5: v=lum[j,i]; o[j,i]=s.near((26+v*.5,20+v*.42,16+v*.34))
        return o,m
    def maitre(s,a,rot,k,anim):
        """Le Maitre : un costume noir tres bien coupe, une chemise blanche, une cravate bordeaux, des gants noirs, les cheveux plaques, et la barbiche. Pas de cape : Fabien l'a trouvee moche."""
        h=s.tete(a); o=a.copy(); on=a>0; p=s.pal[a]; lum=p@np.array([.3,.5,.2]); H,W=a.shape; up=H>44
        if h is None: return o,0
        hy,hx=h; y,x=np.mgrid[0:H,0:W]; far=np.hypot(y-hy,(x-hx)*(.75 if up else 1)); skin=on&(p[...,0]>p[...,2]+34)&(p[...,0]>60); shirt=on&(p.min(-1)>110)
        # l'etoffe : le meme tombe que le smoking, plus noire dans les creux, un reflet froid sur les epaules
        for j,i in zip(*np.nonzero(on&~skin&~shirt&(lum>9)&~((far<8)&(y<hy+3)))): v=max(0,lum[j,i]-14)*.80; o[j,i]=s.near((v*.90+7,v*.90+7,v*1.0+10))
        for j,i in zip(*np.nonzero(skin&(far>12))): v=lum[j,i]*.26; o[j,i]=s.near((v+8,v+8,v+10))
        for j,i in zip(*np.nonzero(skin&(far<9))): c=p[j,i]; o[j,i]=s.near((min(226,c[0]*1.03+8),c[1]*1.02+10,c[2]*1.05+16))
        if up:
            for j,i in zip(*np.nonzero(on&(lum<30)&~skin&(far<8)&(y<hy+3))): o[j,i]=s.near((30,27,26) if (y[j,i]<hy-3 and (i+j)%3==0) else (17,15,16))
            if rot in(1,4):         # une touche de gris a la tempe, rien de plus
                d=1 if rot==1 else -1; j,i=int(round(hy)),int(round(hx))-d
                if on[j,i]: o[j,i]=s.near((92,90,88))
            if rot in(2,3):         # la cravate, au milieu de la chemise
                wy,wx=np.nonzero(shirt&(far<17)&(y>hy+3))
                if len(wy):
                    y0=wy.min(); y1=wy.max(); mid=wx[wy<=y0+3].mean(); end=wx[wy>=y1-1].mean()
                    for j in range(y0,y1+1):                # un noeud large, puis le pan, qui s'elargit en descendant
                        u=(j-y0)/max(1,y1-y0); c=mid*(1-u)+end*u; ww=3 if j-y0<2 else 2 if u<.55 else 3; a0=int(round(c-(ww-1)/2.))
                        for n in range(ww):
                            if 0<=a0+n<W and (shirt[j,a0+n] or n==1): o[j,a0+n]=s.near((128,30,44) if n==0 else (98,20,32) if n==1 else (70,14,24))
            f=np.nonzero(skin&(far<8.5)&(y>hy))
            if rot in(1,2,3,4) and len(f[0]):
                yb=f[0].max(); xs=f[1][f[0]>=yb-1]; cx=int(round(xs.mean()))+(1 if rot==1 else -1 if rot==4 else 0)
                for dy,dx in ((0,0),(1,0),(-1,-1),(-1,1)) if rot in(2,3) else ((0,0),(1,0)):
                    if 0<=yb+dy<H and 0<=cx+dx<W: o[yb+dy,cx+dx]=s.near((24,18,18))
        return o,0
    def silence(s,a,rot,k,anim):
        """Celui qu'on oublie : plus grand que nous, un costume noir, des mains trop longues, et une tete pale, trop grosse, avec deux trous a la place des yeux et pas de bouche."""
        h=s.tete(a); H,W=a.shape; m=9; on=a>0; p=s.pal[a]; lum=p@np.array([.3,.5,.2]); up=H>44
        if h is None: o=np.zeros((H+2*m,W+2*m),np.uint8); o[m:-m,m:-m]=a; return o,m
        hy,hx=h; y,x=np.mgrid[0:H,0:W]; far=np.hypot(y-hy,(x-hx)*(.75 if up else 1)); skin=on&(p[...,0]>p[...,2]+34)&(p[...,0]>60); head=(far<(7.5 if up else 8))&((y<hy+4.5) if up else True)&((np.abs(x-hx)<5.5) if up else True); b=a.copy()
        for j,i in zip(*np.nonzero(on&~head&~skin&(lum>9))): v=lum[j,i]*.62; b[j,i]=s.near((v+3,v+3,v+7)) if lum[j,i]<110 else s.near((150,150,146))
        for j,i in zip(*np.nonzero(skin&~head)): v=lum[j,i]; b[j,i]=s.near((v*.92+24,v*.90+22,v*.84+22))
        b[head]=0
        if up:      # la silhouette s'allonge : une rangee sur huit est doublee, du col aux genoux
            rows=[]; 
            for j in range(H):
                rows.append(j)
                if hy+4<j<H-14 and j%7==3: rows.append(j)
            b=b[rows]; 
        o=np.zeros((b.shape[0]+2*m,W+2*m),np.uint8); o[m:m+b.shape[0],m:-m]=b; Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; cy=hy+m-3; cx=hx+m; g=noise(o.shape[0],o.shape[1],2,3)
        ry,rx=(8.2,5.2) if up else (6.6,6.6); d=((Y-cy)/ry)**2+((X-cx)/(rx*np.where(Y<cy,1.08,.86)))**2; k=d<1
        for j,i in zip(*np.nonzero(k)): v=1-.42*max(0,(i-cx)/rx)-.30*max(0,(j-cy)/ry)-.18*d[j,i]; q=(166*v+20*(g[j,i]-.5),160*v+20*(g[j,i]-.5),146*v+18*(g[j,i]-.5)); o[j,i]=s.near(q)
        face={0:None,1:1,2:0,3:0,4:-1,5:None}[rot]
        if up and face is not None:
            for sd in ((-1,1) if face==0 else (face,)):
                ex=cx+(sd*2.2 if face==0 else sd*2.6)+(1 if rot==2 else -1 if rot==3 else 0)*(.8 if face==0 else 0)
                for j,i in zip(*np.nonzero(k&(np.hypot((X-ex)*1.0,(Y-(cy+1.6))*.85)<1.7))): o[j,i]=s.near((20,17,16))
            for j,i in zip(*np.nonzero(k&(np.abs(Y-(cy+5.6))<.6)&(np.abs(X-cx-(face*2))<2.2))): o[j,i]=s.near((92,84,74))
        return o,m
    def fichier(s,src,dst,anim,image=None):
        d=open(src,'rb').read(); n=struct.unpack('>H',d[8:10])[0]; off=struct.unpack('>6I',d[34:58]); size=struct.unpack('>I',d[58:62])[0]; seul=src[-1] in '012345'; body=b''; new=[]; seen={}
        for r in range(6):
            if off[r] in seen and not(r==0): new.append(seen[off[r]]); continue
            q=62+off[r]; at=len(body)
            if q>=len(d): new.append(0); continue
            seen[off[r]]=at; new.append(at)
            for k in range(n):
                w,h,z,dx,dy=struct.unpack('>HHIhh',d[q:q+12]); a=np.frombuffer(d[q+12:q+12+w*h],np.uint8).reshape(h,w); q+=12+z; o,m=(image or s.image)(a,int(src[-1]) if seul else r,k,anim)
                if m:   # le cadre grandit autour du meme point du sol : autant a gauche qu'a droite, rien en bas
                    o=o[:o.shape[0]-m]; ys,xs=np.nonzero(o); top=ys.min() if len(ys) else 0; o=o[top:]; L=m
                    while L>0 and not o[:,m-L].any() and not o[:,o.shape[1]-1-(m-L)].any(): L-=1
                    o=o[:,m-L:o.shape[1]-(m-L)]
                body+=struct.pack('>HHIhh',o.shape[1],o.shape[0],o.size,dx,dy)+o.astype(np.uint8).tobytes()
        open(dst,'wb').write(d[:34]+struct.pack('>6I',*new)+struct.pack('>I',len(body))+body)
def main():
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    if not os.path.exists(D+'/nmniceaa.frm'): extraire()
    pal=np.minimum(np.frombuffer(open(D+'/color.pal','rb').read()[:768],np.uint8).reshape(256,3).astype(int)*4,255); s=Doc(pal); n=0
    for f in sorted(os.listdir(D)):
        if f.startswith('nmnice') and len(f)==12: s.fichier(D+'/'+f,out+'/doctor'+f[6:],f[6:8]); s.fichier(D+'/'+f,out+'/silenc'+f[6:],f[6:8],s.silence); s.fichier(D+'/'+f,out+'/maitre'+f[6:],f[6:8],s.maitre); n+=1
    print('le Docteur :',n,'fichiers')
    if n<40: sys.exit('docteur : il manque des dessins')
    if len(sys.argv)>2:
        from PIL import Image
        S=Image.new('RGB',(6*250,1000),(96,84,70)); row=0
        for name,ks in (('aa',(0,)),('ab',(3,)),):
            d=open(out+'/doctor'+name+'.frm','rb').read(); cnt=struct.unpack('>H',d[8:10])[0]; off=struct.unpack('>6I',d[34:58])
            for r in range(6):
                q=62+off[r]
                for k in range(cnt):
                    w,h,z,dx,dy=struct.unpack('>HHIhh',d[q:q+12]); a=np.frombuffer(d[q+12:q+12+z],np.uint8).reshape(h,w); q+=12+z
                    if k in ks: S.paste(Image.fromarray(np.where(a[...,None]>0,pal[a],(96,84,70)).astype(np.uint8)).resize((w*7,h*7),0),(r*250,5+row*490))
            row+=1
        S.save(sys.argv[2])
if __name__=='__main__': main()
