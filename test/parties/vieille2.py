import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# A jouer avec les cartes deja installees (test/anciens_postes.sh vieille2) : les nouveaux personnages, la trappe et le quatrieme bouton rejoignent une partie deja commencee.
S=33554432
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def names(e): return [str(p[0]) for p in folk(e)]
def at(): n=len(log()); cmd('where',wait=1); m=re.findall(r'map (\d+) elev (\d) tile (\d+)',log()[n:]); return tuple(int(z) for z in m[-1]) if m else (0,0,0)
def said(t,n): return t in log()[n:]
new()
P0=((174,104,88),(177,102,102),(182,96,108),(184,99,102),(175,100,112))
for m,x,y in P0: go(m,x,y,0)          # premiere visite, avec les vieilles cartes
before={m:sum(len(names(e)) for e in ((0,1,2) if m in (174,182) else (0,))) for m,x,y in P0}
# les cartes installees ont deja ces personnages : la nouvelle version ne doit pas les ajouter une deuxieme fois
for m,who,levels in ((174,'dilon',(0,1,2)),(177,'Hilaire',(0,)),(182,'obald',(0,1,2)),(184,'mi',(0,))):
    x,y=[(a,b) for k,a,b in P0 if k==m][0]; go(m,x,y,0); found=[]
    for e in levels:
        if e: cmd('tele %d %d'%(h(101,86),e),wait=1)
        found+=[n for n in names(e) if who in n]
    print(m,found); check(len(found)>=1,'%d : %s a rejoint la partie'%(m,who)); check(len(found)==1 or who=='mi','%d : une seule fois'%m)
go(173,66,110,0); check(sum('Suzon' in n for n in names(0))==1,'Suzon est venue dans une ville deja visitee'); go(174,103,100,0); shot('w_porte')
go(175,100,112,0); n=len(log()); usex(106,111,0,S+197); check('nothing' not in log()[n:],'la trappe est la'); shot('w_trappe'); leave(); OPEN[0]=0
cmd('setg 685 12','sets boacces_ 2','days 1'); go(177,102,102,0); cmd('days 9'); n=len(log()); go(175,100,112,0); check(said('BIEN RECU',n),'la lettre')
go(174,104,88,0); usex(95,69,0,S+421); pick('Le quatri'); pick('Appuyer'); time.sleep(5); OPEN[0]=0; check(at()[0]==188,'le quatrieme bouton'); shot('w_n4')
print("ECHECS",FAIL)
