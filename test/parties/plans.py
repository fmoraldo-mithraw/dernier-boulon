# Les plans de ville (tools/plans.py) : on sort par une grille, T ouvre le plan, un chiffre entre dans un quartier. Les entrees cachees n'y sont qu'apres une premiere visite.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sorties import *
by={p[0].upper().replace('.MAP',''):p for p in P}; maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(n): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
SORTIR=[z[0] for z in by['BOULON2'][4] if z[1]<0][0]; SORTIE={'DEPOT1':(199-73)+149*200,'DEHORS':(199-134)+90*200}   # ces deux cartes ne viennent pas de Gates.cs
def va(c,wait=3):                          # et on ferme la conversation de qui nous interpelle a l'arrivee
    n=len(log()); cmd(c,wait=wait); time.sleep(.5)
    if '[REPLY]' in log()[n:]: OPEN[0]=True; leave()
    cmd('endcombat')
for name,others in (('BOULON2',['RIVETS']),('VISAVIS',['ZERO']),('PROVID',['PASENC']),('DEPOT1',['DEPOT2','DEPOT3']),('BONENT',['STATION']),('BUNKER',[]),('DEHORS',['ABRI48']),('MOTEL',['REPAIRE'])):
    if os.environ.get('LIEU') and name!=os.environ['LIEU']: continue
    if name in by: _,no,start,car,outs=by[name]; out=[z[0] for z in outs if z[1]<0][0]
    elif name in SORTIE: no=number(name); out=SORTIE[name]
    else: print('!!! pas de sortie connue :',name); FAIL.append(name); continue
    new(); cmd('setg 680 3','setg 684 2','stat 6 9')
    if name=='DEHORS': cmd('sets bosoif__ 5','sets bofinsoi 1','sets bosiegev 3')   # l'Abri 48 n'est sur le plan qu'une fois l'histoire finie
    for o in others: va(f'goto {number(o)} -1 0')
    for k,o in enumerate([None]+others):
        va(f'goto {by["BOULON2"][1]} -1 0'); cmd(f'tele {SORTIR} 0',wait=3); va(f'entre {no}'); cmd(f'tele {out} 0',wait=3); key('t',wait=1.5); n=len(log())   # par la carte du monde : c'est elle qui place le joueur sur la ville
        if o is None: shot('plan_'+name.lower())
        key(str(k+1),wait=3); m,e,t=where(); test(m==(no if o is None else number(o)),f'{name} : le plan mene a {o or "la premiere entree"} ({m}, niveau {e}, {199-t%200},{t//200})')
        if o: shot('plan_'+o.lower())
        if '[REPLY]' in log()[n:]: OPEN[0]=True; leave()
        cmd('endcombat')
print('ECHECS',FAIL)
