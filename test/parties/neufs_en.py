# Les personnages du 30 decembre, en anglais : fenetres, menus, noms.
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

W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench')
import atexit; CFG=W+'/fallout2.cfg'; OLD=open(CFG,encoding='latin1').read(); open(CFG,'w',encoding='latin1').write(re.sub(r'(?m)^language=\w+','language=english',OLD)); atexit.register(lambda: open(CFG,'w',encoding='latin1').write(OLD))
def lit():
    t=log()[-1500:]; check(not re.search(r'[éèêàçùûôî]',opts()),'reponses en anglais : '+opts()[:90])
new(); cmd('sk 14 280','stat 0 9','give 41 5000','sets bocampba 1','stat 34 1')
go(num('campkh'),103,99,0); time.sleep(1); meet('Erdem',0); shot('ne0'); lit(); dit('Why did your own'); shot('ne1'); lit(); bye(); cmd('sets boerdemk 2'); meet('Erdem',0); dit('Come with me'); bye(); time.sleep(2); mate(E); shot('ne2'); lit(); bye()
cmd('sets boamierd 3'); go(num('depot1'),94,80,0); time.sleep(2); meet('Holm',0); shot('ne3'); lit(); bye()
go(num('depot2'),96,90,0); time.sleep(1); meet('Moretti',0); shot('ne4'); lit(); bye()
go(num('depot2'),76,138,0); time.sleep(1); meet('Lars',0); shot('ne5'); lit(); bye()
go(num('depot3'),116,131,0); time.sleep(1); meet('Pell',0); shot('ne6'); lit(); dit('handguns'); shot('ne7'); lit(); bye(); cmd('look %d 0 %d'%(h(116,124),33554432+494)); shot('ne8')
cmd('sets bogilsig 1'); go(num('depot2'),96,90,0); time.sleep(1); meet('Moretti',0); dit("Nothing's keeping"); bye(); time.sleep(1); mate(G); shot('ne9'); lit(); bye()
print('ECHECS',FAIL)
