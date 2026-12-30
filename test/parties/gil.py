# Gil Moretti (content/76) : la page du sherif, le coffret du collecteur, le registre, l'amitie, puis la romance avec une joueuse.
import sys,os,re,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
def opts(): return ' | '.join(options()[0].values())
def dit(t): check(pick(t),'reponse : '+t[:50])
def sv(k,v):
    n=len(log()); cmd('gets '+k,wait=.8); m=re.findall(r'gets %s = (-?\d+)'%k,log()[n:]); check(bool(m) and int(m[-1])==v,'%s = %d (%s)'%(k,v,m[-1] if m else '?'))
def bye(): leave(); close(); OPEN[0]=0
def mate(pid):
    close(); n=len(log()); cmd('talkp %d'%pid,wait=1.5); time.sleep(1)
    if '[REPLY]' in log()[n:]: show(); OPEN[0]=1
    else: print('!!! il ne repond pas',pid); FAIL.append(('compagnon',pid))
def nuit():
    cmd('days 1',wait=2)
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2100 or int(m[-1])<400): return
        cmd('hours 1',wait=.5)
    check(False,'la nuit')
E,G=16777216+126,16777216+132
def open_w(p,t): pass

new(); cmd('sk 14 280','sk 10 200','sk 11 200','stat 1 9','stat 3 9','give 41 3000','stat 34 1')
print('=== devant le palais'); go(num('depot2'),96,90,0); time.sleep(1); shot('gi0'); meet('Moretti',0); shot('gi1'); dit('le patron du casino'); dit("pas né"); dit('Vous signez quoi'); dit('volé les clous'); dit('Pourquoi ne partez'); dit('Je vais lui en parler'); bye(); sv('bogildem',1)
go(num('depot2'),76,138,0); time.sleep(1); meet('Lars',0); dit('Gil Moretti signe'); shot('gi2'); dit('400 $'); shot('gi3'); dit('Je le lui dirai'); bye(); sv('bogilsig',1)
go(num('depot2'),96,90,0); time.sleep(1); meet('Moretti',0); dit('Plus rien ne vous'); dit('Vous savez tirer'); bye(); sv('bogilmor',4); time.sleep(3); shot('gi4')
print('=== le registre'); mate(G); dit('Vous regardiez ce palais'); dit('on descendra voir'); bye(); sv('boamigil',1)
go(num('collec'),100,95,0); time.sleep(3); cmd('endcombat'); mate(G); dit('Chercher le mur'); shot('gi5'); dit('Suivre le fil'); shot('gi6'); dit('change quelque chose'); shot('gi7'); dit('à qui le montrer'); bye(); sv('boamigil',2)
cmd('endcombat'); go(num('depot3'),120,136,0); time.sleep(3); meet('Rose',0); dit('le registre de Gizmo'); shot('gi8'); dit("C'est à vous de voir"); shot('gi9'); dit('Merci, madame'); bye(); sv('boamigil',3); sv('bogilreg',1)
cmd('days 2','sets bogilken 1','sets bogilkeb 1',wait=2); mate(G); dit("C'est réglé"); shot('gi10'); dit('signer, maintenant'); dit('Signer'); bye(); sv('boamigil',4)
cmd('days 2',wait=2); mate(G); print(opts()); 
if pick('votre col droit'): dit("trouvé d'autre"); dit('Gardez-le'); bye(); sv('boromgil',1); nuit(); mate(G); dit('Vous ne dormez pas'); dit('trouvé une'); time.sleep(2); dit('Bonjour, Gil'); bye(); sv('boromgil',2)
else: check(False,'romance avec une joueuse')
n=len(log()); cmd('days 1',wait=3); print([l for l in log()[n:].split('\n') if 'dés' in l][:3]); print('ECHECS',FAIL)
