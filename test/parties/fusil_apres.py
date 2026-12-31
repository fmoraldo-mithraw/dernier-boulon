# Le fusil de Killian se rachete et se rend aussi apres avoir dit la verite au sherif (FUSIL 3).
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
P2=33554432
def ou(nom,e=0): return [q[1:3] for q in folk(e) if nom in q[0] and not q[4]]
def la(pid,x,y,e=0): n=len(log()); cmd('look %d %d %d'%(h(x,y),e,P2+pid),wait=.6); return 'look nothing' not in log()[n:]
new(); cmd('caps 2000','sets bofusil_ 3','sets bofuscor 1','sets borosedw 1','sets bosoif__ 5','sets bofinsoi 4','give 41 2000')
print('=== le fusil, apres avoir dit la verite'); go(num('depot3'),122,134,0); time.sleep(1); meet('Rose',0); print(opts()); dit('Qui a le fusil'); print(opts()); shot('fa_rose'); dit('voir Corrigan'); bye()
go(num('depot2'),116,101,0); time.sleep(1); meet('Corrigan',0); print(opts()); dit('un fusil en gage'); shot('fa_corrigan'); print(opts()); dit('six cents dollars'); bye(); print(cmd('gets bofuspri')[-60:])
go(num('depot3'),122,134,0); time.sleep(1); meet('Rose',0); print(opts()); dit('[Lui rendre le fusil.]'); shot('fa_rendu'); print(opts()); bye(); print(cmd('gets bofuspri')[-60:])
print('ECHECS',FAIL)
