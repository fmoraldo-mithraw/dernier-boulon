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
#MILIEU
print('=== le gouteur'); go(182,121,110,1); meet('Lambert',1); dit('vous attend en haut'); shot('a1'); check(len(opts().split('|'))>=4,'ses choix'); dit('la bile'); 
if 'Restez' not in log()[-900:]: bye(); cmd('days 1',wait=2); go(182,121,110,1); meet('Lambert',1); dit('vous attend en haut'); dit('la bile')
shot('a2'); bye(); sv('bochute_',2)
print('=== trois jours'); go(173,60,104,0); cmd('days 4',wait=3); time.sleep(4); sv('bochute_',3); n=len(log()); go(182,100,104,0); time.sleep(2); check('ne répond plus' in log()[n:],'le bunker est ferme'); shot('b0'); cmd('tele %d 1'%h(100,92),wait=2); time.sleep(2); shot('b1'); print('niveau 1',[(p[0],p[3]) for p in who('',1)]); cmd('tele %d 2'%h(104,92),wait=2); time.sleep(2); shot('b2'); print('niveau 2',[(p[0],p[3]) for p in who('',2)])
print('=== l'+chr(39)+'enquete'); go(182,80,92,1); meet('Guibert',1); shot('c0'); dit('botulisme')
if 'trente ans' not in log()[-900:].lower(): bye(); cmd('days 1',wait=2); go(182,80,92,1); meet('Guibert',1); dit('botulisme')
shot('c1'); bye(); sv('bochute_',4)
print('=== les sabotages'); go(182,97,101,0); meet('Gontran',0); shot('d0'); dit("Lui demander l'heure"); shot('d1'); bye(); sv('bosabtou',1)
go(182,121,94,1); n=len(log()); cmd('skill %d 1 9'%h(121,91),wait=3); print(log()[n:][-400:]); shot('d2'); sv('bosabarm',1)
go(182,105,108,2); n=len(log()); cmd('skill %d 2 12'%h(105,106),wait=3); print(log()[n:][-400:]); shot('d3'); sv('bosabrad',1)
print('=== le depart'); go(184,100,112,0); meet('Carmin',0); shot('e0'); dit("C'est le moment"); shot('e1'); dit('trois cases sont coch'); shot('e2'); bye(); sv('bochute_',5); go(182,58,113,0); time.sleep(4); shot('f0'); check(len(alive('assaut'))==6,'six Coupe-Route'); 
for w in ('Garde du bunker','Guibert','Berthe','Colin'): tue(w,1)
cmd('tele %d 1'%h(90,110),wait=2); time.sleep(3); shot('f2'); check(len(alive('assaut',1))>=1,'ils descendent avec moi')
for w in ('Garde du bunker','Guibert','Berthe','Colin'): tue(w,1)
for k in range(3): key('space'); time.sleep(1)
key('Return'); time.sleep(1); cmd('endcombat','heal'); tue('Garde du bunker',2); cmd('tele %d 2'%h(90,110),wait=2); time.sleep(4); shot('f3'); check(len(alive('Collines',2))==0,'personne ne vient')
for w in ('Garde du bunker','Collines'): tue(w,2)
for k in range(3): key('space'); time.sleep(1)
key('Return'); time.sleep(2); cmd('endcombat','heal'); time.sleep(2); sv('bochute_',6); shot('f4')
print('=== Hautmont'); cmd('tele %d 2'%h(119,82),wait=2); meet('Hautmont',2); shot('g0'); dit('Prenez vos archives'); dit('Tenir la porte')
time.sleep(3); shot('g1'); time.sleep(2); sv('bochute_',7)
print('=== le partage'); go(184,100,112,0); meet('Carmin',0); dit('Parlons du partage'); shot('h0'); dit('Comptez vos hommes'); dit('Et la suite')
shot('h1'); bye(); sv('bochute_',8); sv('borelais',6); gv(694,5); go(182,100,106,0); time.sleep(2); shot('h2')
print('ECHECS',FAIL)
