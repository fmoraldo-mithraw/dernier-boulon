# La Soif, acte 1, en anglais a l'ecran : une conversation avec chacun, puis la page des quetes du Pip-Boy.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import atexit; CFG=W+'/fallout2.cfg'; OLD=open(CFG,encoding='latin1').read(); open(CFG,'w',encoding='latin1').write(re.sub(r'(?m)^language=\w+','language=english',OLD)); atexit.register(lambda: open(CFG,'w',encoding='latin1').write(OLD))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,D3,PO,CK,CC,NC=[number(n) for n in ('depot1','depot2','depot3','pompe','campkh','collec','ncr2')]
new(); cmd('give 41 5000','stat 4 9','stat 1 9'); [cmd(f'sk {k} 200') for k in (7,8,9,12,13,14)]
def tour(m,x,y,e,names):
    go(m,x,y,e); time.sleep(1)
    for n in names:
        if meet(n,e): shot('e_%s'%re.sub(r'\W','',n).lower()); check(not re.search(r"\b(vous|est|une|pas)\b",options()[1] or ''),n+' parle anglais'); leave()
        else: check(False,'parler a '+n)
        OPEN[0]=0
tour(NC,139,90,0,('Tibbets',)); tour(D1,99,71,0,('Abbott','Walt Briggs')); tour(D2,80,91,0,('Helen','Ott','Corrigan')); tour(D3,99,100,0,('Marjorie','Rose'))
go(D2,112,145,0); meet('Ruth',0); check(pick('What kind of work'),'work'); check(pick('All right'),'mission'); leave(); gv(200,1); go(CK,66,110,0); cmd(f'tele {h(100,110)} 0',wait=3); shot('e_tolui'); check('You' in (options()[1] or ''),'Tolui parle anglais'); OPEN[0]=1; pick('Enough'); pick('Leave now'); leave()
cmd('sets bocampba 1','sets boalertd 1'); go(PO,103,112,0); cmd(f'tele {h(106,98)} 0',wait=3); shot('e_drum'); check('Seven' in (options()[1] or ''),'le Khan au fut parle anglais'); OPEN[0]=1; pick('twenty soldiers'); OPEN[0]=1; leave(); OPEN[0]=0; cmd('sets bodanver 2','sets bokelvu_ 1','sets bokelsor 1','sets bostatkh 1','hours 1'); time.sleep(3); gv(252,1); tour(D2,112,84,0,('Harlan','Ruth','Helen'))
key('p',wait=2.5); shot('pip0'); cmd('click 380 507',wait=1.5); shot('pip1')
for k,y in enumerate((250,)): cmd(f'click 640 {y}',wait=1.2); shot(f'pip_{k}'); cmd('click 380 507',wait=.8)
key('Escape',wait=1); cmd('sets bofilcla 1','sets bosabord 1'); go(CC,70,121,0); time.sleep(3); key('i',wait=2); shot('sac'); key('Escape')
print('ECHECS',FAIL)
