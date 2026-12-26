import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('sk 14 280','sk 15 250','stat 4 9','stat 3 9','stat 0 9','give 41 5000','setg 680 3','setg 684 2','setg 672 1','setg 685 1','setg 679 2')
# Le banc est en francais : cette partie le passe en anglais, et le remet comme il etait en sortant.
import atexit; CFG=W+'/fallout2.cfg'; OLD=open(CFG,encoding='latin1').read(); open(CFG,'w',encoding='latin1').write(re.sub(r'(?m)^language=\w+','language=english',OLD)); atexit.register(lambda: open(CFG,'w',encoding='latin1').write(OLD))
new(); cmd(*S); cmd('sets boaccre_ 2')
go(182,101,107,2); meet("Durance",2); shot('en0'); pick('Such'); pick('address'); pick('Under the Last Bolt'); pick('Certain'); pick('heavy'); time.sleep(3); gv(672,3); gv(685,15); go(173,72,103,0); meet('Basile',0); pick("What's new"); pick("How's the village doing"); leave(); meet('Firmin',0); leave(); meet('Odile',0); leave(); meet('Josette',0); leave()
go(174,134,112,2); meet('Durance',2); leave(); meet('Théodule',2); leave(); cmd(f'tele {h(90,109)} 1'); meet('Auguste',1); leave()
cmd('setg 685 1','setg 672 1'); go(173,72,103,0); go(174,64,100,2); meet('Iris',2); pick('up there in the village'); pick('friendship'); pick('see them for real'); leave(); meet('Corbin',2); leave(); meet('Vasseur',2); shot('en1'); pick('ends today'); pick('Fight'); time.sleep(5); shot('en2')
for p in folk(2):
    if 'Vasseur' in p[0]: cmd('heal',f'kill {h(p[1],p[2])} 2')
gv(685,16)
go(176,93,100,0); meet('Hortense',0); leave(); meet('Achille',0); leave(); meet('Célestin',0); leave(); go(177,64,108,0); meet('Lazare',0); leave(); meet('Séraphin',0); leave(); go(178,78,103,0); meet('Prudence',0); leave()
go(175,92,104,0); meet('Moses',0) or print(folk(0)); leave()
cmd('setg 679 1','setg 691 1','setg 686 1','setg 687 1','setg 688 1','setg 689 1','setg 690 1','setg 662 1','setg 663 1','setg 661 1','setg 666 1','setg 668 1','setg 669 1','setg 665 1','setg 681 1','setg 682 1','setg 683 1','setg 671 1','setg 670 1','setg 672 1'); 
for m,x,y,e,names in ((179,100,100,0,('Anselme','Bertille','Simone','Blaise')),(180,98,105,0,('Zoé','Zéphyrin','Malor','Odette','Denis')),(181,98,100,0,('Agathe','Charity','Barnabé')),(183,96,103,0,('Dolores','Hubert','44')),(182,96,104,0,('Gontran',)),(182,101,98,1,('Berthe','Colas')),(182,101,98,2,('Mélisande','Hautmont'))):
    go(m,x,y,e)
    for n in names: meet(n,e); leave(); OPEN[0]=0
key('p',wait=3); shot('en_pip'); key('Escape')
print(FAIL)
