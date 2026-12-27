import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from drv import *
# A jouer avec les cartes deja installees (test/anciens_postes.sh decors) : on visite chaque carte, on en sort, on y revient. Les decors de postes.txt
# doivent alors y etre poses par le script, un par un, et ceux qu'on enleve doivent avoir disparu.
MAPS={'BOULON2':(173,72,104),'RIVETS':(179,100,96),'ABRI47':(174,104,88)}
want={}; m=e=None
for l in open(os.path.join(HERE,'../../postes.txt'),encoding='utf-8'):
    l=l.split('#')[0].strip()
    if not l: continue
    if l[0]=='[': m,e=l.strip('[]').split(); continue
    p=l.split()
    if p[0]=='>' and m in MAPS: want.setdefault(m,[]).append(('+',2<<24|int(p[1]),int(p[4]),int(p[5]),int(e)))
    elif p[0] in '+-~_x' and m in MAPS:
        q=p[1].split(':'); want.setdefault(m,[]).append(('-' if p[0]=='x' else p[0],(int(q[0]) if len(q)>1 else 2)<<24|int(q[-1]),int(p[2]),int(p[3]),int(e)))
def there(pid,x,y,e): n=len(log()); cmd(f'use {h(x,y)} {e} {pid}',wait=.35); return 'nothing' not in log()[n:]
new()
for m,(n,x,y) in MAPS.items(): go(n,x,y,0)
go(183,80,99,0)
for m in MAPS: cmd('sets bopst'+m[:3].lower()+' 0',wait=.2)
for m,(n,x,y) in MAPS.items():
    go(n,x,y,0); cur=0; miss=[]
    for k,pid,a,b,lv in sorted(want[m],key=lambda z:z[4]):
        if lv!=cur: cmd('tele %d %d'%(h(x,y),lv),wait=1.2); cur=lv
        if k=='-' and pid&0xffffff in (67,622,884): continue   # un nouveau meuble peut remettre un bloc invisible au meme endroit
        if k=='-' and any(w[0]!='-' and w[1:]==(pid,a,b,lv) for w in want[m]): continue
        if there(pid,a,b,lv)!=(k!='-'): miss.append((k,pid>>24,pid&0xffffff,a,b,lv))
    print(('   OK ' if not miss else '!!! ')+m,'%d decors controles'%len(want[m]),'faux :',miss)
    if miss: FAIL.append(m)
go(173,95,101,0); shot('d_magasin'); go(179,106,118,0); shot('d_bar'); go(179,103,74,0); shot('d_iguane'); go(174,104,88,0); cmd('tele %d 1'%h(89,92),wait=1.5); shot('d_auguste')
print("ECHECS",FAIL)
