# Le terminal de securite, a l'entree du bureau du Directeur (BOTERMG) : les tourelles arretees, puis retournees contre lui.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432; N='to_'
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
F2=int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*fond2\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def P(t): check(pick(t),'reponse : '+t[:50])
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def gens(): return [q for q in folk(1) if not q[3] and not q[4]]
def teams():
    n=len(log()); cmd('who 1',wait=1.2); return re.findall(r'\((\d+),(\d+)\) dead (\d) hidden (\d) team (\d+)',log()[n:])
def tourelles(t=None): return [q for q in teams() if (int(q[0]),int(q[1])) in ((125,125),(130,131),(125,137),(129,137)) and q[2]=='0' and (t is None or int(q[4])==t)]
def vie():
    n=len(log()); cmd('who 1',wait=1.2); m=re.findall(r'Directeur tile \d+ \((\d+),(\d+)\) dead (\d) hidden \d team \d+ hp (-?\d+)',log()[n:]); return int(m[-1][3]) if m else None
def pret():
    new(); cmd('stat 4 9','stat 2 9','xp 60000','heal'); [cmd(f'sk {k} 200') for k in (12,13)]; go(F2,118,131,1); time.sleep(1)
pret(); check(len(tourelles(242))==4,'quatre tourelles, dans son equipe'); cmd(f'tele {h(119,131)} 1'); time.sleep(1); shot(N+'entree')
usex(120,129,1,S+815); shot(N+'terminal'); P('Contourner'); 
if not any('Ouvrir le menu' in v for v in options()[0].values()): print('   rate, on signe'); leave(); cmd('sets bodelmas 1'); usex(120,129,1,S+815); P('Signer')
P('Ouvrir le menu'); P('Supprimer'); P('Fermer'); sfall('botouret',1)
cmd('look %d 1'%h(125,125)); usex(120,129,1,S+815); P('finalement'); P('Whitlock'); P('abandonn'); P('corps'); P('badge'); shot(N+'badge'); P('Fermer la session'); sfall('botouret',2); time.sleep(3)
check(len(tourelles(0))==4,'elles ont change de camp'); meet=next(((q[1],q[2]) for q in gens() if 'Directeur' in q[0]),None); check(meet is not None,'il est la'); talk(meet[0],meet[1],1)
P("C'est termin"); shot(N+'signe'); P('Te battre'); time.sleep(4); shot(N+'combat'); k=len(log())
for i in range(14):          # on passe son tour : ce sont elles qui travaillent
    cmd('heal',wait=.2); key('space',wait=2.2)
    if i==3: shot(N+'combat2')
    if 'gets' in log() and re.search(r'Directeur.*(meurt|mort|tu)',log()[k:]): break
print('   ce qui se dit :'); [print('     ',l[:150]) for l in log()[k:].split('\n') if 'Directeur' in l or 'ourelle' in l][:0]
n=len(log()); cmd('gets bodesmor'); m=re.findall(r'bodesmor = (-?\d+)',log()[n:]); v=vie(); print('   vie du Directeur : 210 ->',v); check(v is not None and v<210,'les tourelles tirent sur le Directeur'); print('   mort du Directeur :',m); shot(N+'apres')
# sa mort : il doit rester sur sa case
cmd('endcombat','heal'); time.sleep(1); meet=next(((q[1],q[2]) for q in gens() if 'Directeur' in q[0]),None)
if meet:
    cmd(f'tele {h(meet[0]-4,meet[1]+4)} 1',wait=1); shot(N+'avant_mort'); cmd('kill %d 1'%h(*meet),wait=.2)
    for i in range(6): shot(N+'mort_%d'%i)
time.sleep(1); shot(N+'corps')
print('ECHECS',FAIL)
