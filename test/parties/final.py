import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# La fin : la lettre, le quatrieme bouton, les cinq niveaux, le Destinataire, la decision, les villages.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def seen(w,n): return w in log()[n:]
def up(x,y,e): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)      # le combat se clot quand on passe son tour ; sinon les minuteries dorment
    key('Return'); time.sleep(1)
S=33554432
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
cmd('setg 685 12','sets boacces_ 2'); go(175,100,112,0); cmd('days 9'); n=len(log()); go(177,102,102,0); check(seen('BIEN RECU',n),'la lettre'); shot('lettre')
go(174,104,88,0); cmd('tele %d 1'%h(90,109)); meet('Auguste',1); shot('aug1'); pick('Le si'); shot('aug2'); check('Berthe' in log()[-1800:],'le colis de Berthe'); pick('paquet de Berthe'); bye()
print('=== les dortoirs'); n=len(log()); usex(95,69,0,S+421); shot('bouton'); pick('Le quatri'); shot('bouton2'); pick('Appuyer'); time.sleep(5); OPEN[0]=0; p=at(); print(p); check(p[0]==188 and p[1]==0,'le quatrieme bouton mene au niveau 4'); shot('n4a'); cmd('stat 7 900','heal'); print('goules',len(team(241,0)))
usex(133,94,0,S+38); check(seen('chef de dortoir',n),'il faut la cle'); cmd('heal'); wipe(241,0); time.sleep(4); usex(80,95,0,S+604); shot('n4b'); bye()
up(100,82,0); shot('n4c'); up(90,118,0); shot('n4d'); up(130,97,0); usex(133,94,0,S+38,wait=5); time.sleep(3); p=at(); print(p); check(p[1]==1,'niveau 5'); shot('n5a')
cmd('heal'); wipe(241,1); time.sleep(4); usex(132,82,1,S+806); shot('n5b'); pick('porte ton nom'); shot('n5c'); bye(); up(100,112,1); shot('n5d'); usex(131,98,1,S+38,wait=5); time.sleep(3); p=at(); print(p); check(p[1]==2,'niveau 6'); shot('n6a')
cmd('heal'); wipe(241,2); time.sleep(4); up(95,105,2); shot('n6b'); up(72,90,2); shot('n6c')
from re import findall
n=len(log()); usex(64,86,2,S+38,wait=6); time.sleep(4); p=at(); print(p); check(p[0]==189 and p[1]==0,'niveau 7'); shot('n7a')
meet('Toi',0); shot('n7b'); pick('Passer sans'); bye(); up(85,97,0); shot('n7c'); meet('Basile',0); shot('n7d'); pick('Ne pas r'); shot('n7e'); bye(); up(121,86,0); shot('n7f'); usex(123,83,0,S+38,wait=5); time.sleep(3); p=at(); print(p); check(p[1]==1,'niveau 8'); shot('n8a')
print('=== le Destinataire'); usex(100,73,1,S+632); shot('n8b'); bye(); meet('Destinataire',1); shot('n8c'); pick('Et vous n' if False else 'Pourquoi n'); shot('n8d'); pick('Vous croyez'); pick('Qu\'est-ce que vous savez'); shot('n8e'); pick('suite'); pick('Comment allez-vous'); shot('n8f'); pick('Prenez votre temps'); pick("C'est termin"); shot('n8g'); pick('Te battre'); bye(); time.sleep(6); shot('n8h')
cmd('heal'); wipe(241,1); time.sleep(5); cmd('heal'); go(173,100,103,0); go(189,64,101,0); cmd('tele %d 1'%h(100,100),wait=2); shot('n8i')
usex(100,73,1,S+632); shot('fin1'); pick('Prendre le micro'); shot('fin2'); pick("C'est moi"); shot('fin3'); pick('premier voyant'); shot('fin4'); pick('Bonne-Entente'); shot('fin5'); pick('Vis-'); pick('Providence'); shot('fin6'); pick('Et toi'); shot('fin7'); pick('Reprendre la route'); bye(); gv(90,2)
n=len(log()); go(173,100,103,0); shot('mort1'); check(seen('pas un bruit',n),'Dernier Boulon ne nous croyait pas'); print('vivants',[p for p in folk(0) if not p[3] and not p[4]][:4])
n=len(log()); go(177,102,102,0); shot('mort2'); check(seen('Manna' if False else 'habits du dimanche',n),'Providence non plus')
print("ECHECS",FAIL)
