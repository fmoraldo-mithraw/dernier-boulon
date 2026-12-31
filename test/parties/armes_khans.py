# Les bandes de la suite tiennent leur arme avant le combat : le camp des os, le hameau, le motel, le camp khan.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
new(); cmd('sets bochasse 1','sets bomiskha 1')
for m,x,y in (('campos',84,112),('hameau',70,112),('campkh',72,112)): go(num(m),x,y,0); time.sleep(3); print(m,[q[:3] for q in folk(0)][:12]); [bye() for _ in range(2)]; shot('ak_'+m)
go(num('campos'),103,109,0); time.sleep(3); bye(); bye(); shot('ak_os'); go(num('campkh'),104,108,0); time.sleep(3); bye(); bye(); shot('ak_kh')
print('=== le duel de la piscine'); go(num('motel'),104,109,0); time.sleep(2); bye(); bye(); cmd('sets boareneb 1'); n=len(log()); cmd('tele %d 0'%h(99,99),wait=6); s=log()[n:]; print(s[-900:]); shot('ak_duel'); t=cmd('sets?') if False else ''
time.sleep(4); shot('ak_duel2'); print(log()[n:].count('attaqu'),[l[:110] for l in log()[n:].split('\n') if 'ombat' in l or 'tire' in l or 'touch' in l][:12])
print('ECHECS',FAIL)
