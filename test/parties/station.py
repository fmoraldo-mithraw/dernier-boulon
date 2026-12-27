import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# La station sous Bonne-Entente : trappe, gaz, machine, puits, galerie, souche, remede, retour.
import re
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else None
S=33554432
new(); cmd('days 3'); cmd('stat 7 400') if False else None
go(175,106,116,0); shot('trappe'); usex(106,111,0,S+197); check('verrouill' in log(),'trappe fermee'); check(at()[0]==175,'on reste en haut')
cmd('sets bosouche 1'); usex(106,111,0,S+197); time.sleep(1); usex(106,111,0,S+197); time.sleep(5); p=at(); print(p); check(p and p[0]==187,'on descend'); shot('entree')
cmd('tele %d 0'%h(117,81),wait=1.5); shot('machine'); usex(117,78,0,S+632); shot('machine2'); pick('ambiance'); pick('noms du registre'); pick('coute'); OPEN[0]=0
usex(117,78,0,S+632); pick('Taper 1'); shot('machine3'); pick('Laisser la'); OPEN[0]=0
cmd('tele %d 0'%h(101,96),wait=1.5); shot('couloir'); n=len(log()); usex(101,91,0,S+18,wait=2); check('gaz' in log()[n:],'le gaz'); shot('cuves'); cmd('heal')
cmd('tele %d 0'%h(82,86),wait=1.5); shot('dortoir'); usex(79,85,0,S+604); shot('cahier'); bye()
cmd('tele %d 0'%h(86,111),wait=1.5); shot('puits'); usex(84,112,0,S+584,wait=4); p=at(); print(p); check(p and p[1]==1,'galerie'); shot('galerie')
for who in ('Plante','Mante','Radsc','La M'): 
    for i in range(6): slay(who,1,tries=1)
time.sleep(3); cmd('tele %d 1'%h(103,121),wait=2); shot('souche'); usex(103,118,1,S+888); check('mord un peu' in log(),'souche'); shot('souche2')
print("ECHECS",FAIL)
