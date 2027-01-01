# Difficulte des combats : trois personnages types, trois niveaux, chaque combat joue plusieurs fois par le banc (commande "auto"). BAG=nom,nom NIV=5,10,15 FOIS=3
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import drv,io,contextlib
def q(*a,**k):
    with contextlib.redirect_stdout(io.StringIO()): return cmd(*a,**k)
src=open('src/Trials.cs',encoding='utf-8').read(); M={'BOULON2':173,'ABRI47':174,'BONENT':175,'VISAVIS':176,'PROVID':177,'PEAGE':178,'RIVETS':179,'ZERO':180,'PASENC':181,'BUNKER':182,'NEUFCENT':183,'RELAIS':184,'AVANT':185,'EGLISE':186,'FOND1':188,'KERMES2':190,'POMPE':198,'CAMPKH':199,'COLLEC':200}
B={}
for b in re.findall(r'new Band\{(.*?)\}\}[,;}]',src,re.S):
    g=lambda k,d=0:(re.search(k+r'="?(\w+)',b) or [0,d])[1]
    who=[(int(m[0]),int(m[1]),m[3].strip('"').replace('Suits.Woman','nmprmb').replace('Suits.Man','nmjmpb'),*map(int,m[4:9])) for m in re.findall(r'\((\d+),(\d+),(\d+),([\w."]+),(\d+),(\d+),(\d+),(\d+),(\d+)\)',b)]
    if not who: continue
    x,y=who[0][:2]; B[g('Key').lower()]=dict(map=M.get(g('Map'),0),e=int(g('E')),at=(x-7,y+2),who=who)
S=lambda m,at,team,e=0,sets=(),r=0:dict(map=m,e=e,at=at,team=team,sets=sets,r=r)
B.update(embuscade=S(182,(80,112),237,0,('sets boembus_ 1',)), relais=S(184,(96,112),235), avant=S(185,(92,108),236), corde=S(180,(87,102),236,0,('sets bocompte 2','sets bojeudi_ 1','days 4')), poste1=S(191,(76,112),235), poste2=S(192,(76,110),235), poste3=S(193,(78,110),235), fanfare=S(186,(70,116),0), colosse=S(190,(100,100),244), loyal=S(190,(100,100),241), bunker=S(182,(99,110),236,2), abri=S(174,(111,100),232,1), peage=S(178,(90,100),235))
P={ # caracteristiques, armes legeres visees, equipement par niveau : armure, arme, munition, soins, super soins
 'combat':dict(st=(6,7,6,4,5,8,6),sk={5:90,10:130,15:165},eq={5:(1,9,29,4,0),10:(2,23,35,6,0),15:(17,23,35,8,2)}),
 'parole':dict(st=(5,6,4,9,8,6,6),sk={5:45,10:60,15:80},eq={5:(74,8,29,4,0),10:(1,18,31,6,0),15:(2,241,34,8,2)}),
 'ombre':dict(st=(5,8,4,4,6,9,7),sk={5:60,10:85,15:110},eq={5:(74,8,29,4,0),10:(1,10,34,6,0),15:(380,143,34,8,2)})}
if os.environ.get('SUPER'): P['combat']['eq'][15]=(3,23,35,8,2); P['combat']['st']=(9,8,8,4,5,9,8)          # un joueur de fin de partie, en superarmure (Khans)
ARME={(0,94):(8,30),(0,15):(9,30),(1,15):(9,30),(2,15):(16,38),(0,115):(6,0),(1,115):(6,0),(2,115):(6,0)}
XP={5:10000,10:45000,15:105000}
def prepare(p,n):
    d=P[p]; armor,gun,ammo,st,su=d['eq'][n]
    q(*['stat %d %d'%(i,v) for i,v in enumerate(d['st'])],'xp %d'%XP[n],wait=.4)
    t=q('sk 0 0',wait=.2); base=int(re.search(r'skill 0 = (-?\d+)',t)[1]); q('sk 0 %d'%max(0,d['sk'][n]-base),'give %d 1'%gun,'give %d %d'%(ammo,6),'give 40 %d'%st,*(['give 144 %d'%su] if su else []),wait=.3)
    q('porte 0 %d'%armor,'arme 0 %d'%gun,'heal',wait=.5)
def une(name,b,p,n,slot=None):
    if 'who' in b:
        k=0 if n<8 else 1 if n<14 else 2; q(*['cree %d %d %d %d %d %d %d %s'%(w[3+k],w[0],w[1],b['e'],249,*ARME.get((k,w[6]),(w[6],w[7])),w[2]) for w in b['who']],wait=.5); team=249
    else: team=b['team']
    q('tele %d %d'%(h(*b['at']),b['e']),wait=.6); prepare(p,n); t=q('auto 900 127 %d'%P[p]['eq'][n][2],wait=.3); a=re.search(r'auto pv (-?\d+) ca (\d+) pa (\d+)',t)
    q('vite 12',wait=.1); mark=len(log()); t=q('bagarre %d %d'%(team,b.get('r',0)),wait=.3); e=re.search(r'bagarre (\d+)',t); r=None
    for _ in range(330):
        time.sleep(.3); r=re.search(r'BATAILLE (\w+) tours (\d+) pv (-?\d+)/(\d+) soins (\d+) restent (\d+)',log()[mark:])
        if r: break
    q('vite 1',wait=.1); return (e and e[1],a and a.groups(),r and r.groups())
names=[x for x in os.environ.get('BAG','impati').split(',') if x]; fois=int(os.environ.get('FOIS','3')); niv=[int(x) for x in os.environ.get('NIV','5,10,15').split(',')]
def pret(b):
    new(); go(b['map'],b['at'][0],b['at'][1],b['e'])
    if b.get('sets'): q(*b['sets'],wait=1); go(173,100,100,0); go(b['map'],b['at'][0],b['at'][1],b['e'])
    q('garde 5',wait=2)
for name in names:
    b=B[name]; pret(b)
    for n in niv:
        for p in P:
            l=[]
            for k in range(fois):
                for essai in (0,1):
                    try: q('reprend 5',wait=2); r=une(name,b,p,n)
                    except Exception as x: r=None
                    if r and r[2]: break
                    print('  relance',name,n,p,r,flush=True); pret(b)
                l.append(r or (None,None,None))
            g=[r for _,_,r in l if r]; print('RES %-10s niv %2d %-7s ennemis %s : gagnes %d/%d, pv %s, tours %s, soins %s'%(name,n,p,l[0][0],sum(r[0]=='GAGNEE' for r in g),len(g),['%s/%s'%(r[2],r[3]) for r in g],[int(r[1]) for r in g],[int(r[4]) for r in g]),flush=True)
print('ECHECS',FAIL)
