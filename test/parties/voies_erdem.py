# Erdem : les issues que erdem.py ne joue pas (se mettre entre eux, la parole, le refus, une joueuse).
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def dit(t): check(pick(t),'reponse : '+t[:50])
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else '?'))
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas',pid); FAIL.append(('compagnon',pid))
def nuit():
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return
        cmd('hours 1',wait=.5)
    check(False,'la nuit')
E,G=16777216+126,16777216+132
def open_w(p,t): pass


new(); cmd('sk 14 280','give 41 3000','sets bocampba 1','sets boerdemk 2'); go(num('campkh'),103,99,0); time.sleep(1); meet('Erdem',0); dit('Venez avec moi'); bye(); time.sleep(2); sv('boerdemk',4)
cmd('sets boerdmen 1')
for k,rep,holm in ((1,'mettre entre',None),(3,'pour qu',None)):
    print('=== issue',k); cmd('sets boamierd 3','sets boerdhol 0'); go(num('depot3'),100,125,0); go(num('depot1'),94,80,0); time.sleep(2); meet('Holm',0); shot('ve%d_a'%k); dit(rep); time.sleep(1); shot('ve%d_b'%k); bye(); sv('boerdhol',k)
    meet('Holm',0); shot('ve%d_c'%k); print('   Holm apres :',opts()); bye()
    cmd('days 2','sets boerdacc 1','sets boerdkeb 1',wait=2); mate(E); dit('Et cette peau'); shot('ve%d_d'%k); dit('dans le coin'); dit("à la hauteur"); bye(); sv('boamierd',5)
print('=== le refus'); cmd('days 2',wait=2); mate(E); dit('Vous me regardez'); dit('Gardez le dessin'); shot('ve_non'); bye(); sv('boromerd',9); sv('boamour_',0); mate(E); check('Vous me regardez' not in opts(),'il ne redemande pas'); bye()
print('=== une joueuse'); cmd('sets boromerd 0','stat 34 1','days 2',wait=2); mate(E); check('Vous me regardez' not in opts(),'pas de romance avec une joueuse'); bye()
print('ECHECS',FAIL)
