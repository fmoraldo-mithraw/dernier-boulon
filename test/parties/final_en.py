import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
# La fin en anglais.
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
        cmd('heal'); key('space'); time.sleep(1); key('space'); time.sleep(1); key('Return'); time.sleep(1)
def usex(*a,**k): again(_usex,*a,**k)
def meet(*a,**k): again(_meet,*a,**k)
import atexit; CFG=W+'/fallout2.cfg'; OLD=open(CFG,encoding='latin1').read(); open(CFG,'w',encoding='latin1').write(re.sub(r'(?m)^language=\w+','language=english',OLD)); atexit.register(lambda: open(CFG,'w',encoding='latin1').write(OLD))
new(); cmd('days 3'); cmd('give 41 6000')
for k in (6,7,8,9,10,11,12,13,14,15): cmd('sk %d 280'%k)
cmd('setg 685 12','sets boacces_ 2'); go(175,100,112,0); cmd('days 9'); n=len(log()); go(177,102,102,0); check(seen('RECEIVED',n),'the letter')
go(174,104,88,0); usex(95,69,0,S+421); shot('e1'); pick('fourth button'); pick('Press'); time.sleep(5); OPEN[0]=0; check(at()[0]==188,'level 4'); shot('e2')
cmd('heal'); wipe(241,0); usex(74,124,0,S+803); shot('e3'); pick('Why am I'); shot('e4'); pick('Go back'); bye(); usex(95,114,0,S+1293); shot('e4b'); bye()
cmd('tele %d 1'%h(100,82),wait=2); wipe(241,1); usex(140,79,1,S+806); shot('e5'); pick('your name'); shot('e6'); bye(); usex(83,100,1,S+632); pick('Incident'); shot('e6b'); bye()
go(189,77,75,0); meet('Basile',0); shot('e7'); pick("Don't answer"); shot('e8'); bye(); cmd('tele %d 1'%h(100,112),wait=2); wipe(241,1) if False else None; usex(85,95,1,S+805); pick('2077'); shot('e8b'); bye()
meet('Director',1); shot('e9'); pick('Why did you'); shot('e10'); pick('All you had'); pick('How are you'); shot('e11'); pick('Take your time'); pick("It's over"); shot('e12'); pick('Wait'); pick('Back away'); close(); wipe(241,1); time.sleep(4)
usex(127,133,1,S+632); shot('e13'); pick('microphone'); shot('e14'); pick("It's me"); pick('first light')
for a in ('Harmony','Loggerheads','Providence','And you','Take to the road'): shot('e_'+a[:3]); pick(a)
bye(); print("ECHECS",FAIL)
