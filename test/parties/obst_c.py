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
# Le cadenas de Nino, le mort qui sort, les etapes du Pip-Boy, la reputation sur la fiche.
S=33554432
new(); cmd('sk 9 0'); go(173,112,121,0); n=len(log()); o=[l for l in cmd('find 114 119 0').splitlines()][:2]; up(115,120); shot('f0'); cmd('use %d 0'%h(114,119),wait=3.5); check(seen('cadenas neuf',n),'un cadenas'); meet('Josette',0); check(pick('un cadenas sur une caisse'),'Josette a la cle'); shot('f1'); bye(); n=len(log()); up(115,120); cmd('use %d 0'%h(114,119),wait=3.5); check(seen('fil de cuivre',n),'la caisse s ouvre')
# --- Odilon
new(); cmd('sets boarticl 1','sets boodifau 2','sets boacces_ 2','setg 684 3','setg 685 1','sk 7 250'); go(174,101,97,1); meet('Odilon',1); pick('certificat de décès'); shot('g0'); bye(); n=len(log()); go(174,104,90,0); attend(n,8) and bye(); meet('Régis',0); check(pick('Il est dans un sac'),'un mort a sortir'); pick('très contagieux'); shot('g1'); bye(); check(sg('boodifau')==3,'Regis regardera le mur'); go(174,101,97,1); meet('Odilon',1); check(pick('ne comptez pas'),'il part'); bye(); check(sg('boarticl')==4,'il est parti')
# --- le Pip-Boy
new(); go(173,66,110,0); cmd('setg 694 1','sets borelais 1','setg 684 1','setg 679 1','setg 691 1','setg 654 2','setg 666 1','sets bosuspec 1','setg 665 3','sets boaccess 1','setg 685 1','sets boacces_ 1','setg 690 1','sets borepdb_ 30','sets boreppr_ -30','sets boreppe_ -60',wait=1); time.sleep(6)
for g,v in ((13,1),(15,1),(16,1),(17,2),(73,2),(298,2),(19,2),(36,1),(392,15)): gv(g,v)
cmd('sets bosouche 1'); time.sleep(3); gv(16,2); cmd('setg 691 3'); time.sleep(3); gv(16,0); cmd('setg 691 1'); time.sleep(3)
key('p',wait=2); shot('h0'); 
for k,(x,y) in enumerate(((420,150),(420,165),(420,180))): subprocess.run(['xdotool','mousemove',str(x+320),str(y+160),'click','1'],env=ENV); time.sleep(1.5); shot('h%d'%(k+1)); subprocess.run(['xdotool','key','b'],env=ENV)
key('Escape',wait=1.5)
# --- la fiche : aller dans chaque ville, puis onglet Karma
for m,x,y in ((179,100,60),(176,95,106),(177,79,90),(178,57,103),(183,60,98)): go(m,x,y,0)
time.sleep(3); 
for g in (704,736,585): cmd('gvar %d'%g)
key('c',wait=2); shot('i0'); subprocess.run(['xdotool','mousemove','475','440','click','1'],env=ENV); time.sleep(1.5); shot('i1'); key('Escape')
print('ECHECS',FAIL)
