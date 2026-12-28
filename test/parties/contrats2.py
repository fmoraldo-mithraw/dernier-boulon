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
def nuit():      # il est neuf heures passees
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return True
        cmd('hours 1',wait=.5)
    print('!!! pas de nuit'); return False
def wipe(t,e=0):
    for _ in range(5):
        n=len(log()); cmd('who %d'%e,wait=1.5); l=[(int(x),int(y)) for x,y in re.findall(r'\((\d+),(\d+)\) dead 0 hidden 0 team %d '%t,log()[n:])]
        if not l: break
        for x,y in l: cmd('kill %d %d'%(h(x,y),e),wait=.15)
    for _ in range(3): key('space'); time.sleep(1)
    key('Return'); time.sleep(1)
def bande(texte):      # la bande parle la premiere
    for _ in range(14):
        if '[REPLY]' in log(): show(); OPEN[0]=1
        if texte in opts(): return True
        time.sleep(1)
    return False
def who(w,e=0):
    n=len(log()); cmd('who %d'%e,wait=1.5); return [(m[0],int(m[1]),int(m[2]),int(m[3]),int(m[4])) for m in re.findall(r'(\S.*?) \((\d+),(\d+)\) dead (\d) hidden (\d)',log()[n:]) if w in m[0]]
def alive(w,e=0): return [p for p in who(w,e) if not p[3]]
def tue(w,e=0):
    for p in alive(w,e): cmd('kill %d %d'%(h(p[1],p[2]),e),wait=.2)
# Les memes contrats, remplis pour de bon ; puis la fin de la troupe, et les gens emmenes repartent.
def loyal(): go(190,110,116,0); meet('Loyal',0)
def lit(t): n=len(log()); return t
new(); cmd('stat 7 900','heal','give 41 5000','sets bokermes 4','sets boaffa__ 2','sets boaffb__ 2','sets boaffc__ 2','sets boaffd__ 3','sets bokerlot 1','sk 14 5')
cmd('sets bokcontr 1','sk 14 130','sk 1 150','sk 8 130')
print('=== Pipo meurt'); cmd('sets bokpipo_ 1'); go(183,122,92,0); meet('Pipo',0); dit("m'envoie"); dit('Le reste'); shot('p0'); dit('Te battre'); OPEN[0]=0; time.sleep(3); shot('p1'); a=[p for p in alive('Pipo')]; print(a); wipe(234); time.sleep(2); sv('bokpipo_',2); cmd('heal'); loyal(); dit('Reparlons'); dit("C'est fait"); shot('p2'); bye(); sv('bokpipo_',4)
print('=== Blaise'); cmd('sets bokblais 1'); go(179,117,106,0); meet('Blaise',0); dit('quelqu\'un qui brille'); dit('cent dollars'); shot('b1'); dit('sud-ouest'); bye(); sv('bokblais',2); gv(653,3); loyal(); shot('b2'); dit('Reparlons'); dit('lanterne est arriv'); shot('b3'); bye(); sv('bokblais',4)
print('=== Suzon'); cmd('sets boksuzon 1'); go(173,64,110,0); meet('Suzon',0); dit('veut vous revoir'); dit('vous-même'); shot('s1'); dit("L'emmener"); bye(); sv('boksuzon',2); time.sleep(2); loyal(); shot('s2'); dit('Reparlons'); dit('premier rang'); shot('s3'); bye(); sv('boksuzon',4); gv(446,6)
print('=== Malor meurt'); cmd('sets bokmalor 1'); go(180,100,112,0); meet('Malor',0); dit("m'envoie"); dit('Assez pour'); shot('m0'); dit('Te battre'); OPEN[0]=0; time.sleep(.3); [cmd('kill %d 0'%h(p[1],p[2])) for p in alive('Malor')] ; time.sleep(2); wipe(233); print(alive('Malor')); time.sleep(2); sv('bokmalor',2); cmd('heal'); loyal(); dit('Reparlons'); dit('ne vendra plus'); bye(); sv('bokmalor',4)
print('=== la troupe est finie'); cmd('sets bokermes 5'); go(190,110,118,0); wipe(241); time.sleep(1); cmd('heal'); cmd('who 0',wait=1.5); print([l for l in log().split(chr(10)) if 'spectacle' in l][-3:]); n=len(log()); cmd('talk %d 0'%h(109,114),wait=2); shot('t0'); sv('boksuzon',8); cmd('talk %d 0'%h(110,109),wait=2); shot('t1'); sv('bokblais',8); gv(201,2)
print('ECHECS',FAIL)
