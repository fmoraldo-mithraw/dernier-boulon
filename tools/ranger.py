#!/usr/bin/env python3
"""L'armure des Rangers de la RNC (masque à gaz aux yeux rouges, long manteau), pour un homme et pour une femme.

Dessins de Goat_Boy11, repris tels quels avec son accord contre une mention (pour lui et pour Fallout Yesterday) :
  - « Fallout Et Tu - Tycho as an NCR Ranger » (nexusmods.com/fallout2/mods/161), l'homme (NMRANG), sans arme lourde ;
  - « Desert Rangers of Sonora » (No Mutants Allowed), la femme (HFRNGF), complète.
Ajouté ici : les armes lourdes de l'homme (K, L minigun, M lance-roquettes), image par image, sur les gestes de la robe du jeu, habillée en Ranger (voir Tailor).

  python3 tools/ranger.py TYCHO_DIR SONORA_DIR JEU_DIR color.pal SORTIE      (JEU_DIR : harobe k? l? m? .frm du jeu ; RANGER_CLAIR=1 : sans le filtre sombre)
"""
import sys,os,glob,struct,re
import numpy as np

def palette(p):
    d=open(p,'rb').read()[:768]; return [tuple(min(255,c*4) for c in d[i*3:i*3+3]) for i in range(256)]
def read(path):
    """En-tête (version, fps, action, images), et par rotation (sx, sy, [(w,h,ox,oy,pixels)])."""
    d=open(path,'rb').read(); ver,fps,act,n=struct.unpack('>IHHH',d[:10]); sx=struct.unpack('>6h',d[10:22]); sy=struct.unpack('>6h',d[22:34]); of=struct.unpack('>6I',d[34:58]); one=re.search(r'\.FR([0-5])$',path,re.I); out={}
    for r in ([int(one[1])] if one else range(6)):
        q=62 if one else 62+of[r]; fr=[]
        for _ in range(n):
            w,h,s,ox,oy=struct.unpack('>HHIhh',d[q:q+12]); fr.append((w,h,ox,oy,d[q+12:q+12+w*h])); q+=12+w*h
        out[r]=(sx[r],sy[r],fr)
    return (ver,fps,act,n),out
def load(files,who,anim):
    """Une animation entière, qu'elle soit en un fichier ou en six."""
    f=files.get(f'{who}{anim}.FRM')
    if f: return read(f)
    rot={}; head=None
    for r in range(6):
        f=files.get(f'{who}{anim}.FR{r}')
        if not f: return None
        head,one=read(f); rot.update(one)
    return head,rot
def write(path,head,rot):
    ver,fps,act,n=head; body=b''; of=[]
    for r in range(6):
        of.append(len(body))
        for w,h,ox,oy,px in rot[r][2]: body+=struct.pack('>HHIhh',w,h,w*h,ox,oy)+px
    open(path,'wb').write(struct.pack('>IHHH',ver,fps,act,n)+struct.pack('>6h',*[rot[r][0] for r in range(6)])+struct.pack('>6h',*[rot[r][1] for r in range(6)])+struct.pack('>6I',*of)+struct.pack('>I',len(body))+body)

SIZE=(360,300); FOOT=(180,220)
def place(one,k):
    """L'image k, posée sur une toile par rapport à la case du personnage."""
    sx,sy,fr=one; dx=sx+sum(f[2] for f in fr[:k+1]); dy=sy+sum(f[3] for f in fr[:k+1]); w,h,_,_,px=fr[k]; c=np.zeros((SIZE[1],SIZE[0]),np.uint8); a=np.frombuffer(px,np.uint8).reshape(h,w); x=FOOT[0]+dx-w//2; y=FOOT[1]+dy-h+1
    x0,y0,x1,y1=max(0,x),max(0,y),min(SIZE[0],x+w),min(SIZE[1],y+h); c[y0:y1,x0:x1]=a[y0-y:y1-y,x0-x:x1-x]; return c
