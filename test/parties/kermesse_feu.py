import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# La Kermesse, par la force : les chasseurs, la fanfare, le stand arrache, les hommes de Prudence, le bouquet final.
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

print('=== Providence'); n=len(log()); go(177,62,106,0); check(said('Bientôt chez vous',n),'les chapeaux en papier'); gv(446,1); shot('f1')
print('=== les chasseurs'); go(183,120,98,0); meet('Homme qui rit',0) if False else shot('f2'); kill('Homme qui rit'); shot('f3'); meet('Pipo',0); pick('De qui') if False else pick('Vous vous cachez'); pick('Quelle troupe'); pick('Et où est-ce'); pick('Donnez-le-moi'); shot('f4'); pick('Prendre le papier'); shot('f5'); bye()
print('=== Suzon, volee'); go(173,66,110,0); meet('Suzon',0); pick('Asseyez-vous'); pick("Je n'ai pas besoin"); pick('Donnez-moi'); shot('f6'); bye()
print('=== le stand'); go(176,58,110,0); usex(60,114,0,S+642); pick("d'un coup sec"); shot('f7'); bye(); cmd('heal'); usex(60,114,0,S+642); check('que la planche' in log()[-1200:],'le stand est vide'); bye()
cmd('porte 0 348','heal','hp'); print('=== la fanfare'); go(186,70,116,0); meet('Trompette',0); pick('ranger ce tambour'); shot('f8'); pick('Te battre'); OPEN[0]=0; time.sleep(2.5); shot('f9'); l=who('Trompette'); kill('Musicien'); kill('Trompette'); shot('f10'); cmd('endcombat','heal'); time.sleep(1); cmd('give 610 1'); time.sleep(3); gv(446,2)
print('=== Prudence'); go(178,90,106,0); meet('Prudence',0); pick('cinquante dollars.'); bye(); meet('Prudence',0); pick('entendu parler de la Kermesse'); shot('f11'); pick('quatre cents dollars.'); shot('f12'); bye()
print('=== le camp'); go(190,56,118,0); check(len(alive('Imprévu'))==4,'les quatre de Prudence'); shot('f13'); meet('Loyal',0); bye()
usex(76,121,0,S+396); shot('f14'); pick('Rallonger'); shot('f15'); bye(); cmd('tele %d 0'%h(48,114),wait=1); n=len(log()); time.sleep(24); shot('f16'); check(said('très beau bouquet',n),'le bouquet'); gv(446,5); check(len(alive('Forain'))==0,'la troupe est morte'); cmd('tele %d 0'%h(98,108),wait=2); shot('f17'); shot('f18')
usex(76,121,0,S+396); check('des confettis' in log()[-1200:],'il ne reste que des confettis'); bye(); go(183,122,92,0); meet('Pipo',0); shot('f19'); bye(); go(178,90,106,0); meet('Prudence',0); pick("j'ai trouvé un badge"); shot('f20'); pick('Gardez-les'); bye()
print("ECHECS",FAIL)
