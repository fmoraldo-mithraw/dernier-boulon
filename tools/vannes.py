#!/usr/bin/env python3
"""Les trois vannes du collecteur (La Soif, acte 1), en volume : un gros tuyau qui sort du sol, un corps de vanne boulonne, et un volant peint qui a passe deux cents ans dans l'humidite.
Fabien a refuse les premieres ("ultra moches") : des roues plates, trop fines et trop propres. La camera, la lumiere et l'ombre au sol sont celles de tools/veilleur.py.
  python3 tools/vannes.py color.pal [apercu.png]           -> art/depot/vanne1.frm (bleue), vanne2.frm (jaune), vanne3.frm (rouge)
"""
import sys,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,noise,frm,cone,egg,melt,ROOT
from veilleur import box,tube,ring,wire,EL,T1
PIPE,CAST,BOLT,WHEEL,STEM,PLATE=range(6)
def turn(p,c,a):
    """Le volant regarde vers nous, un peu leve : on tourne autour de l'axe x."""
    q=p-np.array(c,float); s,k=np.sin(a),np.cos(a); return np.stack([q[:,0],q[:,1]*k+q[:,2]*s,-q[:,1]*s+q[:,2]*k],1)
def vanne(p,tilt=0.):
    o=[]; bolts=lambda c,ax,R,n,r=.95: np.min([egg(p,np.array(c,float)+R*np.array([[0,np.cos(a),np.sin(a)],[np.cos(a),0,np.sin(a)],[np.cos(a),np.sin(a),0]][ax]),(r,r,r)) for a in np.arange(n)*2*np.pi/n+.3],0)
    # le tuyau : il sort du sol, porte la vanne, et repart vers le mur par un coude
    col=tube(p,(0,0,14),2,6.0,15,.5); low=tube(p,(0,0,1.4),2,9.6,1.4,.4); mid=tube(p,(0,0,22.4),2,8.6,1.3,.4); mid2=tube(p,(0,0,25.4),2,8.6,1.3,.4); up=tube(p,(0,0,43),2,5.6,6,.5); mid3=tube(p,(0,0,40),2,8.0,1.2,.4)
    elbow=wire(p,[(0,0,46),(0,-1,50),(0,-4.5,53.6),(0,-9,55),(0,-17,55)],5.4); o.append((PIPE,np.minimum(col,melt(up,elbow,1.2)))); collar=np.minimum(tube(p,(0,-8,55),1,7.2,1.1,.4),tube(p,(0,-14,55),1,10.4,1.5,.4))   # la bride du bout, boulonnee au mur
    body=melt(egg(p,(0,0,32.6),(8.6,8.2,8.4)),tube(p,(0,5,32.6),1,5.6,6,.6),1.6); o.append((CAST,np.min([body,low,mid,mid2,mid3,collar,tube(p,(0,11.6,32.6),1,7.0,1.1,.3)],0)))
    o.append((BOLT,np.min([bolts((0,0,3.2),2,7.9,7),bolts((0,0,27.2),2,7.3,8,.85),bolts((0,0,41.6),2,6.8,7,.8),bolts((0,12.9,32.6),1,5.7,6,.9),bolts((0,-12,55),1,8.5,8,1.1)],0)))
    # la tige, le presse-etoupe et le volant
    o.append((STEM,np.minimum(tube(p,(0,16.4,32.6),1,1.7,5.2,.3),tube(p,(0,13.6,32.6),1,3.0,1.5,.4))))
    q=turn(p,(0,20.6,32.6),-.16+tilt); R=14.2; a=np.arctan2(q[:,2],q[:,0])+.35; rad=np.hypot(q[:,0],q[:,2]); k=2*np.pi/5; b=(a+k/2)%k-k/2
    rim=np.hypot(rad-R,q[:,1])-1.95; grip=rim-.35*np.maximum(0,np.cos(a*15)); spoke=np.maximum(np.hypot(rad*np.sin(b)+1.3*np.sin(rad*.24),q[:,1]+1.6*(1-(rad/R)**2)*0-1.5*np.cos(rad/R*1.5))-(1.75-.35*rad/R),rad-R); hub=np.min([tube(q,(0,1.2,0),1,3.5,1.9,.5),tube(q,(0,3.4,0),1,1.9,.9,.3)],0)
    o.append((WHEEL,np.minimum(melt(grip,spoke,.9),hub)))
    # une plaque emaillee, pendue de travers a la bride
    r=turn(p,(7.6,9.6,20.4),0); s,c=np.sin(.12),np.cos(.12); r=np.stack([r[:,0]*c-r[:,2]*s,r[:,1],r[:,0]*s+r[:,2]*c],1); o.append((PLATE,box(r,(0,0,-4.4),(4.2,.35,2.9),.2))); o.append((STEM,wire(p,[(4.4,8.6,24),(5.4,9.6,19.4)],.32))); return o