def cut(canvases,sx,sy):
    """L'inverse : des toiles vers des images, avec le décalage de chacune par rapport à la précédente."""
    out=[]; px=py=0
    for c in canvases:
        yy,xx=np.where(c>0); x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1; w,h=x1-x0,y1-y0; ax=x0+w//2-FOOT[0]-sx; ay=y1-1-FOOT[1]-sy; out.append((int(w),int(h),int(ax-px),int(ay-py),c[y0:y1,x0:x1].tobytes())); px,py=ax,ay
    return sx,sy,out
def near(m,n=1):
    if n==0: return m
    o=m.copy()
    for _ in range(n): q=o.copy(); q[1:]|=o[:-1]; q[:-1]|=o[1:]; q[:,1:]|=o[:,:-1]; q[:,:-1]|=o[:,1:]; o=q
    return o
def close(m,n=1): return ~near(~near(m,n),n)

def pieces(m):
    """Les morceaux d'un masque."""
    left=m.copy(); out=[]
    for y,x in np.argwhere(m):
        if not left[y,x]: continue
        one=np.zeros_like(m); todo=[(y,x)]; left[y,x]=False
        while todo:
            a,b=todo.pop(); one[a,b]=True
            for Y in (a-1,a,a+1):
                for X in (b-1,b,b+1):
                    if 0<=Y<m.shape[0] and 0<=X<m.shape[1] and left[Y,X]: left[Y,X]=False; todo.append((Y,X))
        out.append(one)
    return out

