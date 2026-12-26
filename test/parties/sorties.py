import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Chaque carte exterieure : ou l'on arrive, ou menent ses grilles, et le retour. Les cases viennent de work/acces.txt, ecrit par la fabrication (Gates.cs).
P=[]
for l in open(os.path.join(os.path.dirname(W),'..','work','acces.txt')):
    a=l.split('|'); h0=a[0].split(); P.append((h0[0],int(h0[1]),int(h0[2]),int(h0[3]),[tuple(map(int,z.split())) for z in a[1:]]))
N={p[1]:p[0] for p in P}; PART=P[1::2] if os.environ.get('PARTIE')=='b' else P[0::2]   # sorties_b et voiture_b jouent l'autre moitie des cartes
def where():
    for _ in range(6):   # un premier chargement peut etre lent
        t=cmd('where',wait=0.3); m=re.findall(r'map (\d+) elev (\d+) tile (\d+)',t)
        if m: return tuple(map(int,m[-1]))
        time.sleep(1)
    return (0,0,0)
def test(ok,t): print('   OK' if ok else '!!!',t); ok or FAIL.append(t)
if __name__=='__main__':
    new(); cmd('setg 680 3','setg 684 2','stat 6 9')
    for name,no,start,car,outs in PART:
        cmd(f'goto {no} -1 0',wait=3); m,e,t=where(); test((m,t)==(no,start),f'{name} : arrivee en {199-t%200},{t//200}'); shot('s_'+name.lower())
        for tile,to,at in outs:
            if to<0:
                cmd(f'tele {tile} 0',wait=3); shot(f's_{name.lower()}_monde'); cmd('monde',wait=.3); ok='monde 1' in log()[-200:]; test(ok,f'{name} : la grille {199-tile%200},{tile//200} mene a la carte du monde')
                cmd(f'entre {no}',wait=3); m,e,t=where(); test((m,t)==(no,start),f'{name} : revenu par la carte du monde')
                if m!=no: cmd(f'goto {no} -1 0',wait=3)
            else:
                cmd(f'tele {tile} 0',wait=3); m,e,t=where(); test((m,t)==(to,at),f'{name} : a pied vers {N.get(m)} en {199-t%200},{t//200}'); shot(f's_{name.lower()}_vers_{N.get(m,0)}')
                back=[z for p in P if p[1]==to for z in p[4] if z[1]==no][0]; cmd(f'tele {back[0]} 0',wait=3); m,e,t=where(); test((m,t)==(no,back[2]),f'{name} : retour de {N[to]} en {199-t%200},{t//200}')
    print('ECHECS',FAIL)
