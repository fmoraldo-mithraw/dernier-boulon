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
    for t in range(7):      # apres un combat, la carte ne fait ses comptes qu'une fois le combat referme
        n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:])
        if m and int(m[-1])==v or k not in('boagents','bovoleur','bohuitem','bofouill'): break
        key('space'); time.sleep(2); cmd('endcombat','heal'); time.sleep(4)
    check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else log()[n:][-80:]))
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
    key('Return'); time.sleep(1); cmd('endcombat','heal'); time.sleep(8)
def bande(texte):      # la bande parle la premiere
    for _ in range(14):
        if '[REPLY]' in log(): show(); OPEN[0]=1
        if texte in opts(): return True
        time.sleep(1)
    return False
# L'amitie d'Iris (sa mere, l'arbre, la bande), puis la romance.
new(); cmd('sk 14 280','stat 4 9','stat 3 9','give 41 3000','setg 680 3','setg 684 2','setg 685 1','setg 688 2','sets bovuaugu 1','sets bopuisou 1','sets bostaoff 1')
print('=== Iris rejoint'); go(174,64,100,2); meet('Iris',2); pick('êtes morte'); pick("tombée dans l'escalier"); dit("C'est bien pour ça que personne",'elle part'); bye(); gv(688,3)
print('=== elle se confie'); go(173,100,104,0); iris(); shot('i0'); dit('Vous êtes ailleurs'); shot('i1'); dit('rayée du registre'); dit('Je la poserai'); bye(); sv('boamiris',1); gv(87,1)
print('=== Auguste'); go(174,86,92,1); meet('Auguste',1); dit('tampon officiel'); shot('i2'); dit('un autre escalier'); shot('i2b'); dit('Elle est derrière moi'); shot('i3'); dit('Bonne-Entente...'); shot('i4'); dit('Je vais'); bye(); sv('boamiris',2)
print('=== Moise'); go(175,100,104,0); meet('Moïse',0); dit('trois semaines avant'); shot('i5'); dit('Qu\'est-ce qu\'elle'); shot('i6'); dit('Merci'); bye(); sv('boamiris',3)
print('=== la bande'); go(187,117,81,0); cmd('tele %d 0'%h(117,81),wait=1.5); usex(117,77,0,S+633); shot('i7'); dit('micro de l'); shot('i8'); dit('Copier'); dit('Prendre la bande'); OPEN[0]=0; close(); sv('boamiris',4)
print('=== les agents'); iris(); check(pick('voix de votre mère'),'pas sous la terre'); dit('derrière moi'); bye(); go(175,104,112,0); time.sleep(3); shot('g0'); meet('Rolande',0); shot('g1'); check(pick('Iris, vous connaissez'),'Iris les connait'); shot('g2'); pick('Ne rien ajouter'); check(pick('Cette voix n'),'la menace'); shot('g3'); pick('Te battre'); OPEN[0]=0; cmd('stat 7 900','heal'); time.sleep(3); shot('g4'); wipe(254); time.sleep(2); sv('boagents',3); shot('g5'); cmd('heal')
print('=== elle ecoute'); iris(); dit("J'ai retrouvé la voix"); shot('i9'); dit('Attendre'); shot('i10'); dit('La même personne'); shot('i11'); dit('Une amitié'); bye(); sv('boamiris',5); gv(87,1); cmd('sets boirifin 1')
iris(); check('parle le premier' not in opts(),'pas de romance le jour meme'); bye()
print('=== romance'); cmd('days 1',wait=2); iris(); dit('que je parle'); shot('i12'); dit('Moi non plus'); shot('i13'); dit('Iris.'); bye(); sv('boromiri',1); sv('boamour_',1); gv(87,3)
nuit(); iris(); dit('neuf heures'); shot('i14'); dit('Bonne nuit, Iris'); time.sleep(2); shot('i15'); dit('Comme vous voudrez'); bye(); sv('boromiri',2)
nuit(); iris(); dit('Bonne nuit, Iris'); shot('i16'); bye()
print('=== Auguste a recu une ligne'); cmd('sets boparent 1'); go(174,86,92,1); meet('Auguste',1); pick('des nouvelles d'); shot('i17'); bye()
print('ECHECS',FAIL)
