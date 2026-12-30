# Difficulte des combats de La Soif, avec les vraies bandes posees par les scripts (leur comportement, leurs armes, les soldats allies). Le combattant type de bagarres.py, niveaux 5, 10, 15.
import os,re,sys
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bagarres.py'),encoding='utf-8').read(); exec(src[:src.index("names=[x for x")])
WHAT,LEVEL=re.search(r'bag_([a-z]+)_?(\d*)',os.path.basename(sys.argv[0])).groups()          # bag_camp_10.py : une copie du fichier, pour un seul niveau par ecran
F={'camp':(199,(94,108),0,274,('sets bomiskha 1','sets bodanver 1','sets bocampba 2','sets bocamptu 1')),'station':(198,(105,92),0,275,('sets boalertd 1','sets bodanver 1','sets bostatkh 2','sets bocampba 3')),'fond':(200,(112,100),2,272,('sets bostatkh 3','sets bosabote 2','sets bovannes 1','sets bosoif__ 1'))}
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
AMIS=('sets bomadall 1','sets boevades 1','sets bokhalli 1','sets bodanver 2')          # acte 4, avec tous les allies, ou avec la seule police de la ville
F.update({'carriere':(number('carrie3'),(104,103),0,277,('sets bocarrba 2',)),'temur':(number('grotte'),(114,85),0,278,('sets botemuba 2',)),'ravin':(number('dehors'),(103,97),0,263,('sets bosoif__ 4','sets bosiegev 2')+AMIS),'seul':(number('dehors'),(103,97),0,263,('sets bosoif__ 4','sets bosiegev 2')),'maddox':(number('dehors'),(104,102),0,262,('sets bosoif__ 4','sets bosiegev 3','sets bopormad 2')),'gardes':(number('nivo48'),(82,92),0,265,('sets bosecniv 2',))})
LIEU={k:tuple(int(z) for z in v.split(',')) for k,v in re.findall(r'(\w+)=(\d+,\d+)',re.search(r'chasse lieux (.*)',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read())[1])}
CH=('sets bochasse 4',)
F.update({'os':(number('campos'),(96,104),0,280,CH+('sets boossekh 2',)),'hameau':(number('hameau'),(104,106),0,281,CH+('sets bohamekh 2','sets bootages 1')),'motel':(number('motel'),(86,108),0,282,CH+('sets bomotekh 2',)),'bataar':(number('repaire'),(82,112),1,283,CH+('sets bobataar 2',)),'narans':(number('repaire'),(96,82),1,284,CH+('sets bonarans 2',)),'kuchlu':(number('repaire'),(116,122),1,285,CH+('sets bokuchlu 2',)),'togoril':(number('repaire'),(LIEU['togoril'][0]+9,LIEU['togoril'][1]+4),2,286,CH+('sets botogori 2',)),'togseul':(number('repaire'),(LIEU['togoril'][0]+9,LIEU['togoril'][1]+4),2,286,CH+('sets bozebcal 1','sets botogori 2'))})
F.update({'directeur':(number('fond2'),(126,131),1,242,()),'dirseul':(number('fond2'),(126,131),1,242,('sets botourpo 1',))})          # le Directeur, avec et sans ses quatre tourelles
F=F[WHAT]
if WHAT.startswith('dir'): P['combat']['eq'][15]=(3,392,387,8,2)          # la fin du mod : armure assistee et fusil Gauss ; un fusil d'assaut n'entame pas ce robot
for n in [int(x) for x in (LEVEL or os.environ.get('NIV','5,10,15')).split(',')]:
    new(); q('xp %d'%XP[n],*F[4],wait=.6); go(F[0],*{'camp':(70,108,0),'station':(60,109,0),'fond':(73,106,2),'carriere':(62,110,0),'temur':(134,93,0),'ravin':(88,95,0),'seul':(88,95,0),'maddox':(88,95,0),'gardes':(81,91,0),'os':(62,110,0),'hameau':(62,110,0),'motel':(56,120,0),'bataar':(100,100,1),'narans':(100,96,1),'kuchlu':(118,112,1),'togoril':(130,96,2),'togseul':(130,96,2),'directeur':(110,131,1),'dirseul':(110,131,1)}[WHAT]); q('garde 5',wait=2); l=[]
    for k in range(int(os.environ.get('FOIS','2'))):
        for essai in range(5):                 # la sauvegarde met du temps a revenir quand plusieurs parties tournent
            q('reprend 5',wait=3)
            try: prepare('combat',n); break
            except TypeError: time.sleep(2)
        q('tele %d %d'%(h(*F[1]),F[2]),wait=.5); q('auto 900 127 %d'%P['combat']['eq'][n][2],wait=.3); q('vite 12',wait=.1); mark=len(log()); t=q('bagarre %d 0'%F[3],wait=.3); e=re.search(r'bagarre (\d+)',t); r=None
        for _ in range(420):
            time.sleep(.3); r=re.search(r'BATAILLE (\w+) tours (\d+) pv (-?\d+)/(\d+) soins (\d+) restent (\d+)',log()[mark:])
            if r: break
        q('vite 1',wait=.1); l.append((e and e[1],r and r.groups())); print('  ',WHAT,n,l[-1],flush=True)
    g=[r for _,r in l if r]; print('RES %-8s niv %2d ennemis %s : gagnes %d/%d, pv %s, tours %s, soins %s'%(WHAT,n,l[0][0],sum(r[0]=='GAGNEE' for r in g),len(g),['%s/%s'%(r[2],r[3]) for r in g],[int(r[1]) for r in g],[int(r[4]) for r in g]),flush=True)
print('ECHECS',FAIL)
