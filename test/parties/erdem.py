# Erdem, le peintre khan (content/76) : la chaine, la peau, monsieur Holm, l'amitie, puis la romance.
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def dit(t): check(pick(t),'reponse : '+t[:50])
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else '?'))
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas',pid); FAIL.append(('compagnon',pid))
def nuit():
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return
        cmd('hours 1',wait=.5)
    check(False,'la nuit')
E,G=16777216+126,16777216+132
def open_w(p,t): pass

new(); cmd('sk 14 280','sk 9 200','stat 0 9','stat 4 9','stat 3 9','give 40 6','sets bocampba 0')
print('=== au camp, avant la fin'); go(num('campkh'),100,98,0); time.sleep(1); cmd('endcombat'); meet('Erdem',0); shot('er0'); check('Regarder ailleurs' in opts(),'il se tait'); bye()
cmd('sets bocampba 1'); go(num('boulon2'),96,104,0); go(num('campkh'),103,99,0); time.sleep(1); shot('er1'); meet('Erdem',0); dit('Pourquoi les vôtres'); dit('Et si on vous avait'); dit("honnête"); dit('peinture sur les doigts'); dit('règle difficile'); dit('cette chaîne'); shot('er2'); dit('Arracher le piquet'); dit('Venez avec moi'); dit('En route'); bye(); sv('boerdemk',4); time.sleep(3)
print('=== sa peau'); mate(E); dit('Vous avez toujours suivi'); dit('Et ils'); dit('Quand on trouvera Temur'); bye(); sv('boamierd',1); shot('er3')
cmd('sets botemuba 1'); go(num('grotte'),110,90,0); time.sleep(3); mate(E); shot('er4'); dit('Chercher la peau'); shot('er5'); dit('Brûlez-la'); dit('une liste'); bye(); sv('boamierd',2)
print('=== les noms'); cmd('sets boalertd 2','sets bosoif__ 3','sets bostatkh 3'); go(num('depot1'),94,80,0); time.sleep(2); meet('Abbott',0); dit('les noms de ceux'); shot('er6'); dit('Et voilà pour vos'); shot('er7'); dit('Je lui dirai'); bye(); sv('boamierd',3)
time.sleep(2); shot('er7b'); mate(E); dit('où en est-on'); dit('On y arrivera'); bye(); meet('Holm',0); shot('er8'); dit('Ne pas bouger'); dit('Lui rendre'); bye(); sv('boamierd',4)
cmd('days 2','sets boerdacc 1','sets boerdkeb 1',wait=2); mate(E); dit('Et cette peau'); shot('er9'); dit('dans le coin'); dit('Merci, Erdem'); bye(); sv('boamierd',5)
cmd('days 2',wait=2); go(num('depot3'),100,125,0); time.sleep(2); mate(E); dit('Vous me regardez'); dit('de plus près'); dit('Demain soir'); bye(); sv('boromerd',1)
nuit(); mate(E); dit('trop noir'); dit('bonne mémoire'); time.sleep(2); dit('Bonjour, Erdem'); bye(); sv('boromerd',2); shot('er10')
print('=== combat'); n=len(log()); cmd('days 1',wait=3); print([l for l in log()[n:].split('\n') if 'Erdem' in l][:3]); print('ECHECS',FAIL)
