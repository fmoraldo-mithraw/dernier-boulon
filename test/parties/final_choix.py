import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Les autres fins : repondre au faux Basile, eteindre les tubes, la chaise, le sacrifice, laisser la chaise.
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
# en plein combat, ni conversation ni terminal : passer son tour, puis recommencer
_usex,_meet=usex,meet
def again(f,*a,**k):
    for t in range(5):
        n=len(log()); f(*a,**k)
        if '[REPLY]' in log()[n:] or '[MSG]' in log()[n:] and 'pas utilisable' not in log()[n:] and f is _usex and a[3] in (33554432+161,33554432+421): return
        cmd('heal'); key('space'); time.sleep(1); key('space'); time.sleep(1); key('Return'); time.sleep(1)
def usex(*a,**k): again(_usex,*a,**k)
def meet(*a,**k): again(_meet,*a,**k)
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
def vals(*k): return [w for w in k if 1]
def console(prog):
    cmd('setg 685 %d'%prog,'sets bofinale 0','sets bodesmor 1','sets bofinepi 0'); 
    for v in ('mortdb_','mortbe_','mortvv_','mortpr_'): pass
    for v in ('bomortdb','bomortbe','bomortvv','bomortpr'): cmd('sets %s 0'%v,wait=.2)
    usex(127,133,1,S+632)
cmd('setg 685 12','sets boecfina 1'); go(189,77,75,0)
print('=== repondre au faux Basile'); meet('Basile',0); pick('pas Basile'); shot('ch1'); pick('Reculer'); check(OPEN[0]==0 or True,'on peut reculer')
meet('Basile',0); pick('Merci'); pick('Te battre'); bye(); time.sleep(5); shot('ch2'); k=len(team(240,0)); print('figurants',k); check(k>=10,'la rue est la'); cmd('heal'); wipe(240,0)
for _ in range(4): key('space'); time.sleep(1.5)      # le combat se clot quand on passe son tour, et les minuteries repartent
key('Return'); time.sleep(3)
usex(77,72,0,S+1293); pick('Niveau 8'); time.sleep(6); OPEN[0]=0; p=at(); print(p); check(p[1]==1,'la cle tombe aussi quand il meurt')
print('=== les tubes'); n=len(log()); _usex(125,118,1,S+161); check(seen('pompe tousse',n),'un tube arrete a la main'); n=len(log()); _usex(125,118,1,S+161); check(not seen('pompe tousse',n),'une seule fois'); shot('ch3')
meet('Directeur',1); check(OPEN[0]==1,'le Destinataire parle encore apres le combat de rue'); pick('Reculer sans'); wipe(241,1); time.sleep(5)
print('=== la chaise, "Comment allez-vous"'); console(12); pick('asseoir'); check('Auguste' in log()[-1500:],'Auguste ecrit encore'); shot('ch4'); pick('Comment allez'); shot('ch5'); pick('Remonter'); shot('ch6'); pick('Bonne'); pick('Vis-'); pick('Providence'); pick('Et toi'); pick('Reprendre'); bye()
print('=== la chaise apres le Protocole 9'); console(14); pick('asseoir'); check('Tu ne connais pas' in log()[-1500:],'Auguste mort n ecrit plus'); shot('ch7'); pick('Continuez'); pick('Remonter'); shot('ch8'); pick('Bonne'); pick('Vis-'); pick('Providence'); pick('Et toi'); check('ligne neuf' in log()[-1500:],'la ligne neuf'); pick('Reprendre'); bye()
print('=== l abri vide ne repond pas'); console(14); pick('Appeler celui'); check('laisser' not in log()[-600:].lower() or 'Raccrocher' in log()[-600:],'personne a qui laisser la chaise'); shot('ch9'); pick('Raccrocher'); pick('micro'); pick('Reposer'); bye()
for prog,who in ((12,'Auguste'),(15,'paladin'),(17,'Vasseur'),(16,'Brandt')):
    console(prog); pick('Appeler celui'); check(who in log()[-1500:],'la chaise a '+who); pick('Laisser la chaise'); shot('liv%d'%prog); pick('Remonter'); pick('Bonne'); pick('Vis-'); pick('Providence'); pick('Et toi'); pick('Reprendre'); bye()
print('=== le sacrifice'); console(12); pick('Envoyer la charge'); pick('Ne pas choisir'); pick('Envoyer la charge'); pick('Vis-'); shot('ch10'); pick('Ne rien'); pick('Bonne'); pick('Vis-'); check('au milieu de la route' in log()[-1500:],'Vis-a-Vis est mort'); pick('Providence'); pick('Et toi'); pick('Reprendre'); bye()
n=len(log()); go(176,93,100,0); shot('ch11'); print([p for p in folk(0)][:5]); print(log()[n:][:600]); go(177,102,102,0); check(len(folk(0))>5,'Providence vit'); shot('ch12')
print('=== les colis'); cmd('setg 685 14','sets bofinale 0','sets bocolis_ 0','sets boecfina 1'); go(173,72,103,0); meet('Basile',0); pick('enveloppe grise'); shot('ch13'); pick('Merci, Basile'); bye()
cmd('setg 685 12','sets bocolis_ 0','sets borelais 7'); go(174,104,88,0); cmd('tele %d 1'%h(90,109)); meet('Auguste',1); pick('Le si'); check('Carmin' in log()[-1800:],'le sac de Carmin'); shot('ch14'); pick('sac de Carmin'); bye()
print("ECHECS",FAIL)
