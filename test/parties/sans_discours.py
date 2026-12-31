# Les voies sans Discours de La Soif, une par une, avec les competences qu'il faut et 10 en Discours : sans_discours:a, sans_discours:b.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
os.environ.setdefault('MODE','1'); s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'soif3.py'),encoding='utf-8').read(); exec(s[:s.index("BETES=r")])
QUI=os.environ.get('NOM','sans_discours').split('_')[-1]
PO,CK,K1=[number(n) for n in ('pompe','campkh','campos')]
TOUS=('sets bomiskha 1','sets bocampba 1','sets bocamptu 2','sets boalertd 1','sets bostatkh 1','sets bosoif__ 3','sets boeaudep 1','sets bofoule_ 1','sets boenqeau 1','sets boligne_ 1','sets bogrillv 1','sets bosarnai 2','sets botemfin 2','sets botemsor 3','sets boaccord 1','sets bonivouv 1')
def neuf(*sets,tous=True): new(); cmd('stat 1 9','stat 6 9'); [cmd(f'sk {k} 230') for k in (6,7,8,9,10,11,12,13,15,17)]; cmd('sk 14 10'); cmd(*((TOUS if tous else ())+sets),wait=.6)
def voie(nom,carte,x,y,qui,chemin,var,v,e=0):
    print('=== '+nom); go(carte,x,y,e); time.sleep(2); meet(qui,e); print('   ',options()[1])
    for c in chemin: P(c)
    shot('sd_'+nom); time.sleep(1.5); leave(); cmd('endcombat'); sfall(var,v)
if QUI in ('discours','a'):
    neuf('sets bomiskha 1','sets boeaudep 0',tous=False); voie('tolui',CK,100,110,'Tolui',('traces des mules',),'bocampba',1)
    neuf('sets bomiskha 1','sets bocampba 1','sets bocamptu 2','sets boalertd 1','sets boeaudep 0',tous=False); voie('fut',PO,104,99,'Khan au f',('Vos gants',),'bostatkh',1)
    neuf('sets bofoule_ 0','sets boeaudep 2','sets bosoif__ 1','sets boenqeau 0','sets bosarnai 0','sets botemfin 0','sets botemsor 0'); voie('foule',D2,109,120,'Harlan',('Verser sa cruche',),'bofoule_',1)
    neuf('sets bosoif__ 5','sets bocasque 1','sets bochasse 1'); voie('plaques',K1,100,108,'Bayan',('trois plaques',),'boossekh',1)
if QUI in ('discours','c'):
    neuf('sets bosoif__ 4','sets bosasvu_ 1','sets bosecret 4'); go(DH,86,94,0); time.sleep(1); go(D2,81,90,0); voie('meche',DH,109,96,'Jochi',('Couper la m',),'bosiegev',1)
if QUI in ('discours','b'):
    neuf('sets bosasvu_ 1'); go(VT,134,91,0); voie('lettre',VT,134,91,'Oakes',('Cent soixante-quatre','la lettre commenc'),'bosecret',4)
    neuf(); voie('boitier',N4,83,92,'Vance',("ces croix",'le boîtier'),'bosecniv',1)
    neuf('sets bosoif__ 4','sets bosasvu_ 1','sets bosecret 4'); go(DH,86,94,0); time.sleep(1); go(D2,81,90,0); voie('meche',DH,109,96,'Jochi',('Couper la m',),'bosiegev',1)
    neuf('sets bosoif__ 4','sets bosasvu_ 1','sets bosecret 4','sets bosiegev 1','sets boptcarr 1','sets boptgrot 1'); voie('carte',DH,108,101,'Ruth Maddox',('un traité','plier ta carte'),'bofinsoi',4)
print('ECHECS',FAIL)
