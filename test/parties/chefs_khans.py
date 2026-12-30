# Les chefs khans se voient de l'entree (tools/khans.py --capitaine, postes.txt), Danvers et Maddox ont echange leurs armures, les tourelles tirent (src/Escort.cs Arm).
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def dit(t): check(pick(t),'reponse : '+t[:50])
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else '?'))
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas',pid); FAIL.append(('compagnon',pid))
def nuit():
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return
        cmd('hours 1',wait=.5)
    check(False,'la nuit')
E,G=16777216+126,16777216+132
def open_w(p,t): pass

new(); cmd('stat 4 9','xp 60000','heal','sets bomiskha 1')
for m,x,y in (('campkh',92,108),('campos',92,106),('hameau',92,105),('motel',74,104)):
    go(num(m),x,y,0); time.sleep(2); shot('ck_'+m); bye(); cmd('endcombat','heal')
go(num('repaire'),0,0,0) if False else None
go(num('depot1'),92,139,0); 
go(num('depot2'),110,140,0); time.sleep(1); 
f=[q for q in folk(0) if 'Maddox' in q[0]]; print(f)
if f: cmd('tele %d 0'%h(f[0][1]-3,f[0][2]+2),wait=1); shot('ck_maddox')
go(num('campkh'),62,112,0); time.sleep(1); shot('ck_danvers')
go(num('repaire'),0,0,0) if False else None
for nom,x,y in (('bat',82,112),('nar',96,82),('kuc',116,122)):
    go(num('repaire'),x,y,1); time.sleep(1.5); shot('ck_'+nom); bye(); cmd('endcombat','heal')
print('=== une place chez chacun'); 
for m,x,y,n in (('depot2',72,142,'police'),('depot2',84,104,'palais'),('depot2',94,132,'tribunal'),('depot3',80,102,'suite'),('depot3',112,100,'salle')):
    go(num(m),x,y,0); time.sleep(1); shot('ck_'+n)
print('ECHECS',FAIL)
