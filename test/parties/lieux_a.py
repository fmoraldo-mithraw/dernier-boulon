# Les neuf lieux et leur grand repere (src/Scenes.cs), vus en jeu : quatre endroits par carte, le nom de chaque repere, et les personnages a leur place.
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def lieu(nom,sets,cases,noms):
    print('===',nom); new(); cmd('xp 45000',*['sets '+v for v in sets]); go(num(nom),*cases[0],0); time.sleep(1.5); cmd('endcombat')
    for i,(x,y) in enumerate(cases):
        if i: cmd('tele %d 0'%h(x,y),wait=1.6)
        shot('li_%s%d'%(nom[:6],i))
    print([(p[0],p[1],p[2]) for p in folk(0) if not p[4]][:40]); k=len(log())
    for x,y,mot in noms: cmd('look %d 0 %d'%(h(x,y),S+1019),wait=.7); check(mot in log()[k:],'%s : %s'%(nom,mot)); k=len(log())
new(); W=os.environ.get('LIEUX') or os.path.basename(__file__).split('.')[0].partition('_')[2]
L={'a':[('pompe',('boalertd 1','bostatkh 3'),((62,110),(112,104),(126,108)),((126,102,'brune'),(118,100,'quatre pattes'))),('campkh',('bomiskha 1',),((60,110),(96,102),(106,80),(122,82)),((103,72,'autoroute sur'),)),('source',(),((60,112),(100,104),(114,102),(84,104)),((92,89,'fra'),(102,86,'froide'),(111,86,'mouill')))],
 'b':[('gue',(),((60,110),(88,104),(98,106),(114,108)),((90,95,'tient debout'),(106,94,'tient debout'))),('campos',('bochasse 1',),((62,110),(92,102),(106,106),(120,106)),((101,98,'camion'),)),('hameau',('bochasse 2',),((62,110),(78,112),(96,146)),((91,140,'pris leur nom'),))],
 'c':[('saltfr',('boveille 1',),((62,110),(90,104),(104,95),(116,108)),((101,81,'tout autour'),(125,104,'pompait'))),('freres',('boveille 3',),((62,110),(88,98),(102,98),(114,98)),((88,88,'fra'),(102,85,'deux trous'))),('gorge',('boveille 5',),((84,134),(98,122),(102,140)),((102,136,'viaduc'),))]}
for z in L[W or 'a']: lieu(*z)
print('ECHECS',FAIL)
