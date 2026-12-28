import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def seen(w,n): return w in log()[n:]
def sg(k): n=len(log()); cmd('gets '+k); m=re.findall(r'gets \S+ = (-?\d+)',log()[n:]); return int(m[-1]) if m else None
def up(x,y,e=0): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1); cmd('endcombat','heal')
def attend(n,sec=20):
    for _ in range(sec):
        if '[REPLY]' in log()[n:]: time.sleep(1); OPEN[0]=1; show(); return True
        time.sleep(1)
    return False
def bye(): leave(); close(); OPEN[0]=0
def clic(x,y,w=1.2): cmd('click %d %d'%(x,y),wait=w)
new(); go(179,100,60,0); go(176,95,106,0); go(178,57,103,0); go(173,66,110,0); cmd('setg 684 1','setg 679 1','setg 691 1','setg 654 2','setg 666 1','sets bosuspec 1','setg 665 3','setg 685 1','sets boacces_ 1','setg 690 1','sets borepdb_ 30','sets boreppe_ -60','sets borepab_ 60','setg 672 1','sets boaccre_ 2','sets boguerre 1',wait=1); time.sleep(4)
cmd('world',wait=6); shot('w0'); clic(890,300); shot('w1')
