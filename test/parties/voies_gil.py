# Gil : les issues que gil.py ne joue pas (la page arrachee, le mur qui saute, la maire, le sherif, le feu, le refus, un joueur).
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


new(); cmd('sk 14 200','sk 10 300','stat 34 1','give 41 3000')
print('=== la page arrachee'); go(num('depot2'),96,90,0); time.sleep(1); meet('Moretti',0); dit('le patron du casino'); dit("pas né"); dit('Vous signez quoi'); dit('Pourquoi ne partez'); bye()
go(num('depot2'),76,138,0); time.sleep(1); meet('Lars',0); dit('Gil Moretti signe'); dit('Arracher la page'); shot('vg0'); bye(); sv('bogilsig',2)
go(num('depot2'),96,90,0); time.sleep(1); meet('Moretti',0); dit('Plus rien ne vous'); bye(); time.sleep(2); sv('bogilmor',4)
print('=== le mur saute'); cmd('sets boamigil 1','sk 11 0','sk 9 0','heal'); go(num('collec'),100,95,0); time.sleep(3); cmd('endcombat'); mate(G); dit('Chercher le mur'); dit('Débrancher le fil'); shot('vg1'); sv('bogilbru',1); bye(); sv('boamigil',2); cmd('endcombat')
def fin(k):
    cmd('days 2','sets bogilken 1','sets bogilkeb 1',wait=2); mate(G); dit("C'est réglé"); shot('vg%d_fin'%k); dit('signer, maintenant'); dit('beaucoup plus belle'); bye(); sv('boamigil',4)
print('=== la maire'); go(num('depot2'),96,90,0); time.sleep(1); m=[p for p in folk(0) if 'maire' in p[0].lower() or 'Darkwater' in p[0]]; print(m); meet(m[0][0] if m else 'Darkwater',0); dit('Le registre de Gizmo'); shot('vg3'); dit('Mille dollars'); shot('vg3b'); bye(); sv('bogilreg',3); fin(3)
print('=== le sherif'); cmd('sets boamigil 2','sets bogilreg 0'); go(num('depot2'),76,138,0); time.sleep(1); meet('Lars',0); dit('pour votre collection'); shot('vg2'); dit('Barrez'); shot('vg2b'); bye(); sv('bogilreg',2); fin(2)
print('=== le feu'); cmd('sets boamigil 2','sets bogilreg 0'); mate(G); dit('fait du registre'); dit('On le br'); shot('vg4'); bye(); sv('bogilreg',4); fin(4)
print('=== le refus'); cmd('days 2',wait=2); mate(G); dit('votre col droit'); dit('mais pas comme'); shot('vg_non'); bye(); sv('boromgil',9)
print('=== un joueur'); cmd('sets boromgil 0','stat 34 0','days 2',wait=2); mate(G); check('votre col droit' not in opts(),'pas de romance avec un joueur'); bye()
print('ECHECS',FAIL)
