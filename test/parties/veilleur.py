# Le Veilleur : Caleb, les douilles, Saltfork et ses puits, les freres Tull, les trois lampes, la gorge, Josiah. 1 par la ruse, 2 par la force, 3 en vendant tout le monde.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE={'veilleur':1,'veilleur_2':2,'veilleur_3':3}.get(os.path.basename(__file__)[:-3],1); import math
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie2','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N='vei_'; PO,CK=number('pompe'),number('campkh')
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
D3,V1,V2,V3=[number(n) for n in ('depot3','saltfr','freres','gorge')]; N='ve%d_'%MODE
LIEU={k:tuple(int(z) for z in v.split(',')) for k,v in re.findall(r'(\w+)=(\d+,\d+)',re.search(r'veilleur lieux (.*)',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read())[1])}
def tuer(rx,e):
    for _ in range(4):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(rx,q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=.15)
    OPEN[0]=0; cmd('endcombat','heal'); cmd('hours 1'); time.sleep(3)
def aller(nom,e,x,y,vue=None):
    n=len(log()); cmd(f'tele {h(x,y)} {e}'); time.sleep(4); shot(N+(vue or nom.lower()))
    if '[REPLY]' in log()[n:]: OPEN[0]=1
    else: meet(nom,e)
def dit(t): return any(t in v for v in options()[0].values())
def lit(nom,e,pid,wait=1.5): x,y=LIEU[nom]; cmd(f'tele {h(x+1,y+1)} {e}',wait=.8); usex(x,y,e,S+pid,wait=wait)
def clic(nom,e,pid,wait=1.5): lit(nom,e,pid,wait)
new(); cmd('give 41 5000','stat 0 8','stat 5 9','stat 2 9','stat 4 8','stat 1 9','xp 90000','sk 14 220','sk 13 200','sk 12 160','sk 11 220','sk 8 220','sk 17 200','sk 0 200')
go(D3,80,127,0); time.sleep(2); shot(N+'atelier'); meet('Caleb Stroud',0); P('Vous n\'auriez pas du travail'); P('Disparu depuis quand'); P('Montrez-moi'); shot(N+'douilles'); P('rien laissé'); P('Je vais le chercher'); P('Qui le connaissait'); P('Je vais le voir'); leave(); sfall('boveille',1); gv(53,1); time.sleep(3); key('i'); time.sleep(1.5); shot(N+'sac'); key('Escape'); time.sleep(1)
if MODE==1:
    go(D2,130,117,0); meet('Samuel Ott',0); P('huit lettres'); P('Softlark'); P('Laissez-moi recommencer'); P('Saltfork'); P('A la pêche'); leave(); sfall('bohollis',0)
else: cmd(f'tele {h(103,97)} 0'); time.sleep(1); meet('Wade Hollis',0); shot(N+'hollis'); P('Racontez'); P('vendues'); P('calcul'); P('Je cherche un endroit'); P('Fort Salk'); P('réfléchir'); P('Saltfork'); P('Bien sûr'); leave(); sfall('bohollis',1)
sfall('boveille',2)
go(V1,62,110,0); time.sleep(2); shot(N+'saltfork'); purge(BETES,0)
clic('puitsA',0,450); P('Suivre la corde') if MODE!=2 else P('Remonter le seau'); leave(); clic('puitsB',0,383); P('Descendre'); leave(); clic('puitsC',0,993); shot(N+'puits'); P('Arracher'); P('Lire la lettre'); P('Tourner la page'); P('Plier'); sfall('boveille',3)
go(D3,80,127,0); meet('Caleb Stroud',0); P('une lettre pour vous'); P('Quels frères'); P('Ils ont existé'); P('Je cherche encore'); leave()
if MODE==1: cmd(f'tele {h(103,97)} 0'); time.sleep(1); meet('Wade Hollis',0); shot(N+'glisse'); P('Je ne vous ai pas parlé'); P('Sûrement'); leave(); sfall('bohollis',2)
go(V2,62,110,0); time.sleep(2); shot(N+'colline'); at(100,98,0,'tombes'); clic('trou',0,1019,4); check(ou()==(V2,1),'dans la mine : '+str(ou())); time.sleep(1); shot(N+'mine'); purge(BETES,1)
x,y=LIEU['telA']; at(x+2,y+3,1,'telephone'); clic('telA',1,1019); P('Dénuder'); P('Appeler'); shot(N+'sonne'); P('Raccrocher'); sfall('bosonner',1)
x,y=LIEU['ebA']; at(x+4,y,1,'eboulis'); cmd(f'use {h(x,y)} 1 {S+280}'); time.sleep(4); sfall('boeboula',1); shot(N+'passage'); cmd(f'tele {h(x+4,y)} 1'); time.sleep(1); bx,by=LIEU['telB']; cmd(f'tele {h(bx+3,by+3)} 1'); time.sleep(2); shot(N+'enoch'); clic('telB',1,1019); P("Reposer l'écouteur"); clic('bas',1,584,4); check(ou()==(V2,2),'au fond : '+str(ou())); purge(BETES,2)
x,y=LIEU['lampe']; at(x-1,y+4,2,'lampes')
if MODE==3: clic('lampe',2,1019); P('lampe grise'); P('La décrocher'); P('Tirer'); shot(N+'explosion'); P('Se relever'); sfall('bopagewh',2)
else:
    clic('lampe',2,1019); P('lampe de laiton'); P('La décrocher'); P('Tirer'); P('Respirer'); P('lampe de cuivre'); P('La décrocher'); P('Tirer'); P('Ne pas bouger'); P('lampe grise'); P('La décrocher'); P('Tirer'); P('Passer la grille'); sfall('bolampes',3)
