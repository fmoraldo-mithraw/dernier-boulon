import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from drv import *
from sorties import P,PART,N,where,test
# La voiture sur chaque carte : on arrive avec elle, elle est a sa place, avec son coffre ; on part a pied vers le quartier voisin, elle reste ; on repart avec elle.
CAR,TRUNK=33555441,455
def cars(pid=CAR):
    t=cmd(f'find {pid}',wait=.3); return [(int(a),int(b)) for a,b in re.findall(r'tile (\d+) elev (\d+)',t)]
def world(): cmd('monde',wait=.3); m=re.findall(r'monde (\d) en voiture (\d) voiture a (-?\d+)',log()); return tuple(map(int,m[-1]))
def enter(no): cmd(f'entre {no}',wait=3.5); where()
if __name__=='__main__':
    new(); cmd('setg 680 3','setg 684 2','stat 6 9','setg 18 1','setg 633 -1'); cmd('coffre'); cmd('car',wait=3); test(world()[:2]==(1,1),'sur la carte du monde, en voiture')
    for name,no,start,car,outs in PART:
        enter(no); m,e,t=where(); test((m,t)==(no,start),f'{name} : arrive en voiture en {199-t%200},{t//200}')
        c=cars(); test(c==[(car,0)],f'{name} : une seule voiture, en {199-car%200},{car//200} ({c})'); k=cars(TRUNK); test(len(k)==1,f'{name} : un seul coffre ({k})'); shot('c_'+name.lower())
        for tile,to,at in outs:
            if to<0: continue
            cmd(f'tele {tile} 0',wait=3); test(where()[0]==to and not cars(),f'{name} : pas de double a {N[to]}')
            back=[z for p in P if p[1]==to for z in p[4] if z[1]==no][0]; cmd(f'tele {back[0]} 0',wait=3); test(cars()==[(car,0)],f'{name} : la voiture attend au retour')
        gone=[z for z in outs if z[1]<0][0]; cmd(f'tele {gone[0]} 0',wait=3); w=world(); test(w[:2]==(1,0),f'{name} : parti a pied {w}'); enter(no); test(cars()==[(car,0)],f'{name} : toujours la, revenu a pied')
        cmd(f'tele {start} 0',wait=.5); cmd(f'use {car} 0 {CAR}',wait=4); w=world(); test(w[:2]==(1,1),f'{name} : reparti en voiture {w}')
    enter(PART[0][1]); test(len(cars())==1,'elle suit jusqu au bout'); no=PART[-1][1]; cmd(f'goto {no} -1 0',wait=3); test(not cars(),'l ancienne place est vide')
    print('ECHECS',FAIL)
