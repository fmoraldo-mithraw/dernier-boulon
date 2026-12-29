import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# L'armure se voit aussi sur Blandine, pistolet a plasma en main.
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def art(pid):
    import re; n=len(log()); cmd('dessin %d'%pid,wait=.6); m=re.findall(r'dessin (\d+) (\d+) (\S+)',log()[n:]); return m[-1] if m else None   # index du dessin, arme, nom
new(); go(186,113,92,0); a=art(131); print('au depart',a); shot('b0')
for name,pid,k in (('combat',17,'nablue'),('puissance',3,'blpowr'),('metal',2,'blmeta'),('cuir',1,'blleat'),('robe',113,'blrobe'),('blouson',74,'blvaul')):
    cmd('porte 131 %d'%pid,wait=2.5); a=art(131); print(name,a); check(a and a[2].startswith(k),'Blandine en '+name); shot('b_'+name)
cmd('porte 131 0',wait=2.5); a=art(131); print('sans',a); check(a and a[2].startswith('nfbrlp'),'Blandine reprend ses habits'); shot('b1')
print('ECHECS',FAIL)
