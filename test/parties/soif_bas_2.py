# (mode 2) La Soif, acte 1, sous la Station : galeries, vannes, robots, Tessa, le grand reservoir, l'eau claire, le verdict. MODE=1 : carte d'Ivo, Khans tues ; 2 : console piratee, Khans soignes, etage pas noye.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=int(os.environ.get('MODE') or re.search(r'soif_bas_?(\d)?',sys.argv[0]).group(1) or 1)
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,PO,CC=[number(n) for n in ('depot1','depot2','pompe','collec')]; N=f'b{MODE}_'
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def where():
    k=len(log()); cmd('where'); m=re.findall(r'map (\d+) tile (\d+) elev (\d)',log()[k:]) or re.findall(r'map (\d+)[^\n]*',log()[k:]); print('   ou :',m[-1] if m else log()[k:][:80]); return m[-1] if m else None
def beasts(e):                                  # plusieurs passages : ils marchent, et on en manque
    for _ in range(5):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(r'corpion|taupe|Fourmi|Rat|Porc|obot',q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=0.15)
    cmd('endcombat','heal'); time.sleep(.6)
new(); cmd('give 41 900','stat 4 8','stat 5 8'); [cmd(f'sk {k} 220') for k in (7,8,11,12,13,14)]
cmd('sets bomiskha 1','sets bocampba 3','sets bocamptu 1','sets boalertd 1','sets bostatkh 3','sets bosoif__ 1','sets boeaudep 2','sets bofoule_ 1','sets bomadpay 1','sets bokelvu_ 1')   # Keller a deja parle : il ouvrirait sa conversation pendant l'essai
go(PO,99,94,0); time.sleep(1); shot(N+'trappe'); usex(100,87,0,S+197,wait=5); w=where(); check(w is not None and str(CC) in str(w),'la trappe descend')
shot(N+'galerie'); print('  betes :',[(q[0],q[1],q[2]) for q in folk(0)]); beasts(0)
for x,y,n in ((90,120,'g1'),(98,108,'g2'),(124,106,'g3'),(98,93,'g4'),(74,79,'g5')): cmd('heal'); at(x,y,0,n)
if MODE==1: usex(72,79,0,S+642); shot(N+'ivo'); P('Déboutonner'); P('Prendre la carte')
usex(126,78,0,S+197,wait=4); w=where(); shot(N+'vannes'); beasts(1)
at(100,99,1,'turbine'); usex(110,80,1,S+815); shot(N+'pupitre'); P('carte de service' if MODE==1 else 'Convaincre la machine'); leave(); sfall('borobcol',1)
usex(120,119,1,S+641); shot(N+'bram'); P('Retenir'); usex(96,86,1,S+803); shot(N+'consigne'); leave()
usex(83,112,1,S+1019); shot(N+'rouge'); P('Tourner'); shot(N+'vapeur'); leave(); cmd('heal'); sfall('bovansq_' if False else 'bovanseq',0)
meet('Tessa',1); shot(N+'tessa'); P("Qu'est-ce qui vous"); P('Vous êtes vivante'); P('Des Khans sont pass'); P('coincés en bas'); P('Comment descend-on'); P("J'ai une autre question"); P('La voie est libre'); shot(N+'tessa2'); leave(); sfall('botessav',2)
usex(70,72,1,188); shot(N+'casier'); P('code de Tessa'); shot(N+'casier2'); leave()
usex(72,86,1,S+1019); P('Tourner'); leave(); usex(94,112,1,S+1019); P('Tourner'); leave(); usex(83,112,1,S+1019); P('Tourner'); shot(N+'turbine2'); leave(); sfall('bovannes',1)
usex(100,104,1,S+584,wait=4); where(); shot(N+'bas'); at(78,85,2,'lits')
cmd(f'tele {h(112,100)} 2',wait=2.5); shot(N+'reservoir'); meet('Orhan',2); shot(N+'orhan')
if MODE==1:
    P('Se battre'); leave(); time.sleep(1)
    for _ in range(14):
        for q in folk(2):
            if 'Khan' in q[0] or 'Orhan' in q[0]:
                if not q[3] and not q[4]: cmd(f'kill {h(q[1],q[2])} 2',wait=.2)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(3); sfall('bosabote',3)
else: P('Vous saviez'); P('Le laisser finir'); P('Celui qui tousse'); shot(N+'orhan2'); leave(); sfall('bosabote',1)
at(112,97,2,'reservoir2'); usex(110,88,2,S+835); shot(N+'futs'); P('Essuyer'); shot(N+'etiquette'); leave()
usex(88,79,2,128); shot(N+'caisse'); P("L'ouvrir"); shot(N+'lettre'); leave()
at(124,114,2,'claire'); usex(126,112,2,S+1019); P('Goûter'); shot(N+'goute'); leave(); sfall('bofilcla',1)
usex(70,102,2,S+139,wait=4); where(); usex(130,75,1,S+139,wait=4); where(); usex(68,118,0,S+139,wait=5); w=where(); check(w is not None and str(PO) in str(w),'on remonte a la Station')
go(D2,81,90,0); check(seen('Tessa'),'Tessa est rentree en ville'); meet('Tessa',0); shot(N+'tessa_ville'); leave(); meet('Samuel Ott',0); shot(N+'ott'); P('laver le réservoir'); leave()
meet('lène Darkwater',0); P("J'ai trouvé les fûts"); P('Défoliant'); shot(N+'verdict'); P("filet d'eau claire"); shot(N+'claire2'); P('Je trouverai'); sfall('bosoif__',2); gv(252,2)
at(109,81,0,'fin_place'); meet('Elias Corrigan',0); shot(N+'corrigan'); leave(); meet('Ruth Maddox',0); shot(N+'maddox'); leave()
print('ECHECS',FAIL)
