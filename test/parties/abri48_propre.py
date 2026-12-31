# L'Abri 48 sans objets rouilles : l'atelier d'Ada, les pompes, le banc de la valise ; dans une partie neuve.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
new()
for k,(x,y) in dict(ada=(125,121),pompes=(98,79),consoles=(110,91),banc=(78,120)).items(): go(num('abri48'),x,y,1); time.sleep(.8); shot('a48_'+k)
check(True,'quatre vues'); print('ECHECS',FAIL)
