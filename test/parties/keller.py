# Simon Keller, le chimiste de l'Abri 48 : la Station, l'hopital, la ligne d'Ott, l'abri, son retour, ou la garnison.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=1; import math
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie3','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N='kel_'; PO,CK=number('pompe'),number('campkh')
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def ou():
    k=len(log()); cmd('where'); m=re.findall(r'map (\d+) elev (\d)',log()[k:]); return (int(m[-1][0]),int(m[-1][1])) if m else None
def purge(rx,e):
    for _ in range(6):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(rx,q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=.15)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(2)
def passe(x,y,e,vers): usex(x,y,e,S+(139 if vers[2] else 584),wait=4); check(ou()==vers[:2],f'passage {x},{y} -> {vers[:2]} : {ou()}'); OPEN[0]=0
BETES=r'Rat |ecko|corpion|cochon|taupe|ecko|riffemort|Fourmi'
new(); cmd('give 41 3000','stat 4 8','xp 45000','sk 14 230','sk 9 200','sets boalertd 1','sets bocampba 1','sets bostatkh 1','sets bodanver 2','sets bosoif__ 1','sets boeaudep 1'); n=len(log()); go(PO,105,100,0); cmd(f'tele {h(106,96)} 0'); time.sleep(5); shot(N+'station'); check(seen('Simon Keller'),'il est a la Station'); check('[REPLY]' in log()[n:],'il parle le premier'); OPEN[0]=1
P('Quels filtres'); P('Chez vous'); P('Un abri'); P('Pourquoi n'); P("derrière cette grille"); P('Qu\'est-ce que je fais de vous'); shot(N+'choix'); P('Il y a une docteure'); P('Le regarder partir'); sfall('bokelsor',1); sfall('bokeleau',1); time.sleep(2); check(not seen('Simon Keller'),'il est parti de la Station')
go(D1,102,78,0); time.sleep(2); shot(N+'hopital'); check(seen('Simon Keller'),"il est a l'hopital"); meet('Simon Keller',0); P('Continuez'); meet('Lena Abbott',0); P('un nouvel aide'); P("déjà beaucoup"); leave()
cmd('sets bosoif__ 2','sets boenqeau 1','sets boptcarr 1'); go(D2,130,117,0); meet('Samuel Ott',0); P('soleil du matin'); P('Tracez'); sfall('boligne_',1); leave()
cmd('sets bosoif__ 3','sets bogrillv 1'); go(VT,98,113,0); meet('Nathan Oakes',0); P('Par le conduit d'); P("De l'eau"); leave(); meet('Nathan Oakes',0); P('Simon Keller vous donne'); P('pas de barque'); leave(); sfall('booakkel',1)
meet('Ada Novak',1); P('comptez quoi'); P('Simon Keller est vivant'); shot(N+'ada'); P("J'irai voir"); sfall('boclequa',1)
go(N4,81,91,0); time.sleep(3)
if '[REPLY]' not in log()[-600:]: meet('Vance',0)
n=options()[0]; print(n); OPEN[0]=1; P("Celui de l'année dernière"); P("C'étaient des outils"); leave(); sfall('bosecniv',1)
cmd('sets bofinsoi 4','sets bosoif__ 5','sets bosecret 4'); go(VT,98,100,0); time.sleep(2); check(seen('Simon Keller'),"il est rentre a l'abri"); shot(N+'maison'); meet('Simon Keller',0); P("C'est mieux"); leave()
cmd('sets bofinsoi 0','sets bokelsor 2','sets bosoif__ 2'); go(D2,112,141,0); time.sleep(2); check(seen('Simon Keller'),'il est au poste'); shot(N+'poste'); print('ECHECS',FAIL)
