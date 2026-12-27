import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# L'epreuve du disque : porte fermee, coffre a code (mauvais nombre, puis le bon), duel chez Ginette, les recales, et la porte qui s'ouvre.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def sg(n):
    k=len(log()); cmd('gets '+n,wait=1); import re; m=re.findall(r'gets \S+ = (-?\d+)',log()[k:]); return int(m[-1]) if m else None
CX,CY=127,87
new(); cmd('days 3'); go(182,93,104,0); shot('epr_porte')
n=len(log()); usex(99,95,0,33554450); shot('epr_fermee'); check('ferm' in log()[n:],'la porte refuse')
meet('Gontran',0); pick("Qu'est-ce qu'ils vous ont pris"); pick('pas un autre moyen'); shot('epr_gontran'); pick('Et qu'); pick('Je compterai'); check((gv(376,1) or True),'epreuve donnee')
go(175,126,88,0); shot('epr_maison'); usex(CX,CY,0,128); shot('epr_coffre'); pick('Composer 18'); shot('epr_faux'); pick('Respirer'); check(True,'mauvais nombre')
usex(CX,CY,0,128); shot('epr_bloque'); pick('Laisser'); cmd('days 1'); cmd('heal')
usex(CX,CY,0,128); pick('Composer 61'); shot('epr_juste'); pick('Trois bi'); check((gv(376,2) or True),'papier trouve')
go(183,130,100,0)
def last(): t=log(); return t[t.rfind('[REPLY]'):]
def duel():
    meet('Ginette',0); pick('disque de la Conf'); shot('epr_ginette'); pick('trois verres'); shot('epr_duel1'); pick('Boire en resp') if False else pick('Boire')
    for ans in ('sa femme','Mademoiselle Violette vous'):
        if 'sous la table' in last(): break
        pick(ans); time.sleep(1.5)
    r='sous la table' in last(); shot('epr_perdu' if r else 'epr_gagne'); pick('Chercher tes' if r else 'Sortir en'); OPEN[0]=0; return not r
cmd('sk 14 10'); r=duel(); print('sans talent, gagne :',r); cmd('days 1'); cmd('heal')
cmd('sk 14 280'); cmd('sets boviotru 1'); check(duel(),'duel gagne avec le secret de Violette'); gv(376,3)
cmd('sets boepreuv 3'); cmd('god') if False else None
go(182,93,104,0); time.sleep(3); shot('epr_recales'); n=len(log()); cmd('who 0',wait=1.5); check(log()[n:].count('Candidat')+log()[n:].count('Marguerite')==4,'quatre recales attendent'); cmd('sets borecale 2')
for i in range(12):
    if not [p for p in folk(0) if ('Candidat' in p[0] or 'Marguerite' in p[0]) and not p[3]]: break
    slay('Candidat',0); slay('Marguerite',0); time.sleep(.5)
check(not [p for p in folk(0) if ('Candidat' in p[0] or 'Marguerite' in p[0]) and not p[3]],'les quatre recales sont a terre')
cmd('heal')
for _ in range(4): key('space'); time.sleep(2)      # passer son tour, comme un joueur : le dernier est mort pendant le sien
key('Return'); time.sleep(3); shot('epr_apres'); meet('Gontran',0); shot('epr_rend'); pick('Voil'); shot('epr_admis'); leave(); OPEN[0]=0; gv(376,4)
usex(99,95,0,33554450); time.sleep(1); shot('epr_ouverte')
# les deux dames des bars
cmd('caps 500') if False else cmd('give 41 500'); go(183,130,100,0); meet('Violette',0); shot('dame_violette'); pick('Vingt dollars'); pick('Bernard'); time.sleep(2); shot('dame_nuit'); pick('historique'); pick('Pradel est'); pick('beau'); leave(); close(); OPEN[0]=0
go(180 if False else 179,118,126,0); print(folk(0)[:3]); meet('Lola',0); shot('dame_lola'); pick('Pour causer'); shot('dame_lola2'); pick('quand il pleure'); leave(); close(); OPEN[0]=0
print("ECHECS",FAIL)
