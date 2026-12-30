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
vue('depot3',99,102,'hotel'); vue('depot3',103,112,'enseigne'); vue('depot3',80,102,'suite'); vue('depot3',112,102,'salle'); vue('depot3',117,132,'ezra'); vue('depot3',64,72,'sortie3g'); vue('depot3',149,119,'sortie3d')
vue('depot2',82,115,'gil'); vue('depot2',73,142,'police'); vue('depot2',93,133,'tribunal'); vue('depot2',82,103,'palais'); vue('depot2',111,147,'maddox'); vue('depot2',138,140,'sortie2')
vue('depot1',148,86,'sortie1'); vue('depot1',94,84,'holm')
cmd('sets bomiskha 0'); go(num('depot2'),109,146,0); time.sleep(1); f=[q for q in folk(0) if 'Maddox' in q[0]]; print(f)
if f: cmd('tele %d 0'%h(f[0][1]+4,f[0][2]-1),wait=1); bye(); shot('vi_maddox')
print('ECHECS',FAIL)
