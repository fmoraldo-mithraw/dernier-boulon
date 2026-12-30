# La chasse aux derniers Khans : le panneau, Maddox, le camp des os, Trois-Citernes et sa grange, le motel et sa piscine, la grotte, les trois capitaines, Togoril.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=1; import math
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie3','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N='cha_'; PO,CK=number('pompe'),number('campkh')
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
K1,K2,K3,K4=[number(n) for n in ('campos','hameau','motel','repaire')]
LIEU={k:tuple(int(z) for z in v.split(',')) for k,v in re.findall(r'(\w+)=(\d+,\d+)',re.search(r'chasse lieux (.*)',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read())[1])}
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
new(); cmd('give 41 9000','stat 5 9','stat 2 8','stat 1 9','xp 120000','sk 14 260','sk 9 260','sk 11 200','sk 0 200','sets bosoif__ 5','sets bofinsoi 1','sets bocampba 1','sets boalertd 1','sets bomadpay 1','sets bosiegev 1','sets bopormad 1')
go(D1,95,131,0); time.sleep(5); shot(N+'casques'); OPEN[0]=1; P('encore des Khans'); P("J'y vais"); go(D2,112,141,0); meet('Ruth Maddox',0); P('trois casques'); P('Envoyez la garnison'); shot(N+'maddox'); P("jusqu'au dernier"); P('Les prendre'); sfall('bochasse',1); gv(352,1); leave()
go(K1,62,110,0); time.sleep(2); shot(N+'os_entree'); aller('Bayan',0,100,108,'os_feu'); P('Alors pourquoi'); P('Où est Togoril'); P('Se battre'); tuer('Khan|Bayan',0); sfall('boossekh',3); lit('carte',0,1019); shot(N+'os_carte'); P("Noter l'endroit"); sfall('bochasse',2)
go(K2,62,110,0); time.sleep(2); shot(N+'hameau'); x,y=LIEU['grange']; at(x-3,y+1,0,'grange'); cmd(f'skill {h(x,y)} 0 9'); time.sleep(2); sfall('bootages',1); aller('Checheg',0,108,106,'rue'); P('La grange est vide'); P('Il te reste un puits'); P('ne paiera personne')
if any('Prendre la cl' in v for v in options()[0].values()): P('Prendre la clé'); P('La garder')
else: P('Se battre'); tuer('Khan|Checheg',0); lit('cle',0,3); P('Prendre la clé')
sfall('bochasse',3); time.sleep(2); shot(N+'hameau_apres')
go(K3,56,120,0); time.sleep(2); shot(N+'motel_entree'); at(120,118,0,'dinosaure'); at(90,109,0,'piscine'); lit('registre',0,3); P('Tourner la page'); P('Reposer'); aller('Dorj',0,82,101,'dorj'); P('Quelles bêtes'); P('perdu vos doigts'); P("achète ce sifflet"); P('Marché conclu'); shot(N+'sifflet'); P('Et la piscine'); P('combien sont passés'); P("Ouvrez. J'y vais"); sfall('boareneb',1); cmd(f'tele {h(96,99)} 0'); time.sleep(4); shot(N+'arene'); tuer('Griffemort',0); sfall('boareneb',2); leave(); meet('Dorj',0); P('Aller au trou'); sfall('bomotekh',1)
key('i'); time.sleep(1.5); shot(N+'sac'); key('Escape'); time.sleep(1); lit('trou',0,584,wait=5); check(ou()==(K4,0),'sous le motel : '+str(ou())); time.sleep(2); shot(N+'galeries')
o=[z for z in folk(0) if 'Odval' in z[0]]; check(bool(o),'Odval garde le grillage')
if o: aller('Odval',0,o[0][1]+3,o[0][2]+1); P('Montrer le sifflet'); shot(N+'grillage'); P('Passer'); sfall('boguetkh',1); leave()
x,y=LIEU['fil']; at(x+3,y+1,0,'fil'); cmd(f'skill {h(x,y)} 0 11'); time.sleep(2); print(log()[-300:]); lit('bas0',0,584,wait=4); check(ou()==(K4,1),'premier sous-sol : '+str(ou())); shot(N+'capitaines')
check(len([z for z in folk(1) if 'Khan du repaire' in z[0]])>=9,'des Khans vivent en bas')
for nom,t in (('Bataar',('accord pour la grille','Boire','Ramasser la clé')),('Narantsetseg',('Pourquoi suivre','et il l',)),('Kuchlug',('On joue quoi','plombés','Lui rendre'))):
    q=[z for z in folk(1) if nom in z[0]]; check(bool(q),'il y a '+nom)
    if not q: continue
    aller(nom,1,q[0][1]+3,q[0][2]+2)
    for z in t: P(z)
    if nom=='Narantsetseg':
        if any('Celui qui descend' in v for v in options()[0].values()): P('Celui qui descend')
        if any('Se battre' in v for v in options()[0].values()): P('Se battre'); tuer('Khan|Naran',1); cmd('sets bonarans 3')
    leave()
for v,n in (('bobataar',1),('bokuchlu',1)): sfall(v,n)
cmd('sets bonarans 1'); lit('bas1',1,584,wait=4); check(ou()==(K4,2),'la salle de Togoril : '+str(ou())); time.sleep(2); x,y=LIEU['togoril']; aller('Togoril',2,x+7,y+3)
P("était votre ordre"); P('Et ces bêtes'); P("s'arrête aujourd"); shot(N+'rayures'); P('deux coups longs'); sfall('bozebcal',1); P('Rien que nous'); time.sleep(3); shot(N+'combat'); tuer('Togoril|Garde',2); sfall('botogori',3); sfall('bochasse',5); gv(352,2); shot(N+'fini')
lit('haut2',2,139,wait=4); check(ou()==(K4,1),'on remonte : '+str(ou())); go(D2,112,141,0); meet('Ruth Maddox',0); P('Togoril est mort'); sfall('bochasse',6); shot(N+'paie'); leave(); print('ECHECS',FAIL)
