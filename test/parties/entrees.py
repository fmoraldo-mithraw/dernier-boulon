import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Entre dans chaque carte et parle aux deux chefs de pillards : le jeu ne doit planter nulle part (voir test/masque.sh).
import subprocess
new(); bad=[]
for m,x,y,e,n in ((178,92,110,0,'P'+chr(233)+'age'),(184,100,104,0,'Relais'),(173,72,103,0,'Dernier Boulon'),(174,103,94,0,'Abri'),(175,71,104,0,'Bonne-Entente'),(176,93,100,0,'Vis-a-Vis'),(177,100,95,0,'Providence'),(179,100,60,0,'Rivets'),(180,72,130,0,'Zero'),(181,100,95,0,'Pas-Encore'),(182,96,104,0,'Bunker'),(183,90,99,0,'Neuf-Cents'),(185,100,102,0,'Avant'),(186,113,95,0,'Eglise')):
    n0=len(log()); go(m,x,y,e); time.sleep(1.5); cmd('who %d'%e)
    ok='map %d'%m in log()[n0:]; print(('   OK ' if ok else '!!! ')+n); 
    if not ok: bad.append(n)
    if m==174: OPEN[0]=1; leave(); OPEN[0]=0      # Regis parle le premier
    if m in (178,184) and ok:
        who='Prudence' if m==178 else 'Carmin'; r=meet(who,0); print(('   OK ' if r else '!!! ')+who); shot('chef_'+who); leave(); OPEN[0]=0
    if m==186 and ok: shot('eglise')
print("ECHECS",bad+FAIL)
