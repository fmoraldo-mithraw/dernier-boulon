# Depotville : le fonctionnaire du bureau de Tandi, puis les trois quartiers et leurs passages.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'\b',maps).group(1))
N,D1,D2,D3=number('ncr2'),number('depot1'),number('depot2'),number('depot3'); print('cartes',N,D1,D2,D3)
new(); go(N,140,88,0); time.sleep(2); p=folk(0); check(any('Tibbets' in str(q[0]) for q in p),'Tibbets est dans le bureau de Tandi'); shot('dep_tandi')
meet('Tibbets',0); shot('dep_tibbets'); pick("Qu'est-ce qui se passe"); shot('dep_eau'); pick('Je peux passer voir'); shot('dep_accord'); leave()
for n,m,x,y in (('dep_1a',D1,92,136),('dep_1b',D1,100,112),('dep_1c',D1,104,84),('dep_2a',D2,108,84),('dep_2b',D2,82,114),('dep_2c',D2,80,100),('dep_2d',D2,85,133),('dep_2e',D2,125,119),('dep_3a',D3,100,110),('dep_3b',D3,100,98),('dep_3c',D3,112,146)): go(m,x,y,0); time.sleep(1.5); shot(n)
def where():
    for _ in range(6):
        m=re.findall(r'map (\d+) elev (\d+) tile (\d+)',cmd('where',wait=0.3))
        if m: return int(m[-1][0]),int(m[-1][2])
        time.sleep(1)
    return 0,0
# les passages de Fallout 1, dans les deux sens, puis la carte du monde
for a,tile,b,at in ((D1,7485,D3,28918),(D3,29734,D1,12685),(D3,11071,D2,30108),(D2,30918,D3,17269)):
    cmd(f'goto {a} -1 0',wait=3); cmd(f'tele {tile} 0',wait=3); w=where(); check(w==(b,at),f'passage {a} vers {b} : {w}')
for a,tile in ((D1,29926),(D2,9102)):
    cmd(f'goto {a} -1 0',wait=3); cmd(f'tele {tile} 0',wait=3); cmd('monde',wait=.3); check('monde 1' in log()[-200:],f'la sortie de {a} mene a la carte du monde')
    if a==D1: shot('dep_monde')
    cmd(f'entre {D1}',wait=3); check(where()[0]==D1,'on revient a Depotville par la carte du monde')
print('ECHECS',FAIL)
