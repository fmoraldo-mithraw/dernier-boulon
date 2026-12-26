import sys,os,glob; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Une conversation avec chaque personnage nomme, sur chaque carte et a chaque niveau. rencontres_b et rencontres_c jouent les deux autres tiers.
R=os.path.join(os.path.dirname(W),'..'); NAMES={}
for f in glob.glob(R+'/content/[0-9]*.txt'):
    for l in open(f,encoding='utf-8'):
        if l[0]=='@': q=[z.strip() for z in l[1:].split('|')]; NAMES[q[6] or q[1]]=q[0]
for n in ('Basile','Firmin','Odile','Nino','Josette','Léo'): NAMES[n]=n
M=[int(l.split()[1]) for l in open(R+'/work/acces.txt')]; first=min(M); ALL=[(m,0,None) for m in range(first,first+14)]+[(first,2,(75,111)),(first+1,1,(95,114)),(first+1,2,(92,106)),(first+9,1,(101,98)),(first+9,2,(100,110))]
k={'b':1,'c':2}.get(os.environ.get('PARTIE'),0)
if __name__=='__main__':
    new(); cmd('sets boaccuei 1','setg 680 3','setg 684 2','setg 681 1','sk 14 100','give 41 3000','stat 4 7'); seen=set()
    for m,e,at in ALL[k::3]:
        if at: go(m,*at,e)
        else: close(); cmd(f'goto {m} -1 {e}',wait=4)
        for n in sorted({p[0] for p in folk(e) if not p[3] and not p[4] and p[0] in NAMES}):
            if n in seen: continue
            t=len(log()); r=meet(n,e); o,b=options(); ok=bool(r and o)
            if ok and max(o)>1 and o[max(o)].rstrip().endswith('?'): print('!!! derniere reponse en question :',n,o[max(o)]); FAIL.append(n)
            print('   OK' if ok else '!!!',n,'carte',m,'niveau',e); ok or FAIL.append(n); seen.add(n); leave(); OPEN[0]=0
            if 'combat' in cmd('endcombat','heal',wait=.2).lower(): print('!!! combat apres',n)
    print(len(seen),'personnages :',', '.join(sorted(seen))); print('ECHECS',FAIL)
