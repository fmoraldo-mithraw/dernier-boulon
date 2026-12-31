# Le duel de la piscine du motel : la bete attaque celui qui descend, et les Khans regardent (equipe 361, plus 282). Le combat ne doit pas gagner le motel.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
new(); cmd('sets bochasse 3','xp 120000','hp 400') ; go(num('motel'),60,122,0); time.sleep(2); print([q[:3] for q in folk(0)][:16]); shot('dm_avant'); cmd('sets boareneb 1'); n=len(log())
cmd('tele %d 0'%h(97,99),wait=1); cmd('auto 900 127'); time.sleep(14); s=log()[n:]; print(s[-2500:]); shot('dm_duel'); t=cmd('getg bomotekh') if False else ''
time.sleep(10); shot('dm_duel2'); print([q for q in folk(0)][:16]); print('ECHECS',FAIL)
