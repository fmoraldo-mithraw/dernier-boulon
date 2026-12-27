import sys,os,re; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from drv import *
# Chacun est a son poste (postes.txt), sur chaque carte. Se joue aussi avec les cartes deja installees (test/anciens_postes.sh) : les scripts doivent y ramener les gens.
MAPS={'BOULON2':(173,72,104),'ABRI47':(174,104,88),'BONENT':(175,92,106),'VISAVIS':(176,86,107),'PROVID':(177,120,103),'PEAGE':(178,72,103),'RIVETS':(179,100,96),'ZERO':(180,92,104),'PASENC':(181,96,104),'BUNKER':(182,96,108),'NEUFCENT':(183,80,99),'RELAIS':(184,92,106),'EGLISE':(186,104,112)}
want={}; m=e=None
for l in open(os.path.join(HERE,'../../postes.txt'),encoding='utf-8'):
    l=l.split('#')[0].strip()
    if not l: continue
    if l[0]=='[': m,e=l.strip('[]').split(); continue
    p=l.split()
    if p[0] in '+-~_x>' or p[3]=='=': continue
    want.setdefault((m,int(e)),[]).append((p[0],int(p[4]),int(p[5]),int(p[1]),int(p[2])))
new()
# personnes que l'histoire cache au debut : leur absence n'est pas une faute
last=None
for (m,e),l in want.items():
    n,x,y=MAPS[m]
    if m!=last: go(n,x,y,0); last=m
    cmd('tele %d %d'%(h(x,y),e),wait=1.5) if e else None
    got=[(p[1],p[2]) for p in folk(e)]; old=[z for z in l if (z[1],z[2]) not in got and (z[3],z[4]) in got]; far=[z for z in l if (z[1],z[2]) not in got and (z[3],z[4]) not in got]
    print(('   OK ' if not old and got and len(far)*2<len(l) else '!!! ')+m,e,'%d/%d a leur poste'%(len(l)-len(old)-len(far),len(l)),'restes en arriere :',old,'| absents ou en marche :',far)
    if old or not got or len(far)*2>=len(l): FAIL.append(m)
    shot('poste_%s%d'%(m,e))
for m,x,y,n in ((179,113,118,'bar_rivets'),(183,128,87,'bar_neufcent')): go(m,x,y,0); time.sleep(1); shot(n)
n=len(log()); go(174,104,88,0); cmd('tele %d 1'%h(89,92),wait=1.5); shot('auguste'); meet('Auguste',1); shot('auguste2'); leave()
go(177,131,96,0); time.sleep(2); shot('mairie'); meet('Fulgence',0); shot('maire'); leave()
print("ECHECS",FAIL)