x,y=LIEU['table']; at(x+2,y+3,2,'cachette'); clic('table',2,3)
if MODE!=3: P('Prendre la page'); P('Lire')
else: P('Ouvrir le cahier')
P('Tourner la page'); P('Garder'); sfall('boveille',4); clic('haut2',2,139,4)
if MODE==1: clic('hautB',1,139,4); check(ou()==(V2,0),'dehors par la mine d\'Enoch : '+str(ou())); go(D3,103,97,0); meet('Wade Hollis',0); P('page de comptes'); P('Le commandant décidera'); P('Le regarder partir'); sfall('bohollis',3)
else:
    clic('haut1',1,139,5) if False else None; x,y=LIEU['trou']; go(V2,x+4,y+3,0); time.sleep(4); shot(N+'embuscade'); aller('Corso',0,x+8,y+5,'corso')
    if MODE==2: P('Quarante. Vous'); P('Se battre'); tuer('guilde|Corso',0); sfall('boguilde',3)
    else: P('Et si je le vendais'); P('vrai chemin'); P('Les regarder'); sfall('bohollis',6)
go(V3,84,133,0); time.sleep(3); shot(N+'gorge'); purge('riffemort',0) if MODE!=1 else None
if MODE==1: cmd('sneak'); clic('vivres',0,401); P('Traîner'); P('Aller vers'); sfall('bogrifsu',1)
n=len(log()); cmd(f'tele {h(98,118)} 0'); time.sleep(4); shot(N+'combien'); OPEN[0]=1; check('[REPLY]' in log()[n:],'Eli demande'); P('Trente et un'); P('Reculer'); time.sleep(2); OPEN[0]=0; n=len(log()); cmd(f'tele {h(98,118)} 0'); time.sleep(4); OPEN[0]=1; P('je veille encore'); P('ne tire plus sur quoi'); P('Merci'); leave(); sfall('bomotpas',1); sfall('boveille',5)
go(V3,143,95,1); time.sleep(2); nx,ny=LIEU['nora']; at(nx+2,ny+4,1,'grotte'); meet('Nora Bell',1); P("C'est son fils"); P('Il fait des tables'); P('ne tire plus'); P('Personne n\'est monté'); P('Vous êtes restés'); P('Je monte'); leave()
clic('corde',0,1433,4); check(ou()==(V3,2),'sur la crete : '+str(ou())); time.sleep(1); shot(N+'crete'); x,y=LIEU['josiah']; at(x+3,y-2,2,'josiah'); time.sleep(5); sfall('bojosiah',1); sfall('boveille',6)
clic('carnet',2,3); P('Tourner les pages'); P('dernière page'); P('Prendre la douille'); sfall('bojosiah',2); k=len(log()); cmd(f'loot {h(x,y)} 2'); time.sleep(2); shot(N+'fouille'); key('Escape'); time.sleep(1)
r=re.search(r'item SNIPER (\d+)',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read()); cmd(f'give {r[1]} 1'); clic('carnet',2,3)
if MODE!=3: P('Tirer un coup'); shot(N+'coup'); P('Les regarder'); sfall('bocoupso',1)
else: leave()
go(V3,143,95,1); time.sleep(2); at(nx+2,ny+4,1,'grotte_apres'); meet('Nora Bell',1); P('à son poste'); P('La prendre'); leave()
if MODE==1:
    go(D3,80,127,0); meet('Caleb Stroud',0); shot(N+'verite'); P('Il est mort à son poste'); P('neuvième'); P('Personne ne doit savoir'); P('Je suis désolé'); leave(); sfall('bocalfin',3); gv(53,5)
if MODE==2:
    go(V3,96,117,0); time.sleep(4); check(seen('Wade Hollis'),'Hollis est la'); at(88,124,0,'assaut'); clic('meche',0,279); P("L'allumer"); shot(N+'mine_saute'); P('Baisser la tête'); time.sleep(4); cmd('hours 1'); time.sleep(2); sfall('bohollba',3); at(88,128,0,'apres')
    go(D3,80,127,0); meet('Caleb Stroud',0); P('Il est mort à son poste'); P('neuvième'); P('La crête est vide'); P('Quatre, et je veille'); leave(); sfall('bocalfin',1); gv(53,3); go(V3,84,133,0); go(D3,80,127,0); go(V3,100,100,2); time.sleep(2); shot(N+'caleb_crete'); check(seen('Caleb',2),'Caleb est sur la crete')
if MODE==3:
    go(V3,96,117,0); time.sleep(4); aller('Wade Hollis',0,90,129,'associe'); P('Rester dehors'); P("Compter l'argent"); sfall('bovendus',1); go(V3,143,95,1); time.sleep(2); at(nx+2,ny+4,1,'grotte_vide'); go(D3,80,127,0); meet('Caleb Stroud',0); P('Il gardait les trente'); P('Je l\'ai laissée entrer'); shot(N+'fin'); P('Sortir'); sfall('bocalfin',4); gv(53,6)
print('ECHECS',FAIL)
