import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('sk 14 280','sk 15 250','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2','setg 672 1','setg 685 1')
def vis(e,*names): print('  vis',[(p[0],p[1:3],'mort' if p[3] else 'cache' if p[4] else 'la') for p in folk(e) if any(n in p[0] for n in names)])
new(); cmd(*S); cmd('sets boaccre_ 2')
print('=== Vol'); go(182,101,107,2); meet("Durance",2); pick('De quelle technologie dangereuse parlez-vous ?'); pick("Et l'adresse de cet abri, vous la paieriez combien ?") or pick('combien') or pick("l'adresse"); pick('machine la plus importante'); pick('je le trouve'); pick("m'en charge"); pick("Au moins, l'honneur est sauf."); gv(658,1)
go(174,103,98,2); meet('Gaspard',2); pick('on parie, ici'); pick('répugnant'); pick('panne de courant'); pick('Dans cinq'); pick('professionnels'); usex(142,110,2,(2<<24)|553); shot('h0'); pick("[Profiter du noir pour prendre le Coeur d'écoute.]"); pick('sans courir'); gv(658,4); meet('Vasseur',2); pick('Reposez')
usex(142,110,2,(2<<24)|553); pick('Partir')
go(182,101,107,2); meet("Durance",2); pick('Rappelez'); pick("Coeur d'écoute"); pick('Il vous écoute encore'); time.sleep(3); vis(2,"Pala","Scribe"); go(173,72,103,0); gv(672,7); gv(685,18); meet('Basile',0); pick('Quoi de neuf'); pick('Comment va'); leave()
go(174,134,111,2); meet('Vasseur',2); leave(); f=[p for p in folk(2) if p[0]=="Locataire de l'abri"]; [cmd(f'talk {h(f[0][1],f[0][2])} 2',wait=1) for _ in range(3)]
print('=== Rancon'); cmd('setg 672 1','setg 685 1','setg 658 4','give 607 1'); cmd('inv'); meet('Vasseur',2); pick("J'ai trouvé votre Coeur par"); leave(); gv(658,5)
print('=== Trahison'); leave(); OPEN[0]=0; cmd('sets borepab_ 0','sets bobanab_ 0')   # le vol a fache tout l'abri : une autre histoire commence
cmd('setg 658 0'); meet('Vasseur',2); pick('autre chose'); pick("Confrérie de l'Acier"); pick('je vous les amenais'); pick('étudieriez'); pick('chambre'); pick('inviter'); gv(658,3); cmd('sets bositesi 1','sets bositeor 1')
go(182,101,107,2); meet("Durance",2); pick('Rappelez'); pick("Après vous"); pick('Ils ont de belles voix.'); time.sleep(3); vis(2,"Pala","Scribe"); gv(672,9)
go(174,97,94,1); vis(1,'Pala','Scribe'); cmd(f'tele {h(100,90)} 1'); shot('h1'); print('   OK Durance dans sa cellule' if any('Durance' in p[0] and not p[4] and p[2]<94 for p in folk(1)) else '!!! Durance hors de sa cellule'); meet('Durance',1); pick("l'extérieur"); pick('expérience'); pick('Repos'); meet('Théodule',1); pick('sortir'); pick('Bien'); f=[p for p in folk(1) if p[0]=='Paladin' and not p[4]]; [cmd(f'talk {h(f[0][1],f[0][2])} 1',wait=1) for _ in range(3)]
cmd(f'tele {h(133,111)} 2'); vis(2,'Pala','Scribe'); vis(0,'Pala'); meet('Vasseur',2); pick('Le pain'); leave(); gv(658,6)
print(FAIL)
