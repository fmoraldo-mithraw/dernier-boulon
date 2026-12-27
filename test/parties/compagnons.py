import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Les deux autres compagnons : Sidonie (trois signatures, l'accord de la capitaine, la paie, la greve) et Classeur 9 (la panne, la releve, le rangement).
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):      # un compagnon bouge : on lui parle par son prototype
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def said(w,n): return w in log()[n:]
def opts(): return ' | '.join(options()[0].values())
def tries(text,ok,var=None,n=8):      # un jet : on recommence le lendemain
    for _ in range(n):
        if not pick(text): return False
        t=opts(); 
        if any(o in t for o in ok): return True
        bye(); cmd('days 1',wait=1.5); return None
new(); cmd('stat 6 10','stat 2 8','give 41 3000')
print('=== Sidonie'); go(178,92,108,0); shot('s0'); meet('Sidonie',0); shot('s1'); check(pick('droit à un reçu'),'les morts et leurs recus'); check(pick('Quels trois'),'les trois'); check(pick('portait leurs reçus'),'l offre'); shot('s2'); check(pick('Donnez-moi ces reçus'),'elle donne les recus'); shot('s3'); pick('Trois signatures'); bye(); gv(351,1)
print('=== Leonie'); go(176,112,92,0); shot('l0'); meet('Léonie',0); check(pick('papier du Péage'),'le papier'); shot('l1'); bye()
print('=== la jambe'); go(178,92,108,0); meet('Sidonie',0); check(pick("l'autre jambe"),'elle rend la jambe'); shot('l2'); bye(); go(176,112,92,0); meet('Léonie',0); check(pick('Poser l'),'la botte sur la table'); shot('l3'); bye()
print('=== Anselme et Lola'); go(179,96,104,0); meet('Anselme',0); check(pick('harmonica'),'l harmonica'); bye(); meet('Lola',0); check(pick('harmonica'),'Lola s en souvient'); shot('a1'); bye(); meet('Anselme',0); check(pick("Fernand"),'il signe'); shot('a2'); bye()
print('=== Ginette'); go(183,126,84,0); meet('Ginette',0); check(pick('Gustave'),'Gustave'); shot('g1'); pick('vous presser'); check(pick('boire à sa place'),'le verre'); shot('g2'); bye()
print('=== les comptes'); go(178,92,108,0); meet('Sidonie',0); check(pick('Les voilà'),'les trois recus'); shot('s4'); check(pick('vous partez'),'elle est prete'); bye(); meet('Prudence',0); check(pick('sa démission'),'la demission'); shot('s5'); check(pick('trois cents dollars'),'l armure'); shot('s6'); bye(); gv(351,2)
meet('Sidonie',0); check(pick('venez avec moi'),'elle vient'); shot('s7'); pick('Marché conclu'); bye()
print('=== la paie'); time.sleep(3); n=len(log()); cmd('days 1',wait=3); cmd('who 0',wait=1); shot('p1'); check(said('quinze dollars',n) or said('fifteen',n),'elle preleve sa paie'); go(179,96,104,0); shot('p2'); cmd('who 0',wait=1); check(any('Sidonie' in p[0] for p in folk(0)),'elle suit aux Rivets')
mate(127); shot('p3'); check(pick('travaillé par ici'),'elle parle du lieu'); shot('p4'); pick('mémoire'); check(pick('Parlons un peu'),'elle bavarde'); check(pick('écrivez sur moi'),'le recu du joueur'); shot('p5'); bye()
go(173,70,112,0); shot('fer'); go(180,92,102,0); shot('cas')   # Ferdinand et Casimir se voient
print("ECHECS",FAIL)
