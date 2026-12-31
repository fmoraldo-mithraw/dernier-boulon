# La Soif, actes 3 a 5 (mode 2). MODE=1 : l'abri libre (June et Martin apprennent tout, le Dirigeant avoue, les Khans ouvrent la porte, le traite) ; 2 : par la force (cadenas, gardes, tourelles, micro, bataille avec tous les allies, la porte a la Republique) ; 3 : le silence (eau acceptee, secret garde, Maddox renvoyee, puis on revient sur sa parole).
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=int(os.environ.get('MODE') or re.search(r'soif3_?(\d)?',sys.argv[0]).group(1) or 1)
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie3','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N=f't{MODE}_'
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
new(); cmd('give 41 3000','give 40 12','give 51 2','give 144 6','give 38 2','give 16 1','stat 4 8','stat 1 8','stat 0 8','xp 45000'); [cmd(f'sk {k} 230') for k in (3,7,8,9,10,11,12,13,14,15)]
cmd('sets bomiskha 1','sets bocampba 1','sets bocamptu 2','sets boalertd 1','sets bostatkh 1','sets bosoif__ 3','sets boeaudep 1','sets bofoule_ 1','sets boenqeau 1','sets boligne_ 1','sets bogrillv 1','sets bosarnai 2','sets botemfin 2','sets botemsor 3','sets boevades 1',*(['sets bokhalli 1'] if MODE<3 else []),*(['sets boprises 4'] if MODE==1 else []))
def libre(e): return ou()==(VT,e)
go(DH,86,94,0); time.sleep(1); usex(104,86,0,S+584); P('Dévisser' if MODE<3 else 'Appeler'); P('Entrer'); time.sleep(6); check(libre(1),'on entre par le conduit : '+str(ou())); OPEN[0]=1; shot(N+'martin')
check('revenu' in (options()[1] or '') or 'Vous' in (options()[1] or ''),'Martin parle le premier')
P('Je suis désol' if MODE<3 else 'Mentir'); P('Elle vous écrit' if MODE<3 else 'Racontez-moi'); P('vous lui répondez'); P('Prendre la lettre'); P('A plus tard'); leave(); gv(254,1)
at(118,118,1,'ada0'); meet('Ada',1); shot(N+'ada'); P('meurt de soif'); P('Et le troisième'); P('Vous avez une idée'); P('Je vais chercher'); leave(); at(98,92,1,'pompes'); at(124,86,1,'generateur'); at(76,106,1,'reserve'); at(78,121,1,'valises')
# l'ascenseur
def monte(texte,e): usex(99,109 if ou()[1]<2 else 105,ou()[1],S+421); P(texte); time.sleep(3); check(libre(e),texte+' : '+str(ou())); OPEN[0]=0
monte('Niveau 1',0); shot(N+'hall'); at(99,90,0,'cantine'); at(119,83,0,'cuisine'); at(72,92,0,'voyageurs'); at(75,118,0,'ecole'); at(120,93,0,'accueil'); at(125,117,0,'salon')
meet('June',0); shot(N+'june'); P("C'est un désert"); P('Qui choisit'); P('les lettres des autres'); P('mignon'); leave()
usex(69,82,0,S+1019); shot(N+'lettres'); P('comparer'.capitalize() if False else 'comparer deux'); shot(N+'lettres2'); leave(); sfall('boletvue',1)
at(134,91,0,'bureau'); meet('Oakes',0); shot(N+'oakes'); P('Par la porte'); shot(N+'oakes2'); P('Je plaisantais'); P("De l'eau"); P('Pourquoi'); P("D'accord. Personne"); shot(N+'accord'); leave(); sfall('bosoif__',4); gv(254,2)
monte('Niveau 3',2); shot(N+'logements'); at(80,83,2,'martin_chambre'); at(92,83,2,'famille'); at(103,85,2,'chambre_prete'); at(115,86,2,'june_chambre'); at(80,122,2,'ada_chambre'); at(104,122,2,'vance_chambre'); at(80,102,2,'infirmerie'); at(118,103,2,'enfants'); at(134,102,2,'jardin'); at(131,86,2,'maintenance')
if MODE==2: usex(133,86,2,S+140); P('Crocheter')
else:
    monte('Niveau 2',1); meet('Ada',1); P('Vous aviez commenc'); P('la même écriture'); shot(N+'cle'); leave(); monte('Niveau 3',2); usex(133,86,2,S+140); P("clé d'Ada")
