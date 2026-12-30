# La Soif, relue le 30 decembre : le secret avant l'accord (l'eau doit revenir quand meme), Sarnai qu'on previent, ce que dit la ville une fois l'eau revenue ou perdue, June devant la fontaine.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432
MODE=1
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,CA,SO,GR,GU,DH=[number(n) for n in ('depot1','depot2','carrie3','source','grotte','gue','dehors')]; VT,N4,J1=number('abri48'),number('nivo48'),D1; N='rl_'
def P(t): check(pick(t),'reponse : '+t[:50])
def seen(name,e=0): return any(name in q[0] and not q[3] and not q[4] for q in folk(e))
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def at(x,y,e,n): cmd(f'tele {h(x,y)} {e}',wait=1.3); shot(N+n)
def ou():
    k=len(log()); cmd('where'); m=re.findall(r'map (\d+) elev (\d)',log()[k:]); return (int(m[-1][0]),int(m[-1][1])) if m else None
def purge(rx,e):
    for _ in range(6):
        l=[q for q in folk(e) if not q[3] and not q[4] and re.search(rx,q[0])]
        if not l: break
        for q in l: cmd(f'kill {h(q[1],q[2])} {e}',wait=.15)
    cmd('endcombat','heal'); cmd('hours 1'); time.sleep(2)
def passe(x,y,e,vers): usex(x,y,e,S+(139 if vers[2] else 584),wait=4); check(ou()==vers[:2],f'passage {x},{y} -> {vers[:2]} : {ou()}'); OPEN[0]=0
BETES=r'Rat |ecko|corpion|cochon|taupe|ecko|riffemort|Fourmi'

BASE=['sets bomiskha 1','sets bocampba 1','sets bocamptu 2','sets boalertd 1','sets bostatkh 1','sets bofoule_ 1','sets boenqeau 1','sets boligne_ 1','sets bogrillv 1','sets bosarnai 2','sets botemfin 2','sets botemsor 1','sets bokhalli 1','sets boevades 1','sets boprises 0','sets bovumart 1']
def etat(**k): cmd(*[f'sets {(("bo"+n)+"______")[:8]} {v}' for n,v in k.items()])
def dit(who,what,e=0,n=None):
    meet(who,e); t=(options()[1] or ''); check(what in t,f'{who} : {what} ({t[:70]})')
    if n: shot(N+n)
def voix(rx,e=0):
    k=len(log()); time.sleep(1); return log()[k:]
new(); cmd('give 41 3000','give 40 5','stat 4 8','stat 1 8','xp 45000'); cmd(*BASE)
# 1. le secret decouvert avant l'accord : le micro, puis Ada
etat(soif=3,eaudep=1,sasvu=1,vtentr=1,accord=0,secret=0)
go(D2,81,90,0); time.sleep(1); dit('lène Darkwater','frapp',0,'maire_abri'); P('jamais eu de visite'); P("J'y retourne"); leave()
go(VT,118,92,0); time.sleep(1); usex(119,88,0,S+11); P('tout dire'); time.sleep(3); leave(); sfall('bosecret',3)
go(VT,117,119,1); time.sleep(1); dit('Ada','Dirigeant',1,'ada_vanne'); P('meurt de soif'); shot(N+'ada_vanne2'); P('Merci, Ada'); leave(); sfall('bosoif__',4); sfall('boeaudep',0); sfall('boaccord',1); gv(254,2)
# 2. le meme secret, tu contre de l'eau
etat(soif=3,eaudep=1,accord=0,secret=0)
go(VT,134,91,0); time.sleep(1); meet('Oakes',0); P('Cent soixante-quatre'); P('si vous donnez de l'); shot(N+'oakes_eau'); leave(); sfall('bosoif__',4); sfall('bosecret',1)
# 3. Sarnai
etat(sarpre=0)
go(SO,100,103,0); time.sleep(1); shot(N+'source'); dit('Sarna','trouvé',0,'sarnai'); P("C'est un abri"); shot(N+'sarnai2'); leave(); sfall('bosarpre',1); go(SO,62,124,0); shot(N+'tombes')
go(DH,100,98,0); time.sleep(2); check(seen('Khan de Sarna'),'les Khans de Sarnai sont au ravin'); shot(N+'ravin')
# 4. la ville, l'eau revenue
go(D2,108,78,0); time.sleep(1); shot(N+'fontaine'); go(D1,98,72,0); time.sleep(1); dit('Lena','verre vers',0,'abbott'); leave(); go(D2,134,119,0); dit('Samuel Ott','manom',0,'ott'); leave()
# 5. la fin libre : June dessine la fontaine, et n'est plus dans l'abri
etat(soif=5,finsoi=4,secret=4,campfi=3); go(D2,108,78,0); time.sleep(1); check(seen('June'),'June est devant la fontaine'); dit('June','onze fois',0,'june'); leave(); go(VT,99,90,0); time.sleep(1); check(not seen('June'),'June n est plus dans l abri')
# 6. le silence : elle est partie
etat(finsoi=3,secret=1); go(VT,99,90,1); go(VT,99,90,0); time.sleep(1); check(not seen('June'),'June est partie'); shot(N+'sans_june')
# 7. la ville qui se vide
go(D2,108,78,0); a=len([q for q in folk(0) if not q[3] and not q[4]]); etat(finsoi=2,eaudep=1); go(D1,98,72,0); time.sleep(1); dit('Lena','emballe',0,'abbott_fin'); leave(); go(D2,108,78,0); time.sleep(1); b=len([q for q in folk(0) if not q[3] and not q[4]]); check(b<a-8,f'la ville se vide : {a} puis {b}'); shot(N+'ville_vide'); dit('Samuel Ott','fermé toutes',0,'ott_fin'); leave()
print('ECHECS',FAIL)
