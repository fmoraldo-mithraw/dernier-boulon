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
cmd('sets bocabvue 1','days 2'); go(EG,110,92,0); time.sleep(1); check(who('noeud papillon') is None,'il n\'est pas a l\'eglise'); XH=number('rencdoc'); go(XH,94,107,0); time.sleep(4); OPEN[0]='[REPLY]' in log(); shot(N+'rencontre')
if not OPEN[0]: parle('noeud papillon')
P('dans mon sac'); P('gecko pan'); P('Noté'); P('Posez la premi'); shot(N+'part'); leave(); sfall('bodocque',2); time.sleep(4); shot(N+'court')
# 1. les colonnes
if not entre(XA,'colonnes'): parle('noeud papillon')
P("qu'est-ce que je dois"); P('deux yeux'); P('Je crois que je comprends'); leave(); seul('colonnes'); tele(109,102,0) if 'tele' in globals() else cmd(f'tele {h(109,102)} 0'); time.sleep(1); shot(N+'autel'); print('   anges :',[q for q in folk(0)][:3])
usex(109,99,0,S+198); shot(N+'jour'); nuit(); time.sleep(.5); usex(109,99,0,S+198,wait=1.); sfall('bodocang',1); shot(N+'reveil'); time.sleep(4); shot(N+'chasse'); k=len(log()); time.sleep(10); cmd('gets bodocang'); print('   apres dix secondes :',log()[k:][-200:].replace('\n',' '))
cmd('sets bodocang 1',f'tele {h(80,104)} 0'); time.sleep(3); sfall('bodocang',2); shot(N+'sorti')
if not entre(XA,'colonnes2'): parle('noeud papillon')
P('Balan'); leave(); sfall('bodocque',3)
# 2. la verite
if not entre(XB,'balancoire'): parle('noeud papillon')
P('Demandez')
if MODE==2:
    P('Trop'); leave(); sfall('bodocque',3); cmd('days 1'); entre(XB,'balancoire_b') or parle('noeud papillon'); P('Demandez')
P('Aucune'); P('Jamais'); P('Rien. Je ne sais'); P('Un village entier'); P('Non.'); shot(N+'verite'); leave(); sfall('bodocque',4)
# 3. celui qu'on oublie
if not entre(XC,'meteo'): parle('noeud papillon')
P('oublie'); leave(); seul('meteo'); w=who('silhouette') or who('uelqu'); print('   la silhouette :',w)
for i in range(6):
    w=who('silhouette') or who('uelqu')
    if not w: break
    cmd(f'tele {h(w[0]+3,w[1]+3)} 0',f'goface {h(*w)}'); time.sleep(1.2); shot(N+f'silence{i}') if i<2 else None; cmd(f'tele {h(70,120)} 0'); time.sleep(1.2)
cmd('gets bodocnot'); cmd('sets bodocnot 4'); usex(94,74,0,128) if False else cmd(f'tele {h(95,77)} 0'); usex(94,74,0,188); sfall('bodocmag',1); w=who('silhouette') or who('uelqu'); talk(w[0],w[1],0) if w else None; P('Qui êtes-vous'); P('Que vous partiez'); P('Reculer'); sfall('bodocenr',1)
usex(116,82,0,S+806); P('Brancher'); P('Se retourner'); sfall('bodocpar',1); time.sleep(2); entre(XC,'meteo2') or parle('noeud papillon'); P('consignes'); P("J'y cours"); sfall('bodocque',5)
# 4. tout le monde vit
if not entre(XD,'puits'): parle('noeud papillon')
P('Et qui a empoisonn'); P('voir les puits'); leave(); seul('puits'); usex(92,102,0,S+383); P('Nuka-Cola'); leave(); shot(N+'mousse')
for n in ('Lou Marsh','Ted Pell'): parle(n); (pick('antidote') or pick('stimpaks')); leave()
parle('Hank Marsh'); (pick('Je reviens') if False else None); print(options()[0]); (pick('Je peux voir votre') and pick('peur')); P('même eau'); P('Posez ce fusil'); leave(); sfall('bopaixma',1)
parle('Ida Pell'); (pick('Laissez-moi voir Ted') and pick('camions')); (pick('en premier') or (pick('Regardez votre puits') and pick('Posez le fusil'))); leave(); sfall('bopaixpe',1); time.sleep(3); sfall('bodeuxet',2)
entre(XD,'puits2') or parle('noeud papillon'); shot(N+'toutvit'); P('Et maintenant'); P("J'y serai"); sfall('bodocque',6)
# 5. cinq minutes
if not entre(XE,'arret'): parle('noeud papillon')
P('dedans'); P('Cinq minutes, alors'); P('Glisser'); sfall('bodocboi',1)
go(EG,110,92,0); cmd('days 15'); entre(XE,'arret2') or parle('noeud papillon')          # d'une autre ville : sur place, il parle des que les jours passent ; la boite vendue ou ouverte : docteur_boite
P('Ca fait deux semaines'); P('sixi'); leave(); sfall('bodocque',7)
# 6. la derniere
if not entre(XF,'fosse'): parle('noeud papillon')
if MODE==2: P('Prendre le bo'); P('Appuyer'); P("C'est fait"); leave()
else:
    P('Prendre le bo'); P("d'abord la voir"); shot(N+'fosse_b'); parle('Rudge'); P('Six cents'); leave(); parle('enchaînée' if who('enchaînée') else 'machine'); shot(N+'machine'); P('Deux cent quatorze quoi'); P('Ouvrir ses journaux'); P("Qu'est-ce que vous voulez"); P('volets'); leave(); sfall('bomaciel',1)
    parle('noeud papillon'); P('désobéi'); P('Voir le ciel'); P("J'y vais"); parle('enchaînée' if who('enchaînée') else 'machine'); P('volets'); (pick('faire sauter') or pick('main')); P('Regarder avec elle'); P('Rester un moment'); time.sleep(1); shot(N+'ciel'); sfall('bomachin',2); parle('noeud papillon'); shot(N+'ordre'); P("mauvais ordre"); leave()
sfall('bodocque',8); go(EG,110,92,0); time.sleep(2); OPEN[0] or parle('noeud papillon'); shot(N+'fin'); P('cette clé'); shot(N+'cle'); P('Prendre la cl'); P("Et d'ici"); P('Au revoir'); sfall('bodocque',9); cmd('inv') ; shot(N+'apres')
# le Maitre, au quinzieme voyage : un dialogue, jamais un combat
if MODE==1:
    XG=number('nulpart'); k=len(log()); go(XG,92,108,0); time.sleep(3); check('[REPLY]' in log()[k:],'le Maitre parle le premier'); OPEN[0]=1; shot(N+'maitre'); P('Et vous êtes'); P('confondre'); P("D'habitude"); P('ami'); P('Le regarder dispa'); sfall('bomaitre',1); time.sleep(2); shot(N+'parti'); check(who('barbiche') is None,'il est parti')
print('ECHECS',FAIL)
