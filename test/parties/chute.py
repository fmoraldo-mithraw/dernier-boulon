import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le bunker tombe (brahmine malade) : plus aucun vivant de la Confrerie dedans, Durance et son scribe au poste avance.
import re
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def alive(e):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [m for m in re.findall(r'\] (.+?) tile \d+ \((\d+),(\d+)\) dead 0 hidden 0 team (\d+)',log()[n:]) if m[0]!='Narg']
new(); go(175 if False else 182,107,117,0)
n=len(log()); meet('hien',0); shot('chien'); OPEN[0]=0
cmd('days 3'); cmd('sets boepreuv 4'); go(182,101,112,0); print('avant',len(alive(1)),len(alive(2)))
cmd('sets borelais 6',wait=6)   # le joueur est en haut pendant que ca arrive
for tour in ('pendant la visite','apres un retour'):
    for e,y in ((1,88),(2,83)):
        cmd('tele %d %d'%(h(101,y+4),e),wait=3); l=alive(e); print(e,l); check(not l,'niveau %d vide de vivants, %s'%(e,tour)); shot('chute%d'%e)
    go(182,101,112,0); time.sleep(2); l=[p for p in alive(0) if p[3] in('233','237') and 'oute' not in p[0]]; print(0,l); check(not l,'surface, %s'%tour); shot('chute0')
go(181 if False else 185,103,106,0)
n=len(log()); a=alive(0); print(a)
check(any('Durance' in p[0] or 'Paladin' in p[0] for p in a),'au poste avance'); shot('poste')
for who in ('Durance','odule'): meet(who,0); shot('poste_'+who[:3]); leave(); OPEN[0]=0
print("ECHECS",FAIL)
