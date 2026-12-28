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
# Le comite derriere la petition, la sacoche du facteur, le coffre de Seraphin.
new(); cmd('setg 643 1','setg 642 1','stat 7 900'); go(183,104,106,0); meet('Dolorès',0); pick('Elle vient de toute la vallée'); pick('copie corrigée'); bye(); check(len(team(252))==4,'le comite est la'); n=len(log()); up(80,99); check(attend(n),'Hippolyte parle le premier'); shot('c0'); pick('Votre pompe'); shot('c1'); pick('Rentrez bien'); bye(); check(sg('bocomite')==1,'ils rentrent'); go(173,66,110,0); go(183,60,98,0); check(not team(252),'ils sont partis')
new(); cmd('setg 643 2'); n=len(log()); go(183,60,98,0); shot('cx'); check(seen('remontent la rue',n),'partie deja commencee : ils arrivent'); n=len(log()); up(70,99); attend(n); pick('avec une masse'); pick("Je n'ai rien vu"); pick('Bonne journée'); OPEN[0]=0; time.sleep(3); check(sg('bocomite')==4,'on les laisse passer'); go(173,66,110,0); n=len(log()); go(183,60,98,0); check(sg('bocomite')==5 and seen('deux goules par terre',n),'deux goules mortes'); shot('c2'); meet('Dolorès',0); bye(); meet('Dolorès',0); check(seen('retiré votre chaise',n),'Dolores s en souvient'); bye()
# --- la sacoche
new(); cmd('setg 666 1','sets boencre_ 1','sets boindach 1','sets bosuspec 1','sk 9 5'); go(176,95,106,0); meet('Hortense',0); pick("J'ai un nom"); check(pick('Plusieurs personnes'),'des bruits'); shot('d0'); check('papier' in log()[-900:],'il faut du papier'); bye()
n=len(log()); up(99,104); shot('d1'); cmd('skill %d 0 9'%h(98,103),wait=1.5); check(seen('serrure résiste',n),'sans talent, elle resiste'); cmd('sk 9 250','days 1',wait=2); go(176,95,106,0); n=len(log()); up(99,104); cmd('skill %d 0 9'%h(98,103),wait=1.5); check(seen('lettre de mardi',n) and sg('bobrouil')==1,'le brouillon'); meet('Hortense',0); pick("J'ai un nom"); check(pick("J'ai de quoi le prouver"),'la preuve'); bye(); gv(666,2)
# --- le coffre
new(); cmd('setg 663 1','sk 9 250','sk 11 5'); go(177,79,90,0); n=len(log()); up(80,88); shot('e0'); cmd('look %d 0'%h(81,87),wait=1); cmd('skill %d 0 9'%h(81,87),wait=1.5); check(seen('peinture dorée',n) and seen('pas un seul merci',n),'le coffre mord, et il s ouvre'); shot('e1'); check(sg('boreppr_')<0,'Providence le sait')
new(); cmd('setg 663 1','sk 9 250','sk 11 250'); go(177,79,90,0); n=len(log()); up(80,88); cmd('skill %d 0 11'%h(81,87),wait=1.5); check(seen('décroches le fil',n),'le piege est leve'); cmd('skill %d 0 9'%h(81,87),wait=1.5); check(seen('pas un seul merci',n) and not seen('demi-litre',n),'ouvert sans peinture')
print('ECHECS',FAIL)
