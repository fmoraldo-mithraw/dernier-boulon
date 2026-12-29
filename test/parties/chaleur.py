import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
import re
S=33554432
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas'); FAIL.append(('compagnon',pid))
def opts(): return ' | '.join(options()[0].values())
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]) or re.findall(r'%s\D+(-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else log()[n:][-80:]))
def dit(text,what=None): check(pick(text),what or text)
def nuit():      # il est neuf heures passees
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return True
        cmd('hours 1',wait=.5)
    print('!!! pas de nuit'); return False
# Une reputation d'au moins 50 : les gens saluent de loin, et les chefs disent un mot (src/Warm.cs) ; les villages sauves par la fin du 47-B. Et l'arme que Blandine choisit, dans chaque armure.
def sac(): n=len(log()); cmd('inv',wait=1); return log()[n:]
def art(pid): n=len(log()); cmd('dessin %d'%pid,wait=.6); m=re.findall(r'dessin (\d+) (\d+) (\S+)',log()[n:]); return m[-1] if m else ('','','')
new(); cmd('stat 7 900','heal','give 41 3000','sk 7 130','sets boaccuei 1')
print('=== Blandine a decouvert'); go(186,112,92,0); meet('Blandine',0); pick("L'examiner"); pick('deux'); pick('souvent nécessaire'); pick('Alors, courez'); bye(); go(185,84,112,0); time.sleep(2)
def meilleure():
    n=len(log()); cmd('meilleure 131',wait=.6); m=re.findall(r'meilleure (-?\d+) en main (-?\d+)',log()[n:]); return m[-1] if m else ('?','?')
cmd('arme 131 396',wait=.5); cmd('arme 131 24',wait=.5)
for name,pid in (('sans',0),('cuir',1),('blouson',74),('metal',2),('combat',17),('assistee',3),('avancee',348),('robe',113)):
    cmd('porte 131 %d'%pid,wait=2.2); w=meilleure(); check(w[0]=='396',name+' : elle choisit le pistolet a impulsions ('+str(w)+')')
print('=== les villages sauves'); [cmd('sets borep%s_ 5'%c) for c in ('db','ri','be','pa','im','ze','pr','ny')]; cmd('sets bofinale 1','sets bomortpr 1'); time.sleep(3)
for c in ('db','ri','be','pa','im','ze'): sv('borep%s_'%c,65)
for c in ('pr','ny'): sv('borep%s_'%c,5)
def salut(m,x,y,who,mot):
    n=len(log()); go(m,x,y,0); time.sleep(3); t=log()[n:]; print('   ',[l[:150] for l in t.split('\n') if '[MSG]' in l][:3]); shot('ch_%d'%m); time.sleep(3); shot('ch_%db'%m)
    meet(who,0); bye(); n=len(log()); meet(who,0); shot('ch_%dc'%m); check(mot in log()[n:],who+' : son accueil'); bye(); meet(who,0); check(log()[n:].count(mot)<=1 or mot not in log()[-900:],who+' : une seule fois'); bye()
for a in ((173,100,102,'Basile','un discours'),(175,96,112,'Mo','serre la main'),(176,96,104,'Hortense','pointe des pieds'),(176,96,104,'Achille','retire son chapeau')):
    try: cmd('sets bo_x 0'); [meet(a[3],0)] if False else salut(*a)
    except Exception as x: print('!!!',a[3],x); FAIL.append(a[3])
print('ECHECS',FAIL)
