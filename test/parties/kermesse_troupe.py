import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# La Kermesse, de leur cote : la chanson, les quarts donnes, une place dans la troupe, et la ville choisie ; puis le temps qui passe quand on ne fait rien.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def said(w,n): return w in log()[n:]
def who(w,e=0): return [p for p in folk(e) if w in p[0]]
def alive(w,e=0): return [p for p in who(w,e) if not p[3]]
def kill(w,e=0,most=9):
    for _ in range(most):
        l=alive(w,e)
        if not l: break
        cmd('kill %d %d'%(h(l[0][1],l[0][2]),e),wait=.6)
    cmd('endcombat','heal'); time.sleep(1)
S=33554432
new(); cmd(*['sk %d 280'%k for k in (4,5,6,8,11,12,13,14,15,16)]); cmd('stat 6 10','give 41 6000')

print('=== le Relais'); n=len(log()); go(184,60,122,0); check(said('GAGNE',n),'les gardes du Relais'); gv(446,1); shot('t1')
go(186,70,116,0); b=len(alive('Fid')); meet('Trompette',0); pick('répétez'); pick('laisse jouer'); shot('t2'); pick("T'asseoir"); shot('t3'); bye(); time.sleep(3); check(len(alive('Fid'))==b-3,'il en manque trois (%d, %d)'%(b,len(alive('Fid')))); shot('t4')
cmd('give 610 3'); time.sleep(3); gv(446,2); go(190,56,118,0); meet('Loyal',0); cmd('sets bokerjeu 2'); bye(); cmd('sets bokerjeu 2'); meet('Loyal',0); pick('gagné deux fois'); pick('place dans la troupe'); shot('t5'); pick('Dernier Boulon'); shot('t6'); bye(); gv(446,3)
cmd('days 1'); go(178,66,112,0); cmd('days 7'); n=len(log()); go(173,66,110,0); check(said('collée sur la porte de Basile',n),'la ville choisie'); shot('t7'); cmd('tele %d 0'%h(98,112),wait=2); shot('t8'); meet('Suzon',0); check('pile' in log()[-1200:],'Suzon recule'); bye()
print('=== si on ne fait rien'); new(); go(178,66,112,0); gv(446,1); cmd('days 1'); go(177,62,106,0); cmd('days 18'); n=len(log()); go(179,104,120,0); check(said('ne sont pas des guirlandes',n),'les Rivets ont ete servis'); shot('t9')
print("ECHECS",FAIL)
