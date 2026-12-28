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
# Les axes des factions : l'assaut se prepare, le poison se fabrique, la Confrerie se trahit aupres du dirigeant du moment.
BASE=('sk 14 280','sk 15 250','sk 7 200','sk 12 250','sk 13 250','give 41 5000','setg 680 3','setg 684 3','setg 672 1','setg 685 1','sets boaccre_ 2','sets bocherch 1','sets boacces_ 2','stat 7 900')
new(); cmd(*BASE); print('=== la liste'); go(182,101,107,2); meet('Durance',2); pick('De quelle'); pick("l'adresse"); pick("Sous l'usine"); pick("retire mon armure"); shot('a0'); pick("s'occupait d'eux"); shot('a1'); pick("C'est noté"); bye(); check(sg('boguerre')==1,'la preparation commence'); gv(672,1); gv(685,1); time.sleep(2); gv(147,3)
meet('Durance',2); pick('Parlons de votre offensive'); shot('a2'); o,_=options(); check(not any('On y va maintenant' in v for v in o.values()),'pas d assaut avant'); bye()
print('=== les rondes, la porte'); go(174,101,97,1); meet('Odilon',1); check(pick('vous comptez leurs rondes'),'Odilon compte les rondes'); shot('a3'); bye(); check(sg('boguecpt')==1,'rondes'); n=len(log()); go(174,104,90,0); attend(n,8) and bye(); meet('Régis',0); check(pick('renfermé'),'Regis aere'); shot('a4'); pick('Tout le monde, oui'); bye(); check(sg('boguepor')==1,'porte')
cmd('sets borelais 2'); go(182,101,107,2); meet('Durance',2); pick('Parlons de votre offensive'); pick('Coupe-Route ne vous'); pick('Passons'); pick("J'ai l'heure"); pick('Passons'); pick('La grande porte'); pick('Passons'); shot('a5'); o,_=options(); check(any('On y va maintenant' in v for v in o.values()) and any('les inviter à sortir' in v for v in o.values()),'deux facons d attaquer'); bye(); time.sleep(2); gv(147,4)
print('=== trahir, chez Vasseur'); go(174,134,111,2); meet('Vasseur',2); r=pick("prépare l'assaut") or (pick('autre chose') and pick("prépare l'assaut")); check(bool(r),'on previent Vasseur'); shot('b0'); pick('Laissez-les venir'); pick('Préparez-leur'); shot('b1'); bye(); gv(658,3)
meet('Bruno',2); check(pick('verrou'),'Bruno'); pick('Le poser toi'); shot('b2'); bye(); check(sg('bositesi')==1,'le verrou'); meet('Auguste',1) if [p for p in folk(1) if 'Auguste' in p[0]] else None
if not OPEN[0]: go(174,97,94,1); meet('Auguste',1)
pick('tampon'); check(pick('Un ordre absurde'),'Auguste ecrit'); shot('b3'); pick("C'est parfait"); bye(); check(sg('bositeor')==1,'l ordre'); time.sleep(2); gv(147,6)
go(182,101,107,2); meet('Durance',2); pick('Rappelez'); check(pick('Après vous'),'le piege'); shot('b4'); bye(); time.sleep(3); gv(672,9)
print('=== trahir, chez Brandt'); new(); cmd(*BASE); cmd('setg 685 11','sets boguerre 1'); n=len(log()); go(174,104,90,0); attend(n,8) and bye(); meet('Brandt',0); check(pick("prépare l'assaut"),'on previent Brandt'); shot('b5'); pick('Beaucoup, si'); shot('b6'); bye(); gv(658,3); check(sg('bocheftr')==1,'il est au courant'); cmd('setg 672 9'); meet('Brandt',0); check(pick('dans le sas'),'il paie'); bye(); gv(658,6)
print('ECHECS',FAIL)
