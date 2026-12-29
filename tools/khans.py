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

if __name__=='__main__':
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
