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
# L'amitie de Sidonie (Marcel, le parking du Peage, Anselme, la bourse), puis la romance.
new(); cmd('sk 14 280','give 41 3000','sets bosidoni 3','sets bosiddit 1')
print('=== elle vient'); go(178,92,108,0); meet('Sidonie',0); shot('s0'); pick('venez avec moi'); pick('Marché'); bye()
sv('bosidoni',4)
print('=== la casserole'); go(173,100,104,0); mate(127); shot('s1'); dit('Cette casserole'); shot('s2'); dit('Une presse'); bye(); sv('boamisid',1); gv(341,1)
print('=== Marcel'); go(179,96,104,0); meet('Marcel',0); dit('Presse 2'); shot('s3'); dit('mort au Péage'); shot('s4'); dit('Je te le ramène'); bye(); sv('boamisid',3)
print('=== le parking'); go(178,92,108,0); mate(127); dit('Où est-ce qu'); shot('s5'); check('Louer la rangée' in opts(),'on peut louer'); dit('Louer la rang'); shot('s6'); dit('te retourner'); OPEN[0]=0; close(); sv('boamisid',4); time.sleep(3); shot('g0'); meet('Modeste',0); shot('g1'); dit('Il a une famille'); shot('g2'); pick('temps'); dit('Trois cents'); shot('g3'); bye(); sv('bofouill',1)
print('=== Anselme'); go(179,96,104,0); meet('Anselme',0); dit('Lucien'); shot('s7'); dit('Il aurait aimé'); bye(); sv('boamisid',5)
mate(127); dit('Il a une tombe'); shot('s8'); dit('Donnez-lui le reçu'); bye(); sv('boamisid',6)
meet('Marcel',0); dit('parler de Lucien'); shot('s9'); dit('Se taire'); shot('s10'); dit('Te mettre entre eux'); shot('s10b'); dit('Ramasser'); dit('Les laisser'); bye(); sv('boamisid',7)
meet('Marcel',0); shot('s11'); bye()
mate(127); dit("n'avez rien écrit"); shot('s12'); dit('très réussi'); bye(); sv('boamisid',8); gv(341,1); cmd('sets bosidluf 1'); gv(351,5)
print('=== plus de paie'); n=len(log()); cmd('days 1',wait=3); check('quinze dollars' not in log()[n:],'elle ne preleve plus rien')
print('=== romance'); mate(127); dit('plus près du feu'); shot('s13'); dit("ne l'écrivez nulle part"); shot('s14'); dit("J'espérais"); bye(); sv('boromsid',1); sv('boamour_',2); gv(351,6)
nuit(); mate(127); dit('Ca sent bon'); shot('s15'); dit('Je suis revenu'); time.sleep(2); shot('s16'); dit('plus de sept ans'); bye(); sv('boromsid',2)
print('=== une seule a la fois, et le menu'); mate(127); shot('s17'); bye()
print('ECHECS',FAIL)
