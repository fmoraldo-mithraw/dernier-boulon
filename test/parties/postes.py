# L'epreuve de Gontran : trois avant-postes a raser, un coffre dans chacun, et la porte du bunker qui s'ouvre au troisieme.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def sg(n): k=len(log()); cmd('gets '+n,wait=.6); m=re.findall(r'gets \S+ = (-?\d+)',log()[k:]); return int(m[-1]) if m else None
def fermee(): n=len(log()); usex(99,95,0,33554450); return 'ferm' in log()[n:]
new(); go(182,93,104,0); check(fermee(),'la porte est fermee'); meet('Gontran',0); shot('p0'); pick("Qu'est-ce qu'ils vous ont pris"); shot('p1'); pick('Ils sont nombreux'); pick("J'avancerai"); close(); gv(376,1)
who={0:('Sans-Plomb',(101,86),'CALCUL'),1:('Ferrailleur',(104,97),'FRIGOR'),2:('Faux fermier',(103,89),'EMETTE')}
for k in range(3):
    n=len(log()); go(191+k,56,112,0); cmd('porte 0 348','heal'); f=[p for p in folk(0) if who[k][0] in p[0]]; print(who[k][0],len(f)); check(len(f) in(6,7),'%d pillards'%len(f)); shot('m%d'%k); cmd('tele %d 0'%h(97,104),wait=.4); shot('n%d'%k); cmd('tele %d 0'%h(56,112),wait=.4)
    x,y=who[k][1]; cmd('tele %d 0'%h(x-1,y+2),wait=.3); cmd('endcombat'); usex(x,y,0,128); 
    for p in f: cmd('endcombat','kill %d 0'%h(p[1],p[2]),wait=.25)
    for _ in range(3):
        for p in [p for p in folk(0) if who[k][0] in p[0] and not p[3]]: cmd('kill %d 0'%h(p[1],p[2]),wait=.2)
    time.sleep(1); cmd('endcombat'); check('autour du cou' in log()[n:],'le poste est rase, et on le dit'); n=len(log()); usex(x,y,0,128); check('verrouill' not in log()[n:],'le coffre s ouvre'); key('Escape',wait=1); n=len(log()); cmd('loot %d 0'%h(x,y),wait=1); print(log()[n:][:220].strip()); shot('c%d'%k); key('Escape',wait=1.5); OPEN[0]=0; cmd('endcombat','heal')
IT=[int(v) for v in re.findall(r'item (?:CALCUL|FRIGOR|EMETTE) (\d+)',open(os.path.expanduser('~/boulon-banc/b.log'),encoding='latin-1').read())][:3]; print('objets',IT)
for i in IT: cmd('give %d 1'%i)
go(182,93,104,0); meet('Gontran',0); shot('g0'); pick('calculateur de tir'); pick('Restent'); pick('votre r'); pick('Restent'); pick('votre '); shot('g1'); pick('dernier'); shot('g2'); pick('Ils reviendront'); close(); gv(376,4); check(not fermee(),'la porte est ouverte'); shot('g3')
print('ECHECS',FAIL)
