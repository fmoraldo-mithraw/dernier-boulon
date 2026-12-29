#!/usr/bin/env python3
"""Les panneaux de bois plantes dans le sol, en volume : des planches clouees de travers sur deux vrais piquets, l'ecriture au pinceau, la terre remuee au pied. Remplace ceux de tools/enseignes.py, plats comme des affiches.
  python3 tools/planches.py color.pal [apercu.png]      -> art/signs/<numero>.frm
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from volume import *
from veilleur import box,tube
from dinosaure import palette,cone,egg
PLANK,POST,NAIL,TIN=range(4)
def sign(lines,wide,high,leg,ink_,base,seed,size=30,rows=3,cross=None,tin=False,font=None):
    """wide, high : la planche ; leg : hauteur sous la planche"""
    r=np.random.RandomState(seed); T=ink(lines,size,font); z0=leg; ph=high/rows; tilt=r.uniform(-.035,.035,rows); out=r.uniform(-2.2,1.4,(rows,2)); push=r.uniform(-.25,.25,rows); lean=r.uniform(-.03,.03,2); pin=wide/2-6.5
    def boards(p):
        x,y,z=p.T; ds=[]
        for k in range(rows):
            zc=z0+ph*(k+.5); a=-wide/2-out[k,0]*.8; b=wide/2+out[k,1]*.8; q=np.stack([x-(a+b)/2,y-3.4-push[k],(z-zc)-tilt[k]*x*.5],1); jag=.5*np.sin(z*2.1+k)+.35*np.sin(z*4.7+k*2); d=box(q,(0,0,0),((b-a)/2,1.0,ph/2-.32),.25); d=np.maximum(d,np.abs(q[:,0])-(b-a)/2-jag+.6); ds.append(d)
        return ds
    def scene(p):
        x,y,z=p.T; o=[]
        if tin: o.append((TIN,box(np.stack([x,y-3.2-.5*np.sin(x*.9)*0,z-z0-high/2-.02*x],1),(0,0,0),(wide/2,.55,high/2),.3)))
        else: o.append((PLANK,np.min(boards(p),0)))
        ps=[]
        for s,l in zip((-1,1),lean): q=np.stack([x-s*pin-l*z*.6,y+.2*np.sin(z*.2),z],1); d=box(q,(0,0,(z0+high+3)/2-1),(1.9,1.7,(z0+high+3)/2+1),.45); ps.append(np.maximum(d,(z-(z0+high+2.4))+.5*x*s*0+.45*np.abs(x-s*pin)))
        o.append((POST,np.min(ps,0))); o.append((NAIL,np.min([egg(p,(s*pin+dx,4.6,z0+ph*(k+.5)+dz),(.62,.4,.62)) for s in (-1,1) for k in range(rows) for dx,dz in ((-.7,1.4),(.8,-1.5))],0))); return o
    def paint(p,c,b):
        x,y,z=p.T; h,w=T.shape; uw=wide-(5 if len(lines)>1 else 13); vh=uw*h/w*1.12; top=high-3.2
        if vh>top: uw*=top/vh; vh=top
        u=(x+uw/2)/uw+.012*(b.n2-.5); v=(z0+high/2+vh/2-z)/vh+.03*(b.n2-.5); t=lit(T,u,v)*(y>3.2); wear=b.n1*.45+b.n3*.35+b.n2*.2; k=np.clip((t-.35)*3,0,1)*np.clip((.72-wear)*9,.12,1); drip=lit(T,u,v-.10)*(b.run>.60)*(y>3.2)*(t<.3)*(wear<.55)*.75; k=np.maximum(k,drip)
        c=c*(1-k[:,None])+np.array(ink_,float)*(.72+.5*b.n1)[:,None]*k[:,None]
        if cross:
            xx=x/(wide/2-1.5); zz=(z-z0-high/2)/(high/2-1); q=(np.minimum(np.abs(xx-zz),np.abs(xx+zz))<.105)&(y>3.2)&(b.n1*.5+b.n3*.5<.62); c[q]=np.array(cross,float)*(.7+.5*b.n1[q])[:,None]
        return c
    def plank(p,g,b):
        x,y,z=p.T; row=np.clip(((z-z0)/ph).astype(int),0,rows-1); gr=noise(x*.13+row*7,y*1.7,z*1.7,1.,seed+40); c=np.array(base,float)*(.50+.80*gr)[:,None]*(np.array([.92,1.05,.86,1.0])[row%4])[:,None]; grey=np.clip((b.big-.40)*2.2,0,1)*.45; c=c*(1-grey[:,None])+np.array([116,108,96])*(.55+.7*gr)[:,None]*grey[:,None]; c=paint(p,c,b)
        end=np.abs(g[:,0])>.6; c[end]*=.75; split=(np.abs(z-z0-ph*(row+.35+.3*np.sin(row*2.)))<.32)&(np.abs(x)>wide*.22+4*b.n2)&(b.n2>.35); c[split&(lit(T,(x+wide/2)/wide,(z0+high-z)/high)<.3)]*=.35; c[b.run>.66]*=.68; low=np.clip(1-(z-z0)/(high*.35),0,1)*b.n2; c=c*(1-.35*low[:,None]); return c,.03
    def tinp(p,g,b):
        x,y,z=p.T; c=np.array(base,float)*(.75+.35*b.n1)[:,None]; c=paint(p,c,b); m=np.minimum(wide/2-np.abs(x),np.minimum(z-z0,z0+high-z)); k=(b.n1*.4+b.n2*.35+b.n3*.25+.22*np.exp(-m/2.2))>.60; c[k]=RUST*(.55+.8*b.n3[k])[:,None]; c[(b.run>.63)&(z<z0+high*.75)]*=np.array([.86,.66,.52]); return c,.18
    def post(p,g,b): x,y,z=p.T; gr=noise(x*1.8,y*1.8,z*.13,1.,seed+3); c=np.array([92,74,54])*(.45+.85*gr)[:,None]; w=z<5+4*b.n2; c[w]*=.6; return c,.02
    def nail(p,g,b): return RUST*(.5+.5*b.n1)[:,None],.3
    def foot(f,gx,gy): d=np.minimum(np.hypot(f[:,0]-pin,f[:,1]),np.hypot(f[:,0]+pin,f[:,1])); n=noise(f[:,0],f[:,1],f[:,0]*0,1.5,seed); k=(d<4.6+2*n)&(n>.34); return k,np.array([104,84,62])*(.55+.7*noise(gx.ravel(),gy.ravel(),gx.ravel()*0,.8,5))[:,None]
    W=int(wide*.95+60); H=int(high+leg+wide*.5+44); return render(scene,{PLANK:plank,POST:post,NAIL:nail,TIN:tinp},W,H,int(wide*.47+10),int(high+leg+wide*.25+16),seed=seed,foot=foot,shadow=wide*.75+26,dust=.35,bump=.26)
WOODY=(150,122,84); RED_=(150,30,20); BLUE_=(44,70,140)
ALL={'1626':(['PAY HERE','NO REFUNDS'],88,31,20,(140,22,16),(176,160,128),5,dict(rows=3)),'1538':(['IGUANA','ON A STICK'],82,28,18,(222,190,104),(104,44,32),7,dict(rows=3)),'559':(['REPAIRS','ANYTHING'],80,30,20,(204,210,214),(66,82,98),9,dict(rows=2,tin=True)),
 'f26':(['THE FUNFAIR','FREE ADMISSION'],100,30,24,RED_,(196,160,82),11,dict(rows=4)),'f27':(['3 THROWS','1 PRIZE'],76,31,18,(132,18,14),(190,154,80),13,dict(rows=3)),'f28':(['LITTLE PAUL','WILL TUCK YOU IN'],116,30,18,BLUE_,(188,150,76),15,dict(rows=3)),
 '1621':(['1'],36,30,20,RED_,WOODY,17,dict(rows=2,size=70,cross=(28,24,20))),'1625':(['2'],36,30,20,BLUE_,WOODY,19,dict(rows=2,size=70,cross=(28,24,20)))}
if __name__=='__main__':
    pal=palette(sys.argv[1]); made=[]
    for n,(l,w,h,g,i,b,s,k) in ALL.items():
        if len(sys.argv)>3 and n not in sys.argv[3:]: continue
        made.append(write(n,sign(l,w,h,g,i,b,s,**k),pal,'art/signs'))
    if len(sys.argv)>2: sheet(made,pal,sys.argv[2],z=4,W=1900)