sfall('bonivouv',1); P('Descendre'); time.sleep(6); check(ou()==(N4,0),'le niveau 4 : '+str(ou())); OPEN[0]=0; shot(N+'niveau4')
at(83,92,0,'garde'); meet('Vance',0); shot(N+'vance')
if MODE==2: P('Se battre'); purge('Garde|Vance|ourelle',0); sfall('bosecniv',3)
else: P("C'est Ada"); P('Laissez-moi passer'); leave(); sfall('bosecniv',1)
at(102,86,0,'bureau_lettres'); usex(102,81,0,S+1643); shot(N+'liste'); P('Prendre la liste'); leave(); at(116,86,0,'valises_rendues'); at(110,101,0,'couloir'); at(103,113,0,'sas'); usex(104,114,0,S+1019); shot(N+'sas2'); P('valise verte'); shot(N+'verte'); P('Compter'); leave(); sfall('bosasvu_',1)
usex(81,88,0,S+139); P('Remonter'); time.sleep(6); check(libre(2),'on remonte : '+str(ou())); OPEN[0]=0
if MODE==1:
    monte('Niveau 1',0); meet('June',0); P('Ne partez pas'); P('ne s\'ouvre pas'); shot(N+'june_sait'); leave(); monte('Niveau 2',1); meet('Martin',1); shot(N+'martin_sait'); P('ne s\'est jamais ouverte'); shot(N+'martin2'); leave(); sfall('bomarver',1)
    monte('Niveau 1',0); meet('Oakes',0); shot(N+'secret'); P('Cent soixante-quatre'); shot(N+'secret2'); P('June a rouvert'); time.sleep(3); shot(N+'aveu'); leave(); sfall('bosecret',4)
if MODE==2: monte('Niveau 1',0); usex(119,88,0,S+11); P('tout dire'); time.sleep(3); shot(N+'micro'); leave(); sfall('bosecret',3)
if MODE==3: monte('Niveau 1',0); meet('Oakes',0); P('Cent soixante-quatre'); P('Je ne dirai rien'); shot(N+'complice'); leave(); sfall('bosecret',1)
print('  gens',[(q[0],q[1],q[2]) for q in folk(0)])
# en ville
go(D2,81,90,0); time.sleep(1); at(108,78,0,'fontaine'); meet('lène Darkwater',0); shot(N+'maire'); P("Qu'est-ce qu'elle veut"); leave(); meet('Ruth Maddox',0); shot(N+'maddox'); P("Qu'est-ce que vous allez"); P('Vos hommes avec moi' if MODE==2 else 'Vos hommes dehors'); P("J'y vais" if MODE==2 else 'brouillard' if MODE==1 else 'Battez-vous une fois'); shot(N+'maddox2'); leave()
# le ravin
go(DH,86,94,0); time.sleep(2); at(100,98,0,'ravin'); print('  ravin',[(q[0],q[1],q[2]) for q in folk(0) if not q[3] and not q[4]]); cmd(f'tele {h(109,96)} 0',wait=3); shot(N+'jochi'); meet('Jochi',0)
if MODE==1: P('Je sais ce qu'); P('Les vivants'); time.sleep(3); shot(N+'porte'); leave(); sfall('bosiegev',1)
if MODE==2: P('Se battre'); time.sleep(4); shot(N+'bataille'); purge('Khan|Jochi',0) if False else [cmd(f'kill {h(q[1],q[2])} 0',wait=.15) for q in folk(0) if q[0] in('Khan','Jochi') and not q[3] and not q[4]]; cmd('endcombat','heal','hours 1'); time.sleep(2); sfall('bosiegev',3)
if MODE==3: P('Il y a des gens'); P('Je sais pourquoi'); P('tu fermes cette porte'); time.sleep(3); leave(); sfall('bosiegev',1)
go(DH,86,94,0); time.sleep(2); cmd(f'tele {h(108,101)} 0',wait=3); shot(N+'maddox_ravin'); meet('Ruth Maddox',0)
if MODE==1: P('Je vous propose un traité') if pick('Vous devriez savoir') and pick('Celle-là') is not None else None; shot(N+'traite'); P('la première phrase'); time.sleep(3); shot(N+'signe'); leave(); sfall('bofinsoi',4); gv(345,4)
if MODE==2: P('Vous. L'); time.sleep(3); shot(N+'rnc'); leave(); sfall('bofinsoi',1); gv(345,1)
if MODE==3: P('Personne. L'); P("C'est la raison"); time.sleep(3); leave(); sfall('bocampfi',4); go(D2,81,90,0); meet('lène Darkwater',0); shot(N+'maire_sait_pas'); P('Oui. Une fois par an'); P("J'y retourne"); leave(); sfall('bocampfi',0); go(VT,98,113,0); meet('Oakes',0); P("J'ai changé d'avis"); time.sleep(3); leave(); sfall('bosecret',4); go(D2,81,90,0); leave(); go(DH,86,94,0); time.sleep(2); cmd(f'tele {h(108,101)} 0',wait=3); meet('Ruth Maddox',0); P('Je vous propose un traité') ; P("Vous vouliez rentrer"); time.sleep(3); leave(); sfall('bofinsoi',4)
go(D2,81,90,0); meet('lène Darkwater',0); shot(N+'bilan'); P('Au revoir'); leave(); gv(254,3)
if MODE==1: go(VT,98,113,0); time.sleep(1); shot(N+'abri_libre'); go(D2,108,78,0); time.sleep(1); meet('June',0); shot(N+'june_libre'); leave()
print('ECHECS',FAIL)
