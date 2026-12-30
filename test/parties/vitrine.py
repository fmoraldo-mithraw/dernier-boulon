# Une photo de tout ce qui a change le 30 decembre 2026 : les camps, les capitaines, les nouveaux, les pieces, les sorties, les armures.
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


def vue(m,x,y,n,e=0,attente=1.5):
    go(num(m),x,y,e); cmd('tele %d %d'%(h(x,y),e),wait=.6); time.sleep(attente); bye(); cmd('endcombat','heal'); time.sleep(.5); shot('vi_'+n)
new(); cmd('stat 4 9','xp 60000','heal','sets bomiskha 1','sets boamierd 3','sets bodanver 0')
vue('campkh',94,110,'camp1'); vue('campos',96,110,'camp2'); vue('hameau',82,106,'camp3'); vue('motel',78,104,'camp4')
vue('campkh',62,112,'danvers')
cmd('sets bocampba 1'); vue('campkh',101,99,'erdem')
go(num('repaire'),100,96,1); time.sleep(2)
for nom,qui in (('bat','Bataar'),('nar','Narantsetseg'),('kuc','Kuchlug')):
    f=[q for q in folk(1) if qui in q[0]]; print(nom,f[:1])
    if f: cmd('tele %d 1'%h(f[0][1]-5,f[0][2]+1),wait=1); bye(); cmd('endcombat','heal'); time.sleep(.6); shot('vi_'+nom)
print('ECHECS',FAIL)
