# Ce que porte une compagne se voit sur elle ; sans dessin pour son arme, elle la range au lieu de disparaitre.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def art(pid):
    import re; n=len(log()); cmd('dessin %d'%pid,wait=.6); m=re.findall(r'dessin (\d+) (\d+) (\S+)',log()[n:]); return m[-1] if m else None   # index du dessin, arme, nom
new(); go(178,92,108,0); shot('a0'); P=16777216
base=art(127); print('Sidonie',base)
for pid,name,k in ((17,'combat','hfcmbt'),(3,'puissance','hapowr'),(2,'metal','hfmetl'),(1,'cuir','hflthr'),(113,'robe','harobe'),(74,'blouson','hfmaxx')):
    cmd('porte 127 %d'%pid,wait=2.5); a=art(127); print(name,a); check(a and a[2].startswith(k),'Sidonie en '+name); shot('a_'+name)
cmd('porte 127 0',wait=2.5); a=art(127); print('nue',a); check(a and a[2].startswith('hflthr'),'Sidonie reprend son cuir')
go(174,62,103,2); print('Iris',art(550)); cmd('porte 550 17',wait=2.5); a=art(550); check(a and a[2].startswith('hfcmbt'),'Iris en armure de combat'); shot('i1'); cmd('arme 550 23',wait=2.5); print(art(550)); shot('i2'); cmd('porte 550 0',wait=2.5); a=art(550); print(a); check(a and a[2].startswith('nfvalt') and a[1] in('0','1','5'),'Iris reprend sa combinaison et range le fusil'); shot('i3')
print('ECHECS',FAIL)
