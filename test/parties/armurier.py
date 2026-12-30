# Ezra Pell et son etabli, le hall de l'hotel, les nouvelles sorties de Depotville.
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

new(); cmd('give 41 9000'); go(num('depot3'),116,131,0); time.sleep(1); shot('az0'); cmd('look %d 0 %d'%(h(116,124),33554432+494)); shot('az1'); meet('Pell',0); shot('az2')
def sac(p):
    n=len(log()); cmd('sac %d'%p,wait=.6); m=re.findall(r'\[T\] sac (.*)',log()[n:]); return m[-1] if m else '?'
print('avant',sac(29),sac(38)); dit('arme de poing'); shot('az3'); dit('10 mm à charge creuse'); shot('az4'); dit('Rien de tout'); dit('par cinq'); dit("C'est noté"); dit('Des cellules'); shot('az5'); dit('Petite cellule'); dit('Rien de tout'); dit('Comment avez-vous'); dit("plus sûr"); bye(); print('apres',sac(29),sac(38))
cmd('take 41 9000'); 
print('=== hotel'); go(num('depot3'),99,100,0); time.sleep(1); shot('az6'); go(num('depot3'),103,110,0); time.sleep(1); shot('az7')
print('=== sorties')
for m,x,y in (('depot1',148,86),('depot2',138,140),('depot3',63,71),('depot3',149,119)):
    go(num(m),x,y,0); time.sleep(1); shot('az_%s_%d'%(m,x))
cmd('tele %d 0'%h(155,120),wait=2); n=len(log()); cmd('where',wait=1); print(log()[n:][-120:]); shot('az8'); print('ECHECS',FAIL)
