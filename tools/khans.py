#!/usr/bin/env python3
"""Les derniers Khans (La Soif, fin de partie), teints sur les dessins du joueur : rien de tout cela ne va dans git.
  - les griffemorts zebres du vieux Khan, sur maclaw : la peau noircie, des rayures pales qui partent de l'echine ;
  - la tenue khan, homme et femme, sur l'armure de metal (hmmetl, hfmetl) : cuir rouge et bronze. Aucun mod n'en propose pour Fallout 2 (cherche en decembre 2026).
    Fabien a refuse la premiere version des deux : le griffemort blanc raye partout, et le blouson avec la toque de fourrure ; puis la ceinture de tissu rouge, qu'on ne comprenait pas a cette taille.
  python3 tools/khans.py DOSSIER color.pal SORTIE GRIFFEMORT HOMME FEMME      (les noms des places dans critters.lst)
"""
import sys,os,glob,re
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ranger import palette,read,write,near

def tools(pal):
    P=np.array(pal,float); L=P@np.array([.30,.59,.11]); use=np.array([i for i in range(1,229) if P[i].sum()>0])
    memo={}
    def nearest(c):
        k=tuple(int(v)>>2 for v in c)
        if k not in memo: memo[k]=int(use[np.argmin(((P[use]-c)**2*np.array([.30,.59,.35])).sum(1))])
        return memo[k]
    return P,L,nearest