def shoot(pal,paint,seed,n=4):
    scene=vanne; W,H=90,110; ax,ay=46,88; X,Y=np.meshgrid((np.arange(W*n)+.5)/n-ax,(np.arange(H*n)+.5)/n-ay); s,c=np.sin(EL),np.cos(EL)
    ex=np.array([np.cos(T1),np.sin(T1)]); ey=np.array([np.sin(T1),-np.cos(T1)]); right=np.array([ex[0],ey[0],0.]); far=np.array([ex[1],ey[1],0.]); up=far*s+np.array([0,0,c]); look=far*c-np.array([0,0,s]); light=np.array([-.52,.50,.72]); light/=np.linalg.norm(light)
    o=X.ravel()[:,None]*right-Y.ravel()[:,None]*up-look*120; t=np.zeros(len(o)); live=np.arange(len(o)); hit=np.zeros(len(o),bool); near=lambda p: np.min([d for _,d in scene(p)],0)
    for k in range(130):
        p=o[live]+t[live,None]*look; v=near(p); t[live]+=v*.75; done=v<.05; hit[live[done]]=True; live=live[~done&(t[live]<240)]
        if len(live)==0: break
    h=np.where(hit)[0]; p=o[h]+t[h,None]*look; al_=scene(p); mats=np.array([m for m,_ in al_]); kind=mats[np.stack([d for _,d in al_]).argmin(0)]; e=.22; g=np.stack([near(p+np.eye(3)[i]*e)-near(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9
    x,y,z=p.T; n1=noise(x,y,z,1.5,seed); n2=noise(x,y,z,4.6,seed+1); n3=noise(x,y,z,.7,seed+2); run=noise(x*1.2,y*1.2,z*.12,1.3,seed+3); g=g+.22*np.stack([n3-.5,noise(x,y,z,.7,seed+5)-.5,noise(x,y,z,.7,seed+6)-.5],1); g/=np.linalg.norm(g,axis=1)[:,None]
    sh=np.ones(len(h)); q=np.full(len(h),.7)
    for k in range(24): v=near(p+g*.4+q[:,None]*light); sh=np.minimum(sh,np.clip(5*v/q,0,1)); q+=np.clip(v,.4,4)
    ao=.55*np.clip(near(p+g*2.4)/2.4,0,1)+.45*np.clip(near(p+g*.9)/.9,0,1); rust=lambda k: np.array([104,56,32])*(.45+.95*n3[k])[:,None]; deep=np.array([52,32,22])
    base=np.array([[82,76,68],[64,60,57],[74,60,48],[0,0,0],[92,84,74],[150,144,128]],float); col=base[kind].copy()
    on=lambda *k: np.isin(kind,k)
    k=on(PIPE,CAST); col[k]*=(.62+.6*n1[k])[:,None]; r=k&(n2*.55+n1*.45>.47); col[r]=rust(r); r=k&(run>.60)&(z<40); col[r]=col[r]*.45+rust(r)*.45; r=k&(n2*.5+n3*.5>.60); col[r]=deep*(.8+.6*n3[r])[:,None]; wet=k&(z<6+5*n2); col[wet]=col[wet]*.5+np.array([44,54,40])*(.5+.5*n1[wet])[:,None]
    k=on(BOLT); col[k]=rust(k)*.75+np.array([20,18,16])
    # la peinture : passee, ecaillee sur le chant ou les mains et l'eau l'ont mangee, avec la rouille dessous
    k=on(WHEEL); col[k]=np.array(paint)*(.66+.42*n2[k])[:,None]; edge=np.clip(1-near(p-g*1.2)/-1.2,0,1); chip=k&(n1*.5+n3*.32+.24*n2+.16*np.clip(g[:,2],0,1)>.60); halo=k&~chip&(n1*.5+n3*.32+.24*n2+.16*np.clip(g[:,2],0,1)>.54); col[halo]=col[halo]*.55+np.array([112,92,72])*.35; col[chip]=rust(chip); dirt=k&(run>.62); col[dirt]*=.62; r=k&(n2*.5+n3*.5>.66); col[r]=deep
    k=on(STEM); col[k]*=(.6+.6*n3[k])[:,None]; r=k&(n1>.5); col[r]=rust(r)
    k=on(PLATE); col[k]*=(.7+.4*n1[k])[:,None]; r=k&(n2*.5+n1*.5>.55); col[r]=rust(r); txt=k&(np.abs((z*1.1)%1.9-.9)<.42)&(np.abs(x-7.6)<3.1)&(n3>.3); col[txt]*=.42
    dust=np.clip(g[:,2]-.45,0,1)*(.3+.6*n2); col=col*(1-dust[:,None]*.5)+np.array([86,80,70])*dust[:,None]*.5
    dif=np.clip(g@light,0,1)*sh; half=light-look; half/=np.linalg.norm(half); spec=np.clip(g@half,0,1)**20*sh*np.select([on(WHEEL)&~chip,on(STEM),on(PIPE,CAST,BOLT)],[.42,.4,.16],0)
    l=(.24+.17*(.5+.5*g[:,2]))*(.3+.7*ao)+1.02*dif*(.5+.5*ao); out=col*l[:,None]+spec[:,None]*np.array([176,170,150])*(1-.6*n2[:,None])+(n3[:,None]-.5)*12
    big=np.zeros((H*n*W*n,3)); al=np.zeros(H*n*W*n); big[h]=out; al[h]=1; big=big.reshape(H,n,W,n,3).sum((1,3)); al=al.reshape(H,n,W,n).sum((1,3)); solid=al>=n*n*.42; rgb=big/np.maximum(al,1)[...,None]
    gx,gy=np.meshgrid(np.arange(W)+.5-ax,np.arange(H)+.5-ay); f=gx.ravel()[:,None]*right-(gy.ravel()/s)[:,None]*far; q=np.full(W*H,1.); best=np.full(W*H,9.)
    for k in range(30): v=near(f+q[:,None]*light); best=np.minimum(best,v/q*7); q+=np.clip(v,.6,5)
    D=np.linalg.norm(f,axis=1).reshape(H,W); shade=((best<.5)&(D.ravel()<46)).reshape(H,W)&(np.add.outer(np.arange(H),np.arange(W))%2==0)&~solid; rgb[shade]=[15,14,13]
    # la rouille qui a coule sur le sol, au pied du tuyau
    ring_=(D<15+3*np.sin(gx*.7)+3*np.cos(gy))&~solid&(noise(gx,gy*2,gx*0,1.5,seed+9)>.46)&(np.add.outer(np.arange(H),np.arange(W))%2==1); rgb[ring_]=np.array([70,46,32])*(.7+.6*noise(gx,gy,gx*0,.8,seed+4)[ring_])[:,None]; mask=solid|shade|ring_
    return np.clip(rgb,0,255),mask,(ax+10,ay+8)   # le dessin est pousse contre le mur, une demi-case derriere sa case (Fabien)
# la bleue et la jaune sont sur une case de x pair, plus haute sur l'ecran que celle de la rouge : sans cela, leur pied flotte sur le mur (Fabien : "seule la rouge est parfaite")
BAS={'vanne1':6,'vanne2':6}
if __name__=='__main__':
    from PIL import Image
    from dinosaure import quant
    pal=palette(sys.argv[1]); made=[]
    for name,paint,seed in (('vanne1',(60,104,156),11),('vanne2',(190,152,50),23),('vanne3',(156,50,40),37)):
        rgb,on,(fx,fy)=shoot(pal,paint,seed); px=quant(rgb,on,pal); ys,xs=np.where(px>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; px=px[y0:y1,x0:x1]; frm(os.path.join(ROOT,'art/depot',name+'.frm'),px,fx-x0,fy-1-y0-BAS.get(name,0)); made.append(px); print(name,px.shape[::-1])
    if len(sys.argv)>2:
        fond=np.array([70,70,70]); im=Image.new('RGB',(1300,520),tuple(fond)); x=10
        for px in made: g=Image.fromarray(np.where(px[...,None]>0,pal[px],fond).astype(np.uint8)); im.paste(g.resize((g.width*5,g.height*5),0),(x,10)); im.paste(g,(x+4,440)); x+=g.width*5+20
        im.save(sys.argv[2])
