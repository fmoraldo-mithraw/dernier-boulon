# La voiture a l'entree de Depotville : a sa place pres du panneau dans une partie neuve ; et celle qui etait garee a l'ancienne place (116,150) est deplacee avec son coffre.
import sys,os,glob,shutil; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from voiture import *
import re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); B=R+'/test/bench'; G=open(R+'/work/installe/jeu.txt').read().strip()
maps=open(B+'/data/data/maps.txt',encoding='latin1').read(); m=re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*depot1\b',maps); D1=int(m.group(1)); S=None
H=lambda x,y: y*200+199-x
vieux=[f for f in glob.glob(G+'/mods/dernier_boulon/scripts/*.int') if os.path.basename(f).lower() in('depot1.int',)]
print('ancien script',vieux); neuf=[f for f in glob.glob(B+'/data/scripts/*.int') if os.path.basename(f).lower()=='depot1.int']; print('nouveau',neuf)
def pret(): new(); cmd('setg 680 3','setg 684 2','stat 6 9','setg 18 1','setg 633 -1'); cmd('coffre'); cmd('car',wait=3)
print('=== partie neuve'); pret(); enter(D1); time.sleep(1); shot('vd_neuf'); print(cars(),cars(TRUNK)); test(cars()==[(H(103,150),0)],'la voiture est pres du panneau'); test(len(cars(TRUNK))==1,'un coffre')
if vieux and neuf:
    print('=== partie commencee'); keep=open(neuf[0],'rb').read(); os.chmod(neuf[0],0o644); shutil.copyfile(vieux[0],neuf[0]); pret(); enter(D1); time.sleep(1); shot('vd_vieux'); print(cars()); test(cars()==[(H(116,150),0)],'elle etait bien a l ancienne place')
    cmd('goto 173 -1 0',wait=3); open(neuf[0],'wb').write(keep); cmd(f'goto {D1} -1 0',wait=4); shot('vd_apres'); print(cars(),cars(TRUNK)); test(cars()==[(H(103,150),0)],'elle a ete deplacee, une seule'); test(len(cars(TRUNK))==1,'avec son coffre')