class Tailor:
    """Habille la robe du jeu en Ranger, image par image (idee de Fabien : elle a deja la coupe d'un manteau, et les gestes de toutes les armes lourdes). Son violet ne sert a rien d'autre : violet, c'est le tissu, qui prend la teinte et les plis du manteau de Tycho ; olive, ce qu'on voit dessous, qui devient l'armure noire ; gris, l'arme, qui reste. La capuche laisse la place au casque et au masque de Tycho, et sa pelerine tombe sur les epaules."""
    def __init__(self,pal,man,game,dye):
        self.dye=np.frombuffer(dye,np.uint8); self.P=np.array(pal,int); P=self.P; self.L=(P@np.array([30,59,11]))//100; self.game=game; r,g,b=P[:,0],P[:,1],P[:,2]; real=np.arange(256)>0
        self.purple=real&(r>=g+8)&(b>=g+6); self.red=real&(r>150)&(g<r*.55)&(b<r*.75)&(b>g*.55)
        self.skin=real&(r>120)&(r>g+18)&(g>b)&(self.L<190)&~self.red; self.olive=real&(r>=g-10)&(g>b+6)&(self.L<112)&~self.skin; self.flame=real&(r>195)&(g>r*.45)&(b<g+20)
        stand=[load(man,'NMRANG','AA')[1][q] for q in range(6)]; self.stand=[place(s,0) for s in stand]
        c=np.concatenate([s[164:200].ravel() for s in self.stand]); c=c[c>0]; warm=[int(v) for v in np.unique(c) if r[v]>g[v]>=b[v] and r[v]-b[v]>=12 and .74<=g[v]/r[v]<=.92 and (c==v).sum()>=3]; WL=self.L[warm]
        def ramp(f): return np.array([warm[int(np.argmin(np.abs(WL-f(v))))] for v in range(256)],np.uint8)
        self.coat=ramp(lambda v:min(118,20+v*1.55)); self.glove=ramp(lambda v:min(64,18+v*.28)); gray=[v for v in range(1,229) if 0<self.L[v]<96 and max(P[v])-min(P[v])<=12]; GL=self.L[gray]; self.armor=np.array([gray[int(np.argmin(np.abs(GL-min(92,10+v*.95))))] for v in range(256)],np.uint8)
        self.heads=[self.skull(s) for s in self.stand]; self.walk=load(man,'NMRANG','AB'); self.lower={}
        for q in range(6):                                                      # le bas de Tycho, pose sur le sol (ligne FOOT) et centre sur sa taille : debout, puis a chaque pas
            for k in range(-1,self.walk[0][3]): self.lower[q,k]=self.settle(self.stand[q] if k<0 else place(self.walk[1][q],k))
    def settle(self,c):
        m=(c>0)&(self.L[c]>=24); m=near(~near(~m,1),1)&m; yy,xx=np.where(m); bottom=int(yy.max()); w=(yy>bottom-40)&(yy<bottom-30); return np.roll(np.roll(c,FOOT[0]-int(round((xx[w].min()+xx[w].max())/2)),1),FOOT[1]-bottom,0)
    def skull(self,c):
        solid=near(~near(~(c>0),2),2)&(c>0); yy,xx=np.where(solid); top=yy.min(); return int(np.median(xx[yy<top+10])),int(top)
    def dress(self,anim,r,k):
        c=place(load(self.game,'HAROBE',anim)[1][r],k); on=c>0; yy,xx=np.mgrid[:SIZE[1],:SIZE[0]]; L=self.L[c]; cloth=on&(self.purple[c]|self.red[c]); core=close(near(~near(~cloth,1),1)&cloth,5)     # le corps, sans les bouts isoles
        red=on&(self.P[c][:,:,0]>90)&(self.P[c][:,:,1]<self.P[c][:,:,0]*.6)&(self.P[c][:,:,2]<self.P[c][:,:,0]*.6)&~cloth; blaze=on&~cloth&(self.flame[c]|red|(L>=150)); inside=~near(~core,2)|(core&(yy>FOOT[1]-34)); lit=blaze&inside; blaze&=~lit; skin=on&self.skin[c]&~blaze&~lit&near(cloth,4); under=on&self.olive[c]&~skin&~blaze&near(core,3); steel=on&~cloth&~lit&~skin&~under
        o=np.where(steel,c,0); shade=np.where(L>78,np.clip(46+(L-78)//5+((xx*5+yy*3)%4)*2,46,74),L); o=np.where(cloth|lit,self.coat[shade],o); o=np.where(skin,self.glove[L],o); o=np.where(under,self.armor[L],o)
        # la tete : le haut du tissu, au milieu du corps
        ys,xs=np.where(core); mid=int(np.median(xs)); bottom=int(ys.max()); col=core&(np.abs(xx-mid)<(17 if anim[0]!='M' else 14)); rows=np.where(col.sum(1)>=4)[0]; rows=rows[rows>=bottom-70]; top=int(rows[0]); X=int(np.median(xs[(ys>=top)&(ys<top+9)&(np.abs(xs-mid)<20)])); rx,ry=self.heads[r]; base=self.stand[r]
        front=steel&near(~near(~steel,1),1) if anim[0]=='M' else np.zeros_like(on)                                            # le tube passe devant la tete
        hood=(yy>=top-3)&(yy<top+12)&(np.abs(xx-X)<9)&~front&~blaze; o[hood&(yy<top+9)]=0
        wx0=ys[(ys>=bottom-40)&(ys<bottom-30)]; wide=xs[(ys>=bottom-40)&(ys<bottom-30)]; hip=int(round((wide.min()+wide.max())/2)) if len(wide) else mid
        # le bas : le manteau ouvert de Tycho, ses jambes, ses bottes et son ombre (Fabien : « ressemble trop a une robe »)
        belt=bottom-36; low=yy>=belt; Pc=self.P[c]; metal=on&(np.abs(Pc[:,:,0]-Pc[:,:,1])<=12)&(np.abs(Pc[:,:,1]-Pc[:,:,2])<=14)&~((L<20)&(yy>bottom-15))&~cloth; hold=near(~near(~metal,1),1)&metal&(yy>belt-14)     # l'arme seule : grise, d'un bloc, et reliee a ce qu'il tient
        first=np.zeros_like(on)
        for q in pieces(near(hold,1)):
            q&=metal
            if q.sum()>=12 and np.where(q)[0].min()<bottom-15: first|=q
        first=near(first,3)&metal&(yy>belt-14)
        hold=first; flash=blaze&low&near(near(hold,3)|(np.abs(xx-hip)>15),1); hold=hold|(skin&low&near(hold,2)&(yy<belt+12))|(flash&(yy<bottom-10)); legs=np.roll(np.roll(self.lower[r,k%self.walk[0][3] if anim[1]=='B' else -1],hip-FOOT[0],1),bottom-FOOT[1],0); o=np.where(low&~hold,np.where(legs>0,legs,0),o); steel=steel&(hold|~low); blaze&=hold|~low
        wx=int(np.median(xs[(ys>=bottom-40)&(ys<bottom-26)])) if ((ys>=bottom-40)&(ys<bottom-26)).any() else mid; lean=(wx-X)/float(max(1,bottom-34-top)); cape=np.zeros_like(c)
        for y in range(top+8,top+20): cape[y]=np.roll(base[ry+(y-top)],X-rx+int(round(lean*(y-top-8))))
        arms=(near(steel,2)|skin) if anim[0]=='M' else steel; m=(cape>0)&(near(core,2)|on)&~front&~blaze&~(arms&(np.abs(xx-X)>6)); o=np.where(m,cape,o)
        mask=np.roll(np.roll(base,X-rx,1),top-ry,0); o=np.where((yy>=top-1)&(yy<top+11)&(np.abs(xx-X)<8)&(mask>0)&~front&~blaze,mask,o)
        return np.where((steel|blaze)&(o==c),o,self.dye[o])

def darker(pal,k=.60):
    """Tout s'assombrit, sauf le rouge (les yeux du masque) : demande de Fabien."""
    P=np.array(pal,int); t=np.arange(256,dtype=np.uint8); use=np.array([i for i in range(1,229) if P[i].sum()>0])
    for i in use:
        r,g,b=P[i]
        if r>105 and g<r*.55 and b<r*.6: continue
        if r>215 and g>170 and b<150: continue                    # la flamme d'un tir
        c=np.array([r*k,g*k,b*k*1.02]); t[i]=use[np.argmin(((P[use]-c)**2*np.array([.30,.59,.35])).sum(1))]
    return t.tobytes()

def heavy(pal,man,game,out,name,dye):
    t=Tailor(pal,man,game,dye); made=0
    for w,letters in (('K','ABCDEHIJKL'),('L','ABCDEHIK'),('M','ABCDEHIJ')):
        for z in letters:
            g=load(game,'HAROBE',w+z)
            if not g: print('manque',w+z); continue
            hd,rot=g; n=hd[3]; res={}
            for r in range(6): res[r]=cut([t.dress(w+z,r,k) for k in range(n)],rot[r][0],rot[r][1])
            write(os.path.join(out,name+(w+z).lower()+'.frm'),hd,res); made+=1
    return made

if __name__=='__main__':
    tycho,sonora,jeu,palpath,out=sys.argv[1:6]; man_name,woman_name=(sys.argv[6:8]+['hmrngr','hfrngr'])[:2]; pal=palette(palpath); os.makedirs(out,exist_ok=True)
    def index(d): return {re.sub(r'^ART_CRITTERS_','',os.path.basename(f).upper()):f for f in glob.glob(os.path.join(d,'**','*'),recursive=True)}
    man,woman,game=index(tycho),index(sonora),index(jeu); n=0; dye=darker(pal) if os.environ.get('RANGER_CLAIR')!='1' else bytes(range(256)); plain=bytes(range(256))
    for files,who,name,k in ((man,'NMRANG',man_name,dye),(woman,'HFRNGF',woman_name,plain)):
        for a in sorted({m[1] for f in files for m in [re.match(who+r'(..)\.F..$',f)] if m}):
            if a[0]=='P': continue
            got=load(files,who,a)
            if got: hd,rot=got; write(os.path.join(out,name+a.lower()+'.frm'),hd,{r:(sx,sy,[(w,h,ox,oy,px.translate(k)) for w,h,ox,oy,px in fr]) for r,(sx,sy,fr) in rot.items()}); n+=1
    n+=heavy(pal,man,game,out,man_name,dye); print(n,'animations')
