# Danvers, le Ranger : il part avec la mission, il est au camp, il se bat, il est a la Station, il donne son fusil et s'en va, il revient au ravin.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=1; import math
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie3','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N='dan_'; PO,CK=number('pompe'),number('campkh')
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def ou():
    k=len(log()); cmd('where'); m=re.findall(r'map (\d+) elev (\d)',log()[k:]); return (int(m[-1][0]),int(m[-1][1])) if m else None
def purge(rx,e):
    for _ in range(6):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(rx,q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=.15)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(2)
def passe(x,y,e,vers): usex(x,y,e,S+(139 if vers[2] else 584),wait=4); check(ou()==vers[:2],f'passage {x},{y} -> {vers[:2]} : {ou()}'); OPEN[0]=0
BETES=r'Rat |ecko|corpion|cochon|taupe|ecko|riffemort|Fourmi'
log0=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read(); SNI=int(re.search(r'item SNIPER (\d+)',log0).group(1))
def dan(): l=[q for q in folk(0) if 'Danvers' in q[0] and not q[3] and not q[4]]; return l[0] if l else None
new(); cmd('give 41 3000','stat 4 8','stat 1 8','xp 45000','sk 14 230'); go(D2,112,141,0); check(dan() is not None,'Danvers attend pres de Maddox'); shot(N+'baraque'); meet('Ruth Maddox',0)
for q in ('travail','camp','Cela veut dire','accord'):
    if any(q in x for x in options()[0].values()): P(q)
print(options()); leave()
if True: k=len(log()); cmd('gets bodanver'); print(log()[k:][-60:])
cmd('sets bomiskha 1','sets bodanver 1'); go(D2,96,120,0); time.sleep(5); q=dan(); check(q is not None and abs(q[1]-96)+abs(q[2]-120)<16,'il suit en ville : '+str(q)); meet('Danvers',0); shot(N+'parle'); P('dans votre dos'); P('au printemps'); P('Ne rien dire'); P('masque'); P('Allons-y'); leave()
go(CK,60,112,0); time.sleep(4); q=dan(); check(q is not None,'il est au camp : '+str(q)); shot(N+'camp'); cmd(f'tele {h(92,108)} 0'); time.sleep(5); q=dan(); check(q is not None and abs(q[1]-92)+abs(q[2]-108)<16,'il suit au camp : '+str(q)); OPEN[0]=1; P('Se battre') if 'Se battre' in str(options()[0]) else cmd('sets bocampba 2'); OPEN[0]=0; time.sleep(14); shot(N+'combat'); cmd('endcombat','heal'); print('  camp',[(q[0],q[1],q[2],q[3]) for q in folk(0)])
[cmd(f'kill {h(q[1],q[2])} 0',wait=.15) for q in folk(0) if q[0] in ('Khan','Tolui') and not q[3]]; cmd('endcombat','heal','sets bocampba 3','sets boalertd 1'); go(PO,105,100,0); time.sleep(4); q=dan(); check(q is not None,'il est a la Station : '+str(q)); shot(N+'station'); [P(z) for z in ('Se battre','Regarder dans le tuyau') if z in str(options()[0])]; OPEN[0]=0; time.sleep(2); [cmd(f'kill {h(q[1],q[2])} 0',wait=.15) for q in folk(0) if 'Khan' in q[0]]; cmd('sets bostatkh 3','endcombat','heal','hours 1'); time.sleep(4); sfall('bosoif__',1); OPEN[0]=1; shot(N+'adieu')
OPEN[0]=0; meet('Danvers',0)
P("Qu'est-ce que vous allez"); shot(N+'fusil'); P('Prendre les balles'); time.sleep(3); leave(); sfall('bodanver',2); k=len(log()); cmd(f'give {SNI} 1',f'arme 0 {SNI}'); shot(N+'arme'); key('i'); time.sleep(1.5); shot(N+'sac'); key('Escape'); time.sleep(1); check(dan() is None,'il est parti')
cmd('sets bosoif__ 4'); go(DH,86,94,0); time.sleep(2); q=dan(); check(q is not None,'il revient au ravin : '+str(q)); shot(N+'ravin'); print('ECHECS',FAIL)
