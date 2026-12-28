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
# L'amitie de Blandine (le coeur, la montre, la pompe, l'operation), puis la romance.
new(); cmd('sk 7 130','give 41 3000','give 38 2','give 40 5')
print('=== elle vient'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye()
sv('boblandi',4); cmd('sets boblavra 1','sk 7 40')
print('=== trois secondes'); go(186,112,92,0); mate(131); shot('b0'); dit('encore arrêtée'); shot('b1'); dit('Il faut vous soigner'); shot('b2'); dit('pas un coeur que je suis'); bye(); sv('boamibla',1); gv(178,1)
print('=== Solene'); go(174,115,69,0); time.sleep(2); close(); OPEN[0]=0; meet('Solène',0); dit('oublie de battre'); shot('b3'); dit('ne se trompe jamais'); bye(); sv('boamibla',2)
print('=== la montre'); go(183,126,84,0); meet('Monsieur 44',0); dit("Vous auriez l'heure"); shot('b4'); dit('Pour vivre'); shot('b5'); dit('Je le lui dirai'); bye(); sv('boamibla',3)
print('=== la pompe'); meet('Hubert',0); dit('brancher une montre'); shot('b6'); dit('En voilà une'); shot('b7'); bye(); sv('boamibla',4); cmd('days 1',wait=2); meet('Hubert',0); dit('Mon régulateur'); shot('b8'); bye(); sv('boamibla',5)
print('=== operation'); go(174,115,69,0); time.sleep(2); close(); OPEN[0]=0; meet('Solène',0); dit('Vous pouvez l'); shot('b9'); dit('Poser trois stimpaks'); time.sleep(2); shot('b10'); dit('rendre ses chaussures'); bye(); sv('boamibla',6)
mate(131); dit('là-dedans'); shot('b11'); dit("Je n'en connais qu'une"); shot('b12'); dit('Vos lacets'); bye(); sv('boamibla',7); gv(178,2); gv(372,5)
print('=== romance'); cmd('days 1',wait=2); mate(131); dit('aucune question'); shot('b13'); dit('la même chose'); shot('b14'); dit('Attendons'); bye(); sv('borombla',1); sv('boamour_',3); gv(372,6)
nuit(); mate(131); check('vos chaussures' not in opts(),'pas de nuit dans l abri'); bye(); go(173,100,104,0); mate(131); dit('vos chaussures'); shot('b15'); dit('Alors restez'); time.sleep(2); shot('b16'); dit('Bonjour, Blandine'); bye(); sv('borombla',2)
go(183,126,84,0); meet('Monsieur 44',0); shot('b17'); bye()
print('ECHECS',FAIL)
