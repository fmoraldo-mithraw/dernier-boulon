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
# Le poison : Carmin a la bete, Corbin fait la maladie, le doyen la fait descendre.
new(); cmd('sk 7 5','sk 14 280','sk 15 250','give 41 5000','setg 684 3','setg 685 1','sets bochefse 1','sets boacces_ 2','sets borelais 1','sets bopreuve 2','stat 7 900'); go(184,99,102,0); meet('Carmin',0); pick('Reparlons du bunker'); pick('Pour moi'); shot('p0'); pick('peut-être quelqu'); bye(); check(sg('bopoison')==1,'il manque le poison'); time.sleep(2); gv(13,2)
go(182,112,112,0); meet('On',0); o,_=options(); check(not any('brahmine pour lundi' in v for v in o.values()),'rien a livrer encore'); bye()
go(174,100,105,2); meet('Corbin',2); check(pick('poison sans goût'),'Corbin'); shot('p1'); pick('Trois queues'); bye(); cmd('give 92 3'); meet('Corbin',2); pick('poison sans goût'); check(pick('Les voilà'),'trois queues'); shot('p2'); bye(); check(sg('bopoison')==2,'il y travaille'); meet('Corbin',2); o,_=options(); check(not any('prêt' in v for v in o.values()),'pas le jour meme'); bye(); cmd('days 1',wait=2); go(174,100,105,2); meet('Corbin',2); check(pick('prêt, docteur'),'le lendemain'); shot('p3'); bye(); check(sg('bopoison')==3,'la fiole')
go(184,99,102,0); meet('Carmin',0); check(pick('la fiole de Corbin'),'Carmin'); shot('p4'); bye(); check(sg('bopoison')==4,'la bete a bu'); go(182,112,112,0); meet('On',0); check(pick('brahmine pour lundi'),'le doyen'); pick('deux cents dollars'); shot('p5'); bye(); time.sleep(4); check(sg('borelais')==7,'le bunker tombe')
print('=== sans Corbin'); new(); cmd('sk 7 280','give 92 3','sets borelais 5','sets bopreuve 2','sets bopoison 1'); go(184,99,102,0); meet('Carmin',0); shot('p6'); check(pick('le préparer moi-même'),'soi-meme'); shot('p7'); bye(); check(sg('bopoison')==4 ,'trois queues suffisent')
print('=== une partie d avant'); new(); cmd('sk 7 280','sets borelais 5','give 41 500'); go(182,112,112,0); meet('On',0); check(pick('brahmine pour lundi'),'partie deja commencee : rien ne change'); bye()
print('ECHECS',FAIL)
