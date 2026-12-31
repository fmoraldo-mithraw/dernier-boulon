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
def attend(n,sec=40):      # quelqu'un parle de lui-meme
    for _ in range(sec):
        if '[REPLY]' in log()[n:]: time.sleep(1); OPEN[0]=1; show(); return True
        time.sleep(1)
    return False
# en plein combat, ni conversation ni terminal : passer son tour, puis recommencer
_usex,_meet=usex,meet
def again(f,*a,**k):
    for t in range(5):
        n=len(log()); f(*a,**k)
        if '[REPLY]' in log()[n:] or '[MSG]' in log()[n:] and 'pas utilisable' not in log()[n:] and f is _usex and a[3] in (33554432+161,33554432+421): return
        cmd('endcombat','heal'); time.sleep(1)
def usex(*a,**k): again(_usex,*a,**k)
def meet(*a,**k): again(_meet,*a,**k)
def lift(x,y,e,text,wait=5):      # l'ascenseur : on clique, on choisit
    usex(x,y,e,S+1293); shot('l%d%d'%(x,e)); r=pick(text); time.sleep(wait); OPEN[0]=0; return r
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
cmd('setg 685 12','sets boacces_ 2'); go(175,100,112,0); cmd('days 9'); time.sleep(4); n=0; go(177,102,102,0); check(seen('enveloppe noire',n),'la lettre'); shot('lettre')
go(174,104,88,0); cmd('tele %d 1'%h(90,109)); meet('Auguste',1); shot('aug1'); pick('Le si'); shot('aug2'); check('Berthe' in log()[-1800:],'le colis de Berthe'); pick('paquet de Berthe'); bye()
print('=== les dortoirs'); n=len(log()); usex(95,69,0,S+421); shot('bouton'); pick('Le quatri'); shot('bouton2'); pick('Appuyer'); time.sleep(5); OPEN[0]=0; p=at(); print(p); check(p[0]==188 and p[1]==0,'le quatrieme bouton mene au niveau 4'); shot('n4a'); cmd('stat 7 900','heal'); print('goules',len(team(241,0)))
cmd('heal'); wipe(241,0); time.sleep(3); check(seen('chef de dortoir s',n),'le chef avait la cle'); cmd('sets bofonda_ 0'); usex(95,114,0,S+1293); shot('l4'); pick('Niveau 5'); check('CHEF DE DORTOIR' in log()[-1500:],'il faut la cle'); shot('l4b'); bye(); time.sleep(3); check(not options()[0] or 'cabine est' not in log()[-300:],'le panneau ne se rouvre pas'); cmd('sets bofonda_ 1')
usex(74,124,0,S+803); shot('t1'); pick('Pourquoi'); shot('t1b'); pick('Revenir'); pick('derni'); bye(); usex(69,111,0,S+814); shot('t2'); pick('eau'); pick('Revenir'); pick('decin' if False else 'decin') or pick('du m'); bye()
for i,(x,y) in enumerate(((90,110),(75,95),(107,95),(107,130),(75,130))): up(x,y,0); shot('n4_%d'%i)
lift(95,114,0,'Niveau 5'); p=at(); print(p); check(p[1]==1,'niveau 5'); shot('n5a'); cmd('heal'); wipe(241,1); wipe(242,1); time.sleep(3)
usex(82,100,1,S+632); shot('t3'); pick('Incident'); shot('t3b'); pick('Revenir'); pick('Consignes'); bye()
for i,(x,y) in enumerate(((100,82),(130,82),(108,115),(80,130))): up(x,y,1); shot('n5_%d'%i)
usex(77,72,1,S+1293); pick('Niveau 6'); check('RESTITUER' in log()[-1500:],'il faut un rapport'); bye(); usex(141,80,1,S+805); shot('t4'); pick('porte ton nom'); shot('t4b'); bye()
lift(77,72,1,'Niveau 6'); p=at(); print(p); check(p[0]==194,'niveau 6'); shot('n6a'); cmd('heal'); wipe(241,0); time.sleep(3); usex(109,76,0,S+815); shot('t5'); pick('Cuve'); shot('t5b'); pick('Revenir'); bye(); usex(132,76,0,S+633); shot('t6'); pick('suite'); bye()
n=len(log()); up(106,99,0); attend(n); pick('je viens voter'); pick('Paul Vernier'); pick('Contre'); shot('n6b'); pick('machine'); bye(); usex(75,100,0,S+1293); pick('Niveau 7'); time.sleep(5); OPEN[0]=0; p=at(); print(p); check(p[0]==189 and p[1]==0,'niveau 7'); shot('n7a')
meet('Toi',0); shot('n7b'); pick('Passer sans'); bye(); usex(71,112,0,S+632); shot('t7'); pick('Consignes'); shot('t7b'); pick('Revenir'); pick('Distribution'); bye(); up(97,112,0); shot('n7c'); up(104,100,0); shot('n7g'); meet('Basile',0); shot('n7d'); pick('Ne pas r'); shot('n7e'); bye()
lift(77,72,0,'Niveau 8'); p=at(); print(p); check(p[1]==1,'niveau 8'); shot('n8a'); cmd('heal'); print('goules du 8',len(team(241,1)))
usex(85,95,1,S+805); shot('t8'); pick('2077'); shot('t8b'); pick('Revenir'); pick('2096'); shot('t8c'); bye()
for i,(x,y) in enumerate(((65,95),(85,112),(110,90),(115,115),(128,131))): up(x,y,1); shot('n8_%d'%i)
print('=== le Destinataire'); usex(127,133,1,S+632); shot('n8b'); bye(); meet('Directeur',1); shot('n8c'); pick('Et vous n' if False else 'Pourquoi n'); shot('n8d'); pick('Il suffisait'); pick('Noter'); pick('Qu\'est-ce que vous savez'); shot('n8e'); pick('suite'); pick('Comment allez-vous'); shot('n8f'); pick('Prenez votre temps'); pick("C'est termin"); shot('n8g'); cmd('sets botouret 1','xp 120000','stat 2 10','heal'); pick('Te battre'); bye(); time.sleep(1.5); cmd('heal'); shot('n8h')
cmd('heal','endcombat'); time.sleep(1); wipe(241,1); wipe(242,1); cmd('endcombat'); time.sleep(5); cmd('heal','endcombat'); time.sleep(1); go(173,100,103,0); go(189,77,75,0); cmd('tele %d 1'%h(122,122),wait=2); shot('n8i')
usex(127,133,1,S+632); shot('fin1'); pick('Prendre le micro'); shot('fin2'); pick("C'est moi"); shot('fin3'); pick('premier voyant'); shot('fin4'); pick('Bonne-Entente'); shot('fin5'); pick('Vis-'); pick('Providence'); shot('fin6'); pick('Et toi'); shot('fin7'); pick('Reprendre la route'); bye(); gv(90,2)
n=len(log()); go(173,100,103,0); shot('mort1'); check(seen('pas un bruit',n),'Dernier Boulon ne nous croyait pas'); print('vivants',[p for p in folk(0) if not p[3] and not p[4]][:4])
n=len(log()); go(177,102,102,0); shot('mort2'); check(seen('Manna' if False else 'habits du dimanche',n),'Providence non plus')
print("ECHECS",FAIL)
