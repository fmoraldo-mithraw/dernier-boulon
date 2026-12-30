# Les tourelles de la station 61 et du niveau 4 de l'Abri 48 : le bon canon, le bon dessin, et elles touchent.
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


def vie():
    n=len(log()); cmd('hp',wait=.4); m=re.findall(r'hp (-?\d+)',log()[n:]); return int(m[-1]) if m else None
def tir(nom,combien=3):
    pertes=[]
    for t in range(combien):
        cmd('heal',wait=.3); a=vie(); key('space',wait=.05)
        for i in range(10): shot('%s_%d_%d'%(nom,t,i))
        time.sleep(2.5); pertes.append((a,vie()))
    print(nom,pertes); check(any(a and b is not None and b<a for a,b in pertes),nom+' : le joueur est touche')
def msgs(n): print([l[:170] for l in log()[n:].split('\n') if 'MSG' in l][-14:])
print('=== station 61'); new(); cmd('xp 90000','stat 2 10','heal'); go(num('station'),90,100,0); print([p for p in folk(0) if 'ourelle' in p[0]]); n=len(log()); cmd('tele %d 0'%h(83,100),wait=3); shot('tb_st'); tir('tb_st'); msgs(n)
s=[p for p in folk(0) if 'ourelle' in p[0]]; check(s and s[0][1:3]==(78,94),'la tourelle est devant son mur '+str(s))
print('=== station 61, coupee'); cmd('endcombat','heal','sets bostaoff 1'); new(); cmd('sets bostaoff 1','heal'); go(num('station'),90,100,0); a=vie(); cmd('tele %d 0'%h(83,100),wait=4); check(vie()==a,'coupee, elle ne tire pas')
print('=== abri 48'); new(); cmd('xp 90000','stat 2 10','heal'); go(num('nivo48'),100,100,0); time.sleep(2); cmd('endcombat'); s=sorted(p[1:3] for p in folk(0) if 'ourelle' in p[0]); check(s==[(120,97),(120,102)],'les deux tourelles sont devant le mur '+str(s)); n=len(log()); cmd('tele %d 0'%h(110,101),wait=3); shot('tb_ab'); tir('tb_ab'); msgs(n)
print('=== abri 48, passage libre'); new(); cmd('sets bosecniv 1','heal'); go(num('nivo48'),100,100,0); time.sleep(1); a=vie(); cmd('tele %d 0'%h(110,101),wait=4); check(vie()==a,'arrangees, elles ne tirent pas'); shot('tb_ab_ok')
print('ECHECS',FAIL)
