import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
# Le magasin de l'abri se crochete, Basile montre les environs, les pillards sont en armure.
def xp():
    n=len(log()); cmd('hp'); time.sleep(.5); m=re.findall(r'xp (\d+)',log()[n:]); return int(m[-1]) if m else -1
def check(ok,what): print(('   OK ' if ok else '!!! ')+what)
new(); cmd('setg 680 3','setg 684 2')
print('=== Basile'); go(173,93,100,0); time.sleep(2); meet('Basile',0); check(pick('à voir, autour'),'il a la question'); check(pick('bunker secret'),'il parle du bunker'); shot('basile_lieux'); check(pick('Firmin. C') and OPEN[0]==1,'on revient aux lieux'); leave(); OPEN[0]=0
print('=== magasin'); go(174,103,94,0); time.sleep(5); OPEN[0]=1; leave(); OPEN[0]=0; cmd('sk 9 200'); cmd(f'tele {h(102,104)} 2',wait=1); a=xp(); cmd(f'skill {h(100,102)} 2 9',wait=1.5); b=xp(); check(b>a,f'le placard se crochete ({a} -> {b})'); shot('magasin')
cmd('sk 9 0'); cmd('give 84 1'); a=xp(); cmd(f'skill {h(98,102)} 2 9',wait=1.5); b=xp(); check(b==a,'sans talent, il resiste')
print('=== Relais'); go(184,100,104,0); time.sleep(6); cmd('where'); cmd('who 0'); shot('relais_pillards'); meet('Carmin',0); leave(); OPEN[0]=0
print('=== Peage'); go(178,92,110,0); time.sleep(3); cmd('who 0'); shot('peage_pillards'); meet('Prudence',0); leave(); OPEN[0]=0
print("ECHECS",FAIL)
