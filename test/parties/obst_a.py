import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def seen(w,n): return w in log()[n:]
def sg(k): n=len(log()); cmd('gets '+k); m=re.findall(r'gets \S+ = (-?\d+)',log()[n:]); return int(m[-1]) if m else None
def up(x,y,e=0): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1); cmd('endcombat','heal')
def attend(n,sec=20):
    for _ in range(sec):
        if '[REPLY]' in log()[n:]: time.sleep(1); OPEN[0]=1; show(); return True
        time.sleep(1)
    return False
def bye(): leave(); close(); OPEN[0]=0
# La paie des Imprevus : ils demandent d'abord ; un recu les fait fuir, un refus les fait tirer. Les betes des lits vides de Bonne-Entente.
new(); cmd('sk 15 250','give 41 1000','setg 665 3','stat 7 900'); n=len(log()); go(178,57,103,0); check(seen('Quatre Impr',n),'on annonce les quatre'); shot('a0'); check(len(team(246))==4,'ils sont quatre')
n=len(log()); up(67,103); check(attend(n),'Ferreol parle le premier'); shot('a1'); pick('La capitaine sait'); pick("C'est dur"); pick('un reçu, avec'); shot('a2'); pick('Personne'); bye(); check(sg('boimpati')==1,'le recu les fait fuir'); go(173,66,110,0); go(178,57,103,0); check(not team(246),'ils sont partis')
new(); cmd('give 41 1000','setg 665 3','stat 7 900'); go(178,57,103,0); n=len(log()); up(67,103); attend(n); pick('Ecartez-vous'); pick('Te battre'); OPEN[0]=0; time.sleep(3); check(sg('boimpati')==2,'on se bat'); shot('a3'); wipe(246); go(173,66,110,0); n=len(log()); go(178,57,103,0); check(sg('boimpati')==3 and seen('quatre casques',n),'la route est libre'); 
meet('Prudence',0); bye(); meet('Prudence',0); pick('Voilà les neuf cents'); check(seen('me manque quatre hommes',n),'Prudence compte les absents'); bye()
# --- Bonne-Entente
new(); cmd('setg 640 1','stat 7 900','sk 17 5'); go(175,88,108,0); meet('Moïse',0); pick('soixante goules'); pick('vais les prévenir'); shot('b0'); check(sg('boniche_')==1,'des betes dans les maisons'); pick('A ma façon'); bye(); time.sleep(1); b=team(248); print(b); check(len(b)==5,'elles sont cinq'); up(112,100); time.sleep(3); shot('b1'); wipe(248); n=len(log()); time.sleep(8); go(173,66,110,0); go(175,88,108,0); check(sg('boniche_')==2,'la place est libre'); 
go(183,104,106,0); meet('Dolorès',0); check(pick('soixante et un lits, à'),'Dolores apprend la nouvelle'); shot('b2'); bye(); gv(640,7)
new(); cmd('setg 640 1','sets bochambr 1','sk 17 250'); go(175,88,108,0); check(sg('boniche_')==1,'partie deja commencee : elles y sont aussi'); meet('Moïse',0); pick('toujours dans tes derni'); pick('Je m\'occupe du vent'); shot('b3'); check(sg('boniche_')==3,'enfumees'); bye(); time.sleep(4); check(not team(248),'elles sont parties')
print('ECHECS',FAIL)
