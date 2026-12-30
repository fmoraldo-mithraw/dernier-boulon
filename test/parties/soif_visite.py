# Une capture de chaque batiment et de chaque zone de La Soif. PART=1 Depotville, 2 la campagne et l'Abri 48.
import sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name+r'2?\b',maps).group(1))
D1,D2,D3,VI,VT,GU,SO,FE,CO,PO,NC=[number(n) for n in ('depot1','depot2','depot3','vitrine','abri48','gue','source','ferme','compto','pompe','ncr2')]
V={1:[(D1,[('entree',97,139,0),('hopital',98,71,0),('hopital_dehors',101,82,0),('maison_a',106,104,0),('maison_b',120,84,0),('maison_c',137,91,0)]),
 (D2,[('fontaine',109,81,0),('palais_dehors',80,113,0),('palais',79,92,0),('palais_bureau',93,91,0),('palais_livres',69,92,0),('tribunal_dehors',91,142,0),('tribunal',92,130,0),('cellule',70,128,0),('police',69,141,0),('eaux_dehors',126,121,0),('eaux',135,119,0),('skumpitt_dehors',113,111,0),('skumpitt',113,99,0),('cobb',80,67,0),('maison_d',143,97,0),('maddox',113,141,0),('maison_e',119,131,0)]),
 (D3,[('hotel_dehors',100,113,0),('hotel',99,99,0),('hotel_chambre',102,86,0),('hotel_suite',82,101,0),('hotel_salle',112,100,0),('magasin_dehors',114,142,0),('magasin',120,133,0),('dortoir',99,65,0),('maison_f',140,100,0),('maison_g',76,122,0)]),(NC,[('tibbets',139,90,0)])],
 2:[(PO,[('pompe_dehors',103,111,0),('pompe',104,93,0)]),(GU,[('gue',98,108,0),('gue_agnes',98,93,0),('gue_doyenne',78,93,0),('gue_grange',117,95,0),('gue_caleb',110,122,0),('gue_maison',91,121,0),('gue_puits',129,101,0)]),
 (SO,[('source_sentier',66,111,0),('source',97,109,0),('source_tentes',118,117,0)]),(FE,[('ferme',112,111,0),('ferme_maison',105,92,0),('ferme_b',116,133,0)]),(CO,[('comptoir_dehors',98,109,0),('comptoir',98,95,0),('comptoir_yun',113,97,0),('comptoir_remise',127,111,0)]),
 (VI,[('vitrine_dehors',98,110,0),('vitrine',104,97,0)]),(VT,[('abri_accueil',108,106,0),('abri_hale',122,82,0),('abri_maquette',100,87,0),('abri_cantine',79,84,0),('abri_reserve',112,105,1),('abri_vestiaire',75,80,1),('abri_reserve_b',100,86,1),('abri_reserve_c',122,83,1),('abri_dormeurs',86,96,2),('abri_dormeurs_b',116,104,2),('abri_contrats',121,83,2)])]}[int(os.environ.get('PART') or 1)]
new(); m=re.findall(r'hour (\d+)',cmd('hour',wait=.3)); cmd('hours %d'%((12-(int(m[-1])//100 if m else 12))%24),wait=.5)
cmd('sets bosoif__ 3','sets boeaudep 1','sets bobadgev 1','sets bovisvte 1' if os.environ.get('PART')=='2' else 'sets bovisvte 0','sets boelepru 0')
for mp,l in V:
    go(mp,l[0][1],l[0][2],l[0][3]); time.sleep(1)
    if mp==PO: slay('adscorpion',0,9); cmd('endcombat','heal')
    for n,x,y,e in l: cmd(f'tele {h(x,y)} {e}',wait=1.3); shot('z_'+n)
print('ECHECS',FAIL)
