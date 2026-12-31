# Partie 'erdem_libre:signes' : les enseignes et le bassin seulement. Erdem s'eloigne de son piquet quand sa chaine tombe ; la trappe du collecteur est visible et descend ; les deux enseignes de Depotville sont la.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ami_sidonie.py'),encoding='utf-8').read(); exec(SRC[:SRC.index('# L\'amitie de Sidonie')])
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read(); num=lambda n: int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
def ou(nom): return [q[1:3] for q in folk(0) if nom in q[0]]
new(); cmd('stat 0 9','stat 3 9','sk 9 200','sk 13 200','sets bomiskha 1','sets bocampba 1','sets bocamptu 2'); go(num('campkh'),104,101,0); time.sleep(1); print(ou('Erdem')); shot('el_avant')
meet('Erdem',0); print(opts()); dit('cette chaîne'); print(opts()); dit('piquet'); shot('el_libre'); bye(); bye(); time.sleep(7); shot('el_apres'); z=ou('Erdem'); print(z); check(z and z[0]!=(106,96),'il s est eloigne : %s'%z)
print('=== la trappe'); go(num('collec'),127,79,0); time.sleep(1); shot('el_trappe'); n=len(log()); cmd('tele %d 0'%h(128,76),wait=1); cmd('use %d 0 %d'%(h(129,75),33554432+197),wait=4); cmd('where'); print(log()[n:][-200:]); check(' elev 1 ' in log()[n:],'on descend'); shot('el_bas')
print('=== les enseignes'); go(num('depot2'),81,114,0); time.sleep(1); shot('el_palais'); n=len(log()); cmd('look %d 0 %d'%(h(80,112),33554432+1060),wait=1); s=log()[n:]; print(s[:300]); check('PALACE' in s,'PALACE se lit')
go(num('depot1'),101,150,0); go(num('depot2'),112,155,0); time.sleep(1); shot('el_garnison'); n=len(log()); cmd('look %d 0 %d'%(h(118,152),33554432+1060),wait=1); s=log()[n:]; print(s[:300]); check('GARNISON' in s,'GARRISON se lit')
print('=== le bassin'); cmd('sets boeaudep 0'); go(num('pompe'),126,106,0); time.sleep(1); shot('el_eau0'); go(num('depot1'),101,150,0); cmd('sets boeaudep 2'); go(num('pompe'),126,106,0); time.sleep(1); shot('el_eau2')
print('ECHECS',FAIL)
