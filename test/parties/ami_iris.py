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
# L'amitie d'Iris (sa mere, l'arbre, la bande), puis la romance.
new(); cmd('sk 14 280','stat 4 9','stat 3 9','give 41 3000','setg 680 3','setg 684 2','setg 685 1','setg 688 2','sets bovuaugu 1','sets bopuisou 1','sets bostaoff 1')
print('=== Iris rejoint'); go(174,64,100,2); meet('Iris',2); pick('êtes morte'); pick("tombée dans l'escalier"); dit("C'est bien pour ça que personne",'elle part'); bye(); gv(688,3)
print('=== elle se confie'); go(173,100,104,0); iris(); shot('i0'); dit('Vous êtes ailleurs'); shot('i1'); dit('rayée du registre'); dit('Je la poserai'); bye(); sv('boamiris',1); gv(87,1)
print('=== Auguste'); go(174,86,92,1); meet('Auguste',1); dit('tampon officiel'); shot('i2'); dit('un autre escalier'); shot('i3'); dit('Bonne-Entente...'); shot('i4'); dit('Je vais'); bye(); sv('boamiris',2)
print('=== Moise'); go(175,100,104,0); meet('Moïse',0); dit('trois semaines avant'); shot('i5'); dit('Qu\'est-ce qu\'elle'); shot('i6'); dit('Merci'); bye(); sv('boamiris',3)
print('=== la bande'); go(187,117,81,0); cmd('tele %d 0'%h(117,81),wait=1.5); usex(117,77,0,S+633); shot('i7'); dit('micro de l'); shot('i8'); dit('Copier'); dit('Prendre la bande'); OPEN[0]=0; close(); sv('boamiris',4)
print('=== elle ecoute'); iris(); dit("J'ai retrouvé la voix"); shot('i9'); dit('Attendre'); shot('i10'); dit('La même personne'); shot('i11'); dit('Une amitié'); bye(); sv('boamiris',5); gv(87,2)
iris(); check('parle le premier' not in opts(),'pas de romance le jour meme'); bye()
print('=== romance'); cmd('days 1',wait=2); iris(); dit('que je parle'); shot('i12'); dit('Moi non plus'); shot('i13'); dit('Iris.'); bye(); sv('boromiri',1); sv('boamour_',1); gv(87,3)
nuit(); go(173,100,104,0); iris(); dit('neuf heures'); shot('i14'); dit('Bonne nuit, Iris'); time.sleep(2); shot('i15'); dit('Comme vous voudrez'); bye(); sv('boromiri',2)
nuit(); iris(); dit('Bonne nuit, Iris'); shot('i16'); bye()
print('=== Auguste a recu une ligne'); cmd('sets boparent 1'); go(174,86,92,1); meet('Auguste',1); pick('des nouvelles d'); shot('i17'); bye()
print('ECHECS',FAIL)
