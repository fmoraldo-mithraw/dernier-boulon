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
# Les contrats de Monsieur Loyal : on le trompe chaque fois que c'est possible.
def loyal(): go(190,110,116,0); meet('Loyal',0)
def lit(t): n=len(log()); return t
new(); cmd('give 41 5000','sets bokermes 4','sets boaffa__ 2','sets boaffb__ 2','sets boaffc__ 2','sets boaffd__ 3','sets bokerlot 1','sk 14 5')
print('=== la liste'); loyal(); shot('l0'); dit('Vous avez du travail'); shot('l1'); dit('premier nom'); shot('l2'); dit("J'y vais"); bye(); sv('bokpipo_',1); gv(201,1)
print('=== Pipo'); go(183,122,92,0); meet('Pipo',0); dit("m'envoie"); shot('p0'); dit('Il veut une preuve'); shot('p1'); dit('Regarder ailleurs'); shot('p2'); dit('Bonne route'); bye(); sv('bokpipo_',3); time.sleep(3); key('i'); time.sleep(1.5); shot('p3'); key('Escape')
print('=== un jet rate'); loyal(); dit('Reparlons'); dit("prendre l'air fatigu"); shot('r0'); check('Compétence testée' in log() and 'chance : 16%' in log(),'la competence et le minimum'); dit('Il dormait'); dit('Reparlons'); check("air fatigu" not in opts(),'pas deux fois le meme jour'); dit('son couteau'); shot('r1'); bye(); sv('bokpipo_',5)
print('=== Blaise'); loyal(); dit('Reparlons'); dit('deuxième nom'); shot('b0'); dit("J'y vais"); bye(); go(179,117,106,0); meet('Blaise',0); dit('quelqu\'un qui brille'); shot('b1'); dit('Avec un crochet'); shot('b2'); dit('Mettez une'); bye(); sv('bokblais',3); time.sleep(3); cmd('sk 12 130'); loyal(); dit('Reparlons'); dit("s'évapore"); shot('b3'); bye(); sv('bokblais',5)
print('=== Suzon'); loyal(); dit('Reparlons'); dit('troisième nom'); shot('s0'); dit("J'y vais"); bye(); go(173,64,110,0); meet('Suzon',0); dit('veut vous revoir'); shot('s1'); dit("Il l'a oublié"); shot('s2'); dit('Bonne route'); bye(); sv('boksuzon',3); loyal(); dit('Reparlons'); dit('Faire tourner'); shot('s3'); bye(); sv('boksuzon',5)
print('=== Malor'); loyal(); dit('Reparlons'); dit('dernier nom'); shot('m0'); dit("J'y vais"); bye(); cmd('sk 14 130'); go(180,100,112,0); meet('Malor',0); dit("m'envoie"); shot('m1'); dit("une heure d'avance"); shot('m2'); dit('Ouvrir la cage'); bye(); sv('bokmalor',3); loyal(); dit('Reparlons'); dit('Malor a couru'); shot('m3'); pick('Il courait'); dit('Reparlons'); dit('liste est finie'); shot('f0'); check('Je sais compter' in log()[-3000:],'il sait'); bye(); sv('bokcontr',2); gv(201,2); key('p'); time.sleep(2); shot('f1'); key('Escape')
print('ECHECS',FAIL)
