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
# L'amitie de Blandine (le coeur, la montre, la pompe, l'operation), puis la romance.
new(); cmd('sk 7 130','give 41 3000','give 38 2','give 40 5')
print('=== elle vient'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); dit('deux'); dit('souvent nécessaire'); pick('Alors, courez'); bye()
sv('boblandi',4); cmd('sets boblavra 1','sk 7 40')
print('=== trois secondes'); go(186,112,92,0); mate(131); shot('b0'); dit('encore arrêtée'); shot('b1'); dit('Il faut vous soigner'); shot('b2'); dit('pas un coeur que je suis'); bye(); sv('boamibla',1); gv(178,1)
print('=== Solene'); go(174,115,69,0); time.sleep(2); close(); OPEN[0]=0; meet('Solène',0); dit('oublie de battre'); shot('b3'); dit('ne se trompe jamais'); bye(); sv('boamibla',2)
print('=== la montre'); go(183,126,84,0); meet('Monsieur 44',0); dit("Vous auriez l'heure"); shot('b4'); dit('Pour vivre'); shot('b5'); dit('Je le lui dirai'); bye(); sv('boamibla',3)
print('=== la pompe'); meet('Hubert',0); dit('brancher une montre'); shot('b6'); dit('En voilà une'); shot('b7'); bye(); sv('boamibla',4); cmd('days 1',wait=2); meet('Hubert',0); dit('Mon régulateur'); shot('b8'); dit("donner l'heure"); bye(); time.sleep(2); shot('g0'); meet('Aristide',0); shot('g1'); dit("dont le coeur s'arrête"); shot('g2'); pick('Vous parlez'); dit('Je repars avec'); shot('g3'); pick('Te battre'); OPEN[0]=0; cmd('stat 7 900','heal'); time.sleep(4); shot('g4'); key('space'); time.sleep(4); shot('g5'); wipe(256); time.sleep(2); sv('bovoleur',3); cmd('heal'); print('coeur',[l for l in log().split(chr(10)) if 'bocoeurs' in l][-1:]); cmd('gets bocoeurs'); meet('Hubert',0); dit('Voilà la montre'); shot('b8b'); bye(); sv('boamibla',5)
print('=== operation'); go(174,115,69,0); time.sleep(2); close(); OPEN[0]=0; meet('Solène',0); dit('Vous pouvez l'); shot('b9'); dit('Poser trois stimpaks'); shot('b9b'); dit('une décharge'); time.sleep(2); shot('b10'); dit('rendre ses chaussures'); bye(); sv('boamibla',6)
mate(131); dit('là-dedans'); shot('b11'); dit("Je n'en connais qu'une"); shot('b12'); dit('Vos lacets'); bye(); sv('boamibla',7); gv(178,1); cmd('sets boblaquf 1'); gv(372,5)
print('=== romance'); cmd('days 1',wait=2); mate(131); dit('aucune question'); shot('b13'); dit('la même chose'); shot('b14'); dit('Attendons'); bye(); sv('borombla',1); sv('boamour_',3); gv(372,6)
go(182,100,118,0); nuit(); mate(131); dit('vos chaussures'); shot('b15'); dit('Alors restez'); time.sleep(2); shot('b16'); dit('Bonjour, Blandine'); bye(); sv('borombla',2)
go(183,126,84,0); meet('Monsieur 44',0); shot('b17'); bye()
print('ECHECS',FAIL)
