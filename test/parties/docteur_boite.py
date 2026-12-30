# Le Docteur et ses six epreuves (src/Doctor.cs), par la bonne voie ; MODE=2 : on ment, on vend la boite, on appuie sur le bouton. La cabine elle-meme (gl_bocabi) ne se joue que dans le vrai moteur.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=33554432; MODE=int(os.environ.get('MODE') or re.search(r'docteur_?(\d)?',sys.argv[0]).group(1) or 1); N=f'dr{MODE}_'
def check(ok,what):
    print(('   OK ' if ok else '!!! ')+what)
    if not ok: FAIL.append(what)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
EG,XA,XB,XC,XD,XE,XF=[number(n) for n in ('eglise','colonne','balanco','meteo9','deuxpui','arretbu','fossepa')]
def P(t): check(pick(t),'reponse : '+t[:50])
def sfall(name,n):
    k=len(log()); cmd('gets '+name); m=re.findall(name+r' = (-?\d+)',log()[k:]); check(bool(m) and int(m[-1])==n,f'{name} = {m[-1] if m else "?"} (attendu {n})')
def who(name,e=0): return next(((q[1],q[2]) for q in folk(e) if name in q[0] and not q[3] and not q[4]),None)
def parle(name,e=0):
    w=who(name,e); check(w is not None,name+' est la')
    if w: talk(w[0],w[1],e)
    return w
def entre(m,n):                         # a l'arrivee, il nous interpelle
    k=len(log()); go(m,64,109,0)
    for _ in range(16):                 # il peut mettre quelques secondes ; lui parler en plus ouvrirait une seconde conversation
        if '[REPLY]' in log()[k:]: break
        time.sleep(.5)
    time.sleep(1); shot(N+n); ok='[REPLY]' in log()[k:]; OPEN[0]=ok; return ok
def seul(n): time.sleep(5); check(who('noeud papillon') is None,'il a file ('+n+')')
def nuit():
    for _ in range(24):
        n=len(log()); cmd('hour',wait=.4); m=re.findall(r'hour (\d+)',log()[n:])
        if m and (int(m[-1])>=2030 or int(m[-1])<400): return True
        cmd('hours 1',wait=.4)
new(); cmd('give 41 9000','stat 5 9','setg 0 900','stat 6 10'); [cmd(f'sk {k} 200') for k in (7,8,10,12,13,14)]; cmd('give 106 2','give 49 2')
# l'arret de bus seulement : la boite vendue, avouee, puis gardee une semaine
cmd('sets bodocque 6','days 2'); go(EG,110,92,0); entre(XE,'v1') or parle('noeud papillon'); P('dedans'); P('Cinq minutes, alors'); P('Glisser'); sfall('bodocboi',1); k=len(log()); time.sleep(12); check('[REPLY]' not in log()[k:],'il ne revient pas tout de suite')
go(EG,110,92,0); cmd('sets bodocboi 2','days 15'); entre(XE,'v2') or parle('noeud papillon'); P('Je l\'ai vendue'); P('Cinq minutes'); k=len(log()); time.sleep(12); check('[REPLY]' not in log()[k:],'il attend une semaine'); sfall('bodocboi',1)
go(EG,110,92,0); cmd('days 8'); entre(XE,'v3') or parle('noeud papillon'); P('Ca fait deux semaines'); P('sixi'); sfall('bodocque',7)
print('ECHECS',FAIL)
