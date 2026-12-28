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
# Les suites de trois quetes : Blaise et ses sinistres, la pompe de Rosalie, le butin de Colin.
new(); cmd('stat 7 900','heal','give 41 3000','stat 3 9','setg 653 2','setg 640 1')
print('=== Blaise'); go(179,100,60,0); meet('Blaise',0); dit('toujours en vie, à Neuf-Cents'); shot('a0'); dit('demander à la mairesse'); bye(); sv('bosinist',1)
go(183,104,106,0); meet('Dolorès',0); dit('vous a vendu vos places'); shot('a1'); dit('Cher comment'); dit('Gardez ce tiroir'); bye(); sv('bosinist',2)
go(179,100,60,0); meet('Blaise',0); dit('Montrez-moi votre contrat'); shot('a2'); dit('viens de le lire'); bye(); sv('boclause',1)
go(183,104,106,0); meet('Dolorès',0); dit('ce que Blaise vous doit'); dit('Article 9'); shot('a3'); dit('apporter un crayon'); bye(); sv('bosinist',4)
go(179,100,60,0); meet('Blaise',0); dit('Neuf-Cents vous attend'); shot('a4'); dit('contents de vous voir'); bye(); gv(653,5)
print('=== Rosalie'); cmd('sets boseau__ 2','sets boseau 2'); go(179,100,60,0); meet('Rosalie',0); shot('a5'); check('fille de la dame' not in log()[-600:],'premier jour'); dit("l'air solide"); bye(); gv(515,1); jour(2)
meet('Rosalie',0); shot('a6'); dit('dans les cheveux'); shot('a7'); dit('elle vient d'); dit('un dollar') if False else bye(); sv('bosabot_',1)
meet('Rosalie',0); dit("l'autre sens"); dit('dort à côté du puits'); bye(); sv('bosabot_',2)
go(173,100,100,0); meet('Basile',0); bye(); meet('Basile',0); dit('entretenir les pompes'); shot('a8'); dit('cent dollars pour les deux'); dit('Bonne nuit'); bye(); sv('bosabot_',3)
go(179,100,60,0); meet('Rosalie',0); shot('a9'); dit('Bon travail'); bye(); sv('bosabot_',4); gv(515,2)
print('=== Colin'); cmd('sets boursule 1'); go(178,92,106,0); meet('Colin',0); dit('lui donner 10'); bye(); sv('boattaq_',1); gv(648,1); meet('Colin',0); dit('un vrai pillard'); shot('b0'); dit('victime pressée'); bye(); sv('bobutin_',1)
go(181,96,104,0); meet('Ursule',0) or (go(178,92,106,0),meet('Ursule',0)); dit("pas de client"); shot('b1'); dit("Aller voir ce qu'il y a"); bye(); sv('bobutin_',2)
go(178,92,106,0); meet('Colin',0); shot('b2'); dit("c'est tout droit"); shot('b3'); dit("c'était terrible"); bye(); sv('bobutin_',3); gv(648,2)
print('ECHECS',FAIL)
