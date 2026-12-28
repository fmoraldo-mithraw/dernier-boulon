import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
S=33554432
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def opts(): return ' | '.join(options()[0].values())
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]) or re.findall(r'%s\D+(-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else log()[n:][-80:]))
def dit(text,what=None): check(pick(text),what or text)
def nuit():      # il est neuf heures passees
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return True
        cmd('hours 1',wait=.5)
    print('!!! pas de nuit'); return False
def wipe(t,e=0):
    for _ in range(5):
        n=len(log()); cmd('who %d'%e,wait=1.5); l=[(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1)
def bande(texte):      # la bande parle la premiere
    for _ in range(14):
        if '[REPLY]' in log(): show(); OPEN[0]=1
        if texte in opts(): return True
        time.sleep(1)
    return False
def who(w,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(m[0],int(m[1]),int(m[2]),int(m[3]),int(m[4])) for m in re.findall(r'(\S.*?) \((\d+),(\d+)\) dead (\d) hidden (\d)',log()[n:]) if w in m[0]]
def alive(w,e=0): return [p for p in who(w,e) if not p[3]]
def tue(w,e=0):
    for p in alive(w,e): cmd('kill %d %d'%(h(p[1],p[2]),e),wait=.2)
# La chute du bunker, preparee jusqu'au bout : le gouteur, les trois jours, l'enquete, les trois sabotages, l'assaut, Hautmont, le partage.
new(); cmd('stat 7 900','heal','give 41 5000','sets borelais 4','sets bopoison 4','sets bopreuve 2','sets boepreuv 4','sets borepco_ -60','sets bobanco_ 1','setg 685 11','sk 7 200','sk 14 200','sk 13 200','sk 12 200','sk 9 200','sk 15 200','sk 1 150')
print('=== le doyen'); go(182,112,112,0); meet('Onésime',0); dit('vous offre une brahmine'); dit('deux cents dollars'); shot('a0'); dit('Je m'); bye(); sv('bochute_',1); sv('bobanco_',0)
cmd('sets bochute_ 4')
print('=== sans rien preparer'); go(184,100,112,0); meet('Carmin',0); dit("C'est le moment"); check('Tant pis pour les cases' in opts(),'les cases vides'); dit('Tant pis'); bye(); go(182,58,113,0); time.sleep(4); shot('f0'); 
for w in ('Garde du bunker','Guibert','Berthe','Colin'): tue(w,1)
cmd('tele %d 1'%h(90,110),wait=2); time.sleep(3); shot('f2')
for w in ('Garde du bunker','Guibert','Berthe','Colin'): tue(w,1)
for k in range(3): key('space'); time.sleep(1)
key('Return'); time.sleep(1); cmd('endcombat','heal'); tue('Garde du bunker',2); cmd('tele %d 2'%h(90,110),wait=2); time.sleep(4); shot('f3'); check(len(alive('Collines',2))==4,'les renforts'); sv('bochute_',5)
for w in ('Garde du bunker','Collines'): tue(w,2)
for k in range(3): key('space'); time.sleep(1)
key('Return'); time.sleep(2); cmd('endcombat','heal'); time.sleep(2); sv('bochute_',6); shot('f4')
print('=== Hautmont'); cmd('tele %d 2'%h(119,82),wait=2); meet('Hautmont',2); shot('g0'); dit('Que voulez-vous'); shot('g0b'); dit('finir son assiette'); dit('Attendre avec lui')
time.sleep(3); shot('g1'); time.sleep(2); sv('bochute_',7)
print('=== le partage'); go(184,100,112,0); meet('Carmin',0); dit('Parlons du partage'); shot('h0'); dit('Gardez tout')
shot('h1'); bye(); sv('bochute_',8); sv('borelais',11); gv(694,5); go(182,100,106,0); time.sleep(2); shot('h2')
print('ECHECS',FAIL)
