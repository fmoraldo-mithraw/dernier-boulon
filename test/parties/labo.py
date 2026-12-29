import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# Le niveau 6 de l'abri 47-B (carte FOND3) : la reunion du service de recherche, par le vote, par la faute, par les armes.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def seen(w,n): return w in log()[n:]
def up(x,y,e): cmd('tele %d %d'%(h(x,y),e),wait=1.5)
def team(t,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
def wipe(t,e=0):
    for _ in range(4):
        l=team(t,e)
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)      # le combat se clot quand on passe son tour ; sinon les minuteries dorment
    key('Return'); time.sleep(1)
S=33554432
# en plein combat, ni conversation ni terminal : passer son tour, puis recommencer
_usex,_meet=usex,meet
def again(f,*a,**k):
    for t in range(5):
        n=len(log()); f(*a,**k)
        if '[REPLY]' in log()[n:] or '[MSG]' in log()[n:] and 'pas utilisable' not in log()[n:] and f is _usex and a[3] in (33554432+161,33554432+421): return
        cmd('endcombat','heal'); time.sleep(1)
def usex(*a,**k): again(_usex,*a,**k)
def meet(*a,**k):
    n=len(log()); _meet(*a,**k); attend(n,15)
def lift(x,y,e,text,wait=5):      # l'ascenseur : on clique, on choisit
    usex(x,y,e,S+1293); shot('l%d%d'%(x,e)); r=pick(text); time.sleep(wait); OPEN[0]=0; return r
F3=194
def attend(n,sec=40):      # il parle de lui-meme : on attend qu'il ouvre la bouche
    for _ in range(sec):
        if '[REPLY]' in log()[n:]: time.sleep(1); OPEN[0]=1; show(); return True
        time.sleep(1)
    return False
new(); cmd('days 5'); cmd('give 41 100','sets bofondb_ 1','setg 685 12','sets boecfina 1'); cmd('stat 7 900','heal')
print('=== l arrivee par l ascenseur du niveau 5'); go(188,77,74,1); wipe(241,1); wipe(242,1); n=len(log()); lift(79,72,1,'Niveau 6') if False else usex(77,72,1,S+1293); shot('a0'); check(pick('Niveau 6'),'le bouton du niveau 6'); time.sleep(5); OPEN[0]=0; p=at(); print(p); check(p[0]==F3 and p[1]==0,'on arrive au nouveau niveau 6'); check(seen('une vingtaine de voix',n),'le texte d arrivee'); shot('a1')
cmd('heal'); print('gens',[q[0] for q in folk(0)]); check(not any('Griffe' in q[0] or 'ecko' in q[0] for q in folk(0)),'ni griffemort ni gecko'); cmd('who 0',wait=1)
for i,(x,y) in enumerate(((84,100),(76,79),(99,80),(118,80),(116,98),(125,99),(101,100),(80,120),(102,120),(121,120))): up(x,y,0); shot('v%d'%i)
wipe(241,0); time.sleep(1)
print('=== la cabine refuse'); usex(75,100,0,S+1293); shot('b0'); pick('Niveau 7'); check('EN REUNION' in log()[-1500:],'il faut la cle'); shot('b1'); bye(); up(80,104,0); time.sleep(3); n=len(log()); up(76,100,0); check(attend(n,12),'on entre dans la cabine : le panneau s ouvre'); bye(); n=len(log()); cmd('tele %d 0'%h(80,104),wait=2); cmd('use %d 0 %d'%(h(77,101),S+470)); check(attend(n,12),'la porte de la cabine repond aussi'); shot('b2'); bye()
print('=== la reunion, sans savoir'); n=len(log()); up(106,99,0); check(attend(n),'il parle le premier'); shot('c0'); pick("arrivé"); shot('c1'); pick('vingt-troisième personne'); shot('c2'); pick('Je vais voir'); pick('clé'); pick('lever'); check(not pick('Paul Vernier') if False else 'Paul Vernier' not in str(options()),'le nom n est pas donne'); pick('je viens voter'); shot('c3'); check('Paul Vernier' not in str(options()),'pas de Paul sans l avoir lu'); pick('En mon nom'); shot('c4'); bye()
meet('service',0); shot('c5'); check('avant demain' in log()[-900:],'pas de vote avant demain'); bye()
print('=== les terminaux'); usex(109,76,0,S+815); shot('d0'); pick('Réunion'); shot('d1'); pick('Revenir'); pick('But'); pick('Revenir'); pick('Cuve'); pick('Revenir'); bye(); usex(132,76,0,S+633); shot('d2'); pick('suite'); shot('d3'); bye()
cmd('days 1','heal'); print('=== le vote'); meet('service',0); pick('je viens voter'); pick('Paul Vernier'); shot('e0'); pick("m'abstiens"); shot('e1'); bye(); cmd('days 1','heal'); meet('service',0); check('Paul' in log()[-900:],'ils se souviennent de Paul'); pick('sur quoi'); shot('e1b'); pick('Je vois'); pick('Je viens voter'); pick('Contre'); shot('e2'); pick('machine'); bye(); meet('service',0); shot('e3'); bye()
usex(75,100,0,S+1293); shot('f0'); check(pick('Niveau 7'),'on descend au niveau 7'); time.sleep(5); OPEN[0]=0; p=at(); check(p[0]==189,'niveau 7'); shot('f1')
print('=== par les armes'); cmd('sets boservic 0','sets bofondc_ 0','sets boreupau 0'); n=len(log()); go(F3,106,99,0); attend(n); pick('Levez-vous'); shot('g0'); pick('Te battre'); OPEN[0]=0; time.sleep(4); shot('g1'); key('space'); time.sleep(3); shot('g2'); n=len(log()); wipe(243,0); time.sleep(2); check(seen('liste de présence',n),'mort, il rend la cle'); shot('g3'); usex(75,100,0,S+1293); check(pick('Niveau 7'),'bouton du 7, la aussi'); time.sleep(5); OPEN[0]=0; check(at()[0]==189,'la cle, la aussi')
print('=== l arrivee au niveau 8'); cmd('sets bofondd_ 1','heal'); go(189,77,75,0); usex(77,72,0,S+1293); check(pick('Niveau 8'),'bouton du 8'); time.sleep(5); OPEN[0]=0; p=at(); print(p,199-p[2]%200,p[2]//200); check(p[1]==1 and abs(199-p[2]%200-93)<3 and abs(p[2]//200-87)<3,'on arrive devant la porte de l ascenseur'); shot('h0')
print('ECHECS',FAIL)
