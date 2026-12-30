# La nouvelle carriere vue en jeu, l'entree de Depotville (tout le monde tourne vers l'arrivee), le garde de Rose et la reserve vide.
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


new(); cmd('sets bomiskha 1','sets bocampba 1','sets boalertd 1','sets bosoif__ 2')
print('=== carriere'); C=num('carrie2'); go(C,58,110,0); time.sleep(1); shot('cr0')
for i,(x,y) in enumerate(((74,109),(86,101),(95,94),(102,112),(108,122),(92,121))): cmd('tele %d 0'%h(x,y),wait=1.5); shot('cr%d'%(i+1))
print([(p[0],p[1],p[2]) for p in folk(0)]); k=len(log())
for x,y,s in ((91,95,1),(81,92,1),(100,88,1)): cmd('at %d 0'%h(x,y),wait=.5)
cmd('look %d 0 %d'%(h(91,95),S+1019),'look %d 0 %d'%(h(81,92),S+1019),wait=1); check('elleteuse' in log()[k:],'la pelleteuse dit son nom'); check('au carr' in log()[k:],'le bloc aussi')
print("=== l'entree"); new(); go(num('depot1'),92,136,0); time.sleep(1); shot('cr_porte'); f=[p for p in folk(0) if ('Soldat' in p[0] or 'Garde de' in p[0] or 'Briggs' in p[0]) and p[2]==135]; print(f); check(len(f)==6,'six en ligne devant la porte')
print('=== chez Rose'); go(num('depot3'),116,144,0); time.sleep(1); shot('cr_rose'); check(not [p for p in folk(0) if (p[1],p[2]) in ((104,132),(106,133))],'la reserve est vide'); meet('Stubbs',0); shot('cr_garde'); dit('Pourquoi un magasin'); dit('elle vous a choisi'); shot('cr_garde2'); dit('vous ne volez plus'); dit('votre façon'); bye()
cmd('tele %d 0'%h(107,136),wait=1.5); shot('cr_reserve'); print('ECHECS',FAIL)
