#!/usr/bin/env python3
"""La meche des Khans, au pied de la falaise du ravin : une corde poudreuse qui serpente au sol des pieds de Jochi (111,91) jusqu'a chaque caisse. Sa case est (114,89).
  python3 tools/meche.py color.pal   -> art/depot/meche.frm"""
import sys,os,random
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dinosaure import palette,frm,ROOT
pal=palette(sys.argv[1]).astype(int); R=random.Random(48); W,H,FX,FY=210,130,130,78
def near(c): return 1+int(np.argmin(((pal[1:229]-np.array(c))**2).sum(1)))
P=[(-34,44),(-50,40),(-58,28),(-78,26),(-96,30),(-108,20),(-100,10),(-84,6),(-74,-4),(-52,0),(-34,-14),(-14,-14),(-2,-24),(18,-22),(34,-36),(48,-40),(60,-54)]
def courbe(P,n=14):   # Catmull-Rom
    Q=[P[0]]+P+[P[-1]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=map(np.array,Q[i-1:i+3])
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
px=np.zeros((H,W),np.uint8); C=courbe(P); boucle=[(-34+13*np.cos(t)+t*.5,44+6*np.sin(t)-t*.35) for t in np.linspace(0,12.5,90)]   # ce qu'il en tient encore, enroule a ses pieds
def pose(x,y,c):
    x,y=int(round(x))+FX,int(round(y))+FY
    if 0<=x<W and 0<=y<H: px[y,x]=near(c)
trait=[tuple(p) for p in C]+boucle
for x,y in trait: pose(x+1,y+2,(38,30,22)); pose(x,y+2,(52,42,30))
for i,(x,y) in enumerate(trait):
    e=R.randint(-12,12); s=1.12 if (i//3)%2 else .82   # torsadee
    pose(x,y,[v*s+e for v in (164,140,100)]); pose(x,y+1,[v*s+e for v in (108,86,58)])
    if R.random()<.10: pose(x+R.choice((-2,2)),y+R.choice((-1,1)),(92,76,54))      # effilochee
    if R.random()<.12: pose(x+R.randint(-3,3),y+R.randint(1,4),(44,38,32))      # un peu de poudre a cote
frm(os.path.join(ROOT,'art/depot/meche.frm'),px,FX,FY); print('meche',px.shape)
