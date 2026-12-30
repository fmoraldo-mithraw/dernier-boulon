# Le Directeur tire-t-il ? Sans ses tourelles, puis elles sans lui : la vie du joueur doit baisser, et on photographie les gestes.
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def vie():
    n=len(log()); cmd('hp',wait=.4); m=re.findall(r'hp (-?\d+)',log()[n:]); return int(m[-1]) if m else None
def tours(nom,combien,pose=''):
    pertes=[]; k=0
    for t in range(combien):
        cmd('heal',wait=.3); a=vie(); key('space',wait=.05)
        for i in range(15): shot('%s_%d_%d'%(nom,t,i)); k+=1
        time.sleep(2.5); b=vie(); pertes.append((a,b))
    print(nom,pertes); check(any(a and b is not None and b<a for a,b in pertes),nom+' : le joueur est touche'); return pertes
F2=num('fond2'); new(); cmd('xp 120000','stat 2 10','stat 5 1','heal','sets botourpo 1'); go(F2,118,131,1); cmd('tele %d 1'%h(134,134),wait=1); shot('dt_avant')
n=len(log()); cmd('bagarre 242 40',wait=1.5); tours('dt',5); print([l[:200] for l in log()[n:].split('\n') if 'Directeur' in l or 'MSG' in l][:20])
print('=== les tourelles du bunker, elles aussi'); new(); cmd('xp 120000','stat 2 10','stat 5 1','heal'); go(num('bunker'),82,108,0); time.sleep(1); shot('dt_tour_avant')
n=len(log()); cmd('bagarre 236 60',wait=1.5); tours('dtt',3); print([l[:200] for l in log()[n:].split('\n') if 'MSG' in l][:20]); print('ECHECS',FAIL)
