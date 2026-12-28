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
def jour(k=1): bye(); cmd('days %d'%k,wait=2)
# Les suites de deux quetes : l'idee volee des docteurs, la recrue qui n'est plus dans son lit.
new(); cmd('stat 7 900','heal','give 41 3000','stat 3 9','stat 4 10','setg 685 1','sk 12 250','sk 14 250','sets boaccuei 1')
print('=== les docteurs'); go(174,100,105,2); meet('Edmée',2); dit('Lire les deux brouillons'); shot('c0'); dit('demander à Corbin'); bye(); sv('boplagia',1); gv(637,1)
meet('Corbin',2); dit("cette idée, docteur"); shot('c1'); dit('Le bureau des réclamations'); bye(); sv('boplagia',2)
f=[p for e in (0,1,2) for p in [(e,)+q for q in folk(e)] if 'Ghislaine' in p[1]] if False else None
for e in (1,2,0):
    go(174,100,95,e); l=[p for p in folk(e) if 'Ghislaine' in p[0]]
    if l: break
meet('Ghislaine',e); dit('ne disent pas merci'); shot('c2'); dit('on lui a répondu quoi'); dit('emprunte sa feuille'); dit('Je vous le promets'); bye(); sv('boplagia',3)
go(174,100,105,2); meet('Edmée',2); dit('Elle avait huit ans'); shot('c3'); dit('signez-la en premier'); dit('qu\'on pourra lire'); bye(); sv('boplagia',4); gv(637,4); meet('Edmée',2); shot('c4'); bye()
print('=== la recrue'); cmd('setg 644 2','sets boepreuv 4','sets boepaccr 2'); go(182,100,98,2); meet('Hautmont',2); shot('d0'); dit('Une nuit'); bye(); jour(2); meet('Hautmont',2); shot('d1'); dit('Par où est-ce'); dit('demander à Gontran'); bye(); sv('bodesert',1)
go(182,96,104,0); meet('Gontran',0); dit('Tu l\'as vue'); shot('d2'); dit("l'oreille fine"); bye(); meet('Léonard',0); dit('un jeune homme du bunker'); shot('d3'); dit('venir le chercher'); dit('Demandez-le'); shot('d4'); dit("l'Ancien Hautmont"); bye(); sv('bodeslet',1)
go(182,100,98,2); meet('Hautmont',2); dit("J'ai retrouvé"); shot('d5'); dit("c'est signé"); shot('d6'); dit('première mission'); bye(); sv('bodesert',3); meet('Hautmont',2); shot('d7'); bye(); gv(644,3)
print('ECHECS',FAIL)
