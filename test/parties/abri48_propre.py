# L'Abri 48 sans objets rouilles : l'atelier d'Ada, les pompes, le banc de la valise ; dans une partie neuve. Avec les cartes installees (test/anciens_postes.sh abri48_propre), le script doit tout poser lui-meme a la deuxieme visite.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
new(); cmd('sets bosecniv 1')
import glob
for c in ('abri48','nivo48'):   # une carte deja vue avec une version plus ancienne : on y passe, puis on oublie le drapeau de sa liste
    go(num(c),95,100,0); time.sleep(.5)
    f=re.findall(r'"(bp%s...)"'%c[:3],''.join(open(q,encoding='latin1').read() for q in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','**',c+'.ssl'),recursive=True))); print(c,sorted(set(f))); go(num('depot1'),101,150,0); [cmd('sets %s 0'%q) for q in set(f)]
def la(pid,x,y,e): n=len(log()); cmd('look %d %d %d'%(h(x,y),e,pid),wait=.6); return 'look nothing' not in log()[n:]
P2=33554432
for k,(x,y) in dict(ada=(125,121),pompes=(98,79),consoles=(110,91),banc=(78,120)).items(): go(num('abri48'),x,y,1); time.sleep(.8); shot('a48_'+k)
go(num('nivo48'),83,91,0); time.sleep(.8); shot('a48_casiers'); go(num('nivo48'),103,124,0); time.sleep(.8); shot('a48_porte')
for q,e,x,y,oui in ((171,0,99,131,1),): check(la(P2+q,x,y,e)==bool(oui),'%d en %d,%d'%(q,x,y))
go(num('abri48'),110,91,1)
for q,x,y,oui in ((806,124,116,0),(11,127,117,1),(608,80,121,0),(605,80,121,1),(331,97,75,0),(12,113,89,1),(12,113,91,1),(12,114,89,0),(46,113,91,0)): check(la(P2+q,x,y,1)==bool(oui),'%d %s en %d,%d'%(q,'pose' if oui else 'retire',x,y))
print('ECHECS',FAIL)
