# L'entree de la grotte de la Source, a gauche de la mare : on la voit, les Khans la gardent, puis elle mene en bas et l'on revient devant ; le cadre de la vue est droit.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
P=33554432+139
new(); go(num('source'),84,92,0); time.sleep(1); shot('gs_entree'); n=len(log()); cmd('look %d 0 %d'%(h(84,88),P),wait=1); print(log()[n:][:200])
n=len(log()); cmd('use %d 0 %d'%(h(84,88),P),wait=3); cmd('where'); s=log()[n:]; print(s[-300:]); check('Khans se' in s,'gardee tant que Sarnai n a rien dit')
cmd('sets bosarnai 2'); n=len(log()); cmd('use %d 0 %d'%(h(84,88),P),wait=5); cmd('where'); s=log()[n:]; print(s[-200:]); check('map %d '%num('grotte') in s,'on entre dans la grotte'); shot('gs_dedans')
for i,(x,y) in enumerate(((56,111),(100,104),(140,110),(66,131),(110,92))): go(num('source'),x,y,0); time.sleep(.6); shot('gs_vue%d'%i)
go(num('depot2'),109,148,0); time.sleep(.5); cmd('tele %d 0'%h(113,158),wait=1.5); shot('gs_garnison')
print('ECHECS',FAIL)