def noise(h,w,seed):
    g=np.random.default_rng(seed).random((h//3+3,w//3+3)); y,x=np.mgrid[:h,:w]/3.; i,j=y.astype(int),x.astype(int); a,b=y-i,x-j; return g[i,j]*(1-a)*(1-b)+g[i+1,j]*a*(1-b)+g[i,j+1]*(1-a)*b+g[i+1,j+1]*a*b

def zebra(P,L,nearest):
    """La vraie peau du griffemort, noircie, et des rayures pales qui partent de l'echine et se perdent vers le ventre. Elles suivent la ligne du dos : dressees sur les reins, penchees sur la queue. Les griffes et les yeux restent."""
    def paint(w,h,px,r):
        a=np.frombuffer(px,np.uint8).reshape(h,w); lum=L[a]; body=(a>0)&(a<229)&(lum>14); yy=np.mgrid[:h,:w][0].astype(float); rgb=P[a].astype(float)
        if body.sum()<20: return px
        top=np.array([np.where(body[:,x])[0].min() if body[:,x].sum()>2 else -1 for x in range(w)],float); known=np.where(top>=0)[0]
        if len(known)<4: return px
        top=np.interp(np.arange(w),known,top[known]); s=np.convolve(np.pad(top,6,mode='edge'),np.ones(13)/13,'valid'); depth=yy-s[None,:]; slope=np.gradient(s); arc=np.cumsum(np.sqrt(1+slope**2)); arc=arc-arc[int(known.mean())]
        u=arc[None,:]+depth*np.clip(slope[None,:],-1.2,1.2)*.8+(noise(h,w,3)-.5)*5; wave=.5+.5*np.sin(u*2*np.pi/11)+(noise(h,w,8)-.5)*.35; lim=.60+.45*np.clip(depth/34,0,1.4); st=body&(wave>lim); soft=body&~st&(wave>lim-.12)
        g=lum[...,None]*np.array([.62,.60,.60])+6; rgb=np.where(body[...,None],g*.8+rgb*.12,rgb); rgb[st]=np.minimum(230,lum[st][:,None]*np.array([1.75,1.62,1.35])+30); rgb[soft]*=1.35
        o=a.copy(); ys,xs=np.where(body)
        for y,x in zip(ys,xs): o[y,x]=nearest(np.clip(rgb[y,x],0,255))
        return o.tobytes()
    return paint

def khan(P,L,nearest,woman):
    """L'armure de metal, passee au cuir rouge et au bronze, un pantalon sombre. Les armes gardent leur couleur."""
    def paint(w,h,px,r,down):
        a=np.frombuffer(px,np.uint8).reshape(h,w); R,G,B=(P[a][...,k].astype(float) for k in range(3)); lum=L[a]; on=(a>0)&(a<229); skin=on&(R>G*1.22)&(G>B*1.02)&(R>76)&(R-B>34); rgb=P[a].astype(float); yy,xx=np.mgrid[:h,:w]; solid=on&(lum>7)
        if solid.sum()<20: return px
        rows=np.where(solid.sum(1)>=3)[0]
        if len(rows)==0: return px
        foot=rows.max(); cloth=solid&~skin; near_=np.ones_like(on); shade=np.zeros_like(on); metal_up=np.zeros_like(on)
        if not down:
            legs=solid&(yy>foot-34)&(yy<foot-20); ax=int(np.median(np.where(legs)[1])) if legs.any() else w//2; col=solid&(np.abs(xx-ax)<10); tall=[y for y in np.where(col.sum(1)>=3)[0] if y>foot-70]
            if not tall: return px
            top=tall[0]; hx=int(np.median(np.where(col&(yy>=top)&(yy<top+7))[1])); head=(yy<top+10)&(np.abs(xx-hx)<6); cloth&=~head; near_=np.abs(xx-ax)<20; shade=(yy>foot-14)&(lum<26); spike=on&(yy>=top-8)&(yy<top+12)&(np.abs(xx-hx)>=5)&~skin&(B>=R*.86); metal_up=spike
        def tint(m,c,k=1.,b=0.): c=np.array(c,float); rgb[m]=(lum[m][:,None]*k+b)*c/np.dot(c,[.30,.59,.11])
        metal=(cloth&near_&(B>=R*.86)&~shade)|metal_up; brown=cloth&near_&~metal&~shade; low=lum<104; gold=(R>B*2.1)&(R>90)
        tint(metal&low,(98,58,42),.86); tint(metal&~low,(182,140,84),.80); tint(brown&~gold,(86,78,68),.98); o=a.copy(); m=(metal|(brown&~gold)); ys,xs=np.where(m)
        for y,x in zip(ys,xs): o[y,x]=nearest(np.clip(rgb[y,x],0,255))
        return o.tobytes()
    return paint

def boss(P,L,nearest,chef=True):
    """Togoril (Fabien) : une superarmure prise a un paladin, noircie au feu. Les plaques du haut et les cuissards sont tendus de cuir rouge, les aretes frottees au bronze, une bande de peau rayee barre le torse, et deux cornes sont vissees au casque."""
    red,gain=((126,40,30),.78) if chef else ((158,34,24),1.05)      # les capitaines (Fabien : "qu'on remarque les personnages importants facilement") : l'armure de combat, tendue de rouge vif, qu'on voit d'un bout a l'autre du camp
    def paint(w,h,px,r,down):
        a=np.frombuffer(px,np.uint8).reshape(h,w); on=(a>0)&(a<229)&(L[a]>9); lum=np.where(L[a]>125,125+(L[a]-125)*.22,L[a]); rgb=P[a].astype(float); yy,xx=np.mgrid[:h,:w]      # l'eclair d'un tir blanchit l'armure : pas la peinture
        if on.sum()<40: return px,None
        o=a.copy(); n=noise(h,w,5); top=np.where(on.any(1))[0].min(); foot=np.where(on.any(1))[0].max(); H=max(1,foot-top); u=(yy-top)/H
        def tint(m,c,k=1.,b=0.): c=np.array(c,float); rgb[m]=(lum[m][:,None]*k+b)*c/np.dot(c,[.30,.59,.11])
        tint(on,(84,78,74),.56,5)                                               # noircie
        edge=on&(lum>np.percentile(lum[on],82)); 
        if not down:
            cx=int(np.median(np.where(on&(u<.16))[1])); torso=on&(u>.17)&(u<.42); arm=torso&(np.abs(xx-cx)>7); leather=(arm&(u<.33))|(on&(u>.56)&(u<.74)) if chef else (torso&(u<.48))|(on&(u>.52)&(u<.70)); leather&=lum>(26 if chef else 14)
            tint(leather,red,gain,4)
            band=on&(u>.19)&(u<.50)&(np.abs((xx-cx)*(1 if r in(1,2,3) else -1)+(yy-top-.34*H)*.9)<2.4); st=((yy+xx)//2)%2==0; tint(band&st,(58,46,40),.60,4); tint(band&~st,(206,188,150),.72,14)
            edge&=~band
        else:
            leather=on&(n>(.60 if chef else .42))&(lum>26); tint(leather,red,gain,4)
        tint(edge,(190,142,80),.86); worn=on&(n>.72)&(lum>40)&~edge; tint(worn,(104,64,42),.70); rouge=on&(rgb[...,0]>rgb[...,1]*2.1); rgb[rouge]*=np.minimum(1,150/np.maximum(rgb[rouge][:,0],1))[:,None]      # jamais de rouge fluorescent dans l'eclair d'un tir
        for y,x in zip(*np.where(on)): o[y,x]=nearest(np.clip(rgb[y,x],0,255))
        return o.tobytes(),(None if down else (cx,top))
    return paint
def horns(P,nearest,w,h,ox,oy,px,at,r,spikes=True):
    """Deux cornes de brahmine, de part et d'autre du casque ; le cadre grandit autour du meme point du sol."""
    m=11; a=np.zeros((h+m,w+2*m),np.uint8); a[m:,m:-m]=np.frombuffer(px,np.uint8).reshape(h,w); cx,top=at[0]+m,at[1]+m; bone=lambda v: nearest(np.array([214*v,196*v,158*v])); C={0:((-4,3),(4,3)),1:((-2,2),(3,3)),2:((-4,3),(4,3)),3:((-4,3),(4,3)),4:((-3,3),(2,2)),5:((-4,3),(4,3))}[r]
    for k,(dx,dy) in enumerate(C):
        g=-1 if k==0 else 1; far=(r==1 and k==0) or (r==4 and k==1)
        for i,(x,y) in enumerate(((0,0),(1,0),(2,-1),(3,-2),(4,-3),(4,-4),(4,-5),(3,-6),(3,-7))):
            X,Y=cx+dx+g*x,top+dy+y; v=(.60+.05*i)*(.6 if far else 1)
            if 4<=i<7 and 0<=Y<a.shape[0] and 0<=X-g<a.shape[1] and (not far or a[Y,X-g]==0): a[Y,X-g]=bone(v*.70)
            for t in range(3 if i<3 else 2 if i<7 else 1):
                if 0<=Y+t<a.shape[0] and 0<=X<a.shape[1] and (not far or a[Y+t,X]==0): a[Y+t,X]=bone(v*(1 if t==0 else .62))
    if not spikes: return a.shape[1],a.shape[0],ox,oy,a.tobytes()
    # les pointes : forgees, vissees aux epaulieres et aux coudes ; l'acier est sombre au pied et use au bout
    iron=lambda v: nearest(np.array([150*v+14,132*v+10,108*v+6])); body=a>0; foot=np.where(body.any(1))[0].max(); H=foot-top
    def spike(x,y,vx,vy,n):
        for i in range(n):
            X,Y=x+vx*i,y+vy*i; v=.30+.75*i/max(1,n-1)
            for t in range(3 if i<n*.4 else 2 if i<n*.75 else 1):
                q=int(round(X+(t if abs(vy)>=abs(vx) else 0))),int(round(Y+(0 if abs(vy)>=abs(vx) else t)))
                if 0<=q[1]<a.shape[0] and 0<=q[0]<a.shape[1]: a[q[1],q[0]]=iron(v*(1 if t==0 else .60))
    wide=r not in(1,4)
    for g in (-1,1):
        for k,d in enumerate((7,10,13,16) if wide else (3,6,9)):
            x=cx+g*d
            if not(0<=x<a.shape[1]): continue
            col=np.where(body[top+3:top+int(.36*H),x])[0]
            if len(col): spike(x,top+3+col[0]-1,g*(.18+.24*k),-1.,(6,8,8,6)[k]-(1 if not wide else 0))
        for u in ((.33,.40) if wide else (.36,)):       # le coude
            y=top+int(u*H); row=np.where(body[y])[0]; row=row[np.abs(row-cx)<24]
            if len(row): spike((row.max()+1) if g>0 else (row.min()-1),y,g*1.,-.28,4)
    return a.shape[1],a.shape[0],ox,oy,a.tobytes()

if __name__=='__main__':
    if sys.argv[1] in ('--chef','--capitaine'):         # python3 tools/khans.py --chef|--capitaine DOSSIER color.pal SORTIE NOM [dessin du jeu]
        src,palpath,out,name=sys.argv[2:6]; chef=sys.argv[1]=='--chef'; base=sys.argv[6] if len(sys.argv)>6 else 'hapowr'; pal=palette(palpath); P,L,nearest=tools(pal); os.makedirs(out,exist_ok=True); b=boss(P,L,nearest,chef); n=0
        for f in sorted(glob.glob(os.path.join(src,'*'))):
            m=re.match(base+r'(..)\.(fr.)$',re.sub(r'^art_critters_','',os.path.basename(f).lower()))
            if not m: continue
            anim,ext=m.groups(); hd,rot=read(f); down=anim[0]=='b'; new={}
            if anim[0]=='r': continue            # le corps au sol : tools/gestes.py le tire de la derniere image de la chute
            for r,(sx,sy,fr) in rot.items():
                q=[]
                for w,h,ox,oy,px in fr:
                    n_=len(q); tall=h>54 and n_<2 and anim not in('bl','bi','bm'); p,at=b(w,h,px,r,down and not tall)      # il tombe : passe les deux premieres images, ni cornes ni pointes, on ne sait plus ou est la tete
                    if at: q.append(horns(P,nearest,w,h,ox,oy,p,at,r,chef))
                    else: q.append((w,h,ox,oy,p))
                new[r]=(sx,sy,q)
            path=os.path.join(out,name+anim+'.'+ext); n+=1
            if ext=='frm': write(path,hd,new)
            else:                        # une seule direction par fichier : le cadre a grandi, on recrit tout
                import struct
                raw=open(f,'rb').read(); fr=new[int(ext[2])][2]; body=b''.join(struct.pack('>HHIhh',w,h,w*h,ox,oy)+px for w,h,ox,oy,px in fr); open(path,'wb').write(raw[:58]+struct.pack('>I',len(body))+body)
        print(name,':',n,'fichiers'); sys.exit(0 if n else 1)
    src,palpath,out,claw,man,woman=sys.argv[1:7]; pal=palette(palpath); P,L,nearest=tools(pal); os.makedirs(out,exist_ok=True); n=0; z=zebra(P,L,nearest); k={'hmmetl':(man,khan(P,L,nearest,False)),'hfmetl':(woman,khan(P,L,nearest,True))}
    for f in glob.glob(os.path.join(src,'*')):
        b=re.sub(r'^art_critters_','',os.path.basename(f).lower()); m=re.match(r'(maclaw|hmmetl|hfmetl)(..)\.(fr.)$',b)
        if not m: continue
        who,anim,ext=m.groups(); hd,rot=read(f); down=anim[0] in 'br' or anim in('ch','cj','as','at','ar'); new={}
        for r,(sx,sy,fr) in rot.items(): new[r]=(sx,sy,[(w,h,ox,oy,z(w,h,px,r) if who=='maclaw' else k[who][1](w,h,px,r,down)) for w,h,ox,oy,px in fr])
        name=claw if who=='maclaw' else k[who][0]; path=os.path.join(out,name+anim+'.'+ext)
        if ext=='frm': write(path,hd,new)
        else:                                                             # une seule direction : on garde l'entete du fichier
            raw=bytearray(open(f,'rb').read()); q=62
            for w,h,ox,oy,px in new[int(ext[2])][2]: raw[q+12:q+12+w*h]=px; q+=12+w*h
            open(path,'wb').write(raw)
        n+=1
    print(n,'fichiers')
