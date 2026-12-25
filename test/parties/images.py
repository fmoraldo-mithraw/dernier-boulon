import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('setg 680 1','setg 684 2','setg 672 1','setg 685 1','setg 690 3')
new(); cmd(*S); cmd('stat 0 9')
V=[('01_dernier_boulon',173,[(88,96,0)]),('03_cave_usine',173,[(0,0,1)]),('04_galeries_trappe',173,[(126,67,2)]),('05_abri_porte',174,[(100,109,0)]),('06_abri_entree',174,[(106,76,0)]),('07_abri_quartiers',174,[(95,114,1)]),('08_abri_science',174,[(92,106,2)]),('09_abri_commandement',174,[(133,112,2)]),('10_bonne_entente',175,[(92,104,0)]),('12_vis_a_vis',176,[(93,103,0)]),('13_providence',177,[(100,95,0)]),('14_peage',178,[(88,102,0)]),('16_les_rivets',179,[(96,108,0)]),('17_zero',180,[(96,104,0)]),('18_pas_encore',181,[(98,100,0)]),('19_neuf_cents',183,[(96,103,0)]),('20_bunker_surface',182,[(97,100,0)]),('21_bunker_niveau_1',182,[(101,98,1)]),('22_bunker_niveau_2',182,[(100,110,2)]),('23_bunker_archives',182,[(84,90,2)]),('10b_salle_commune',175,[(82,103,0)])]
last=None
for n,m,p in V:
    x,y,e=p[0]
    if n.startswith('03'): cmd('goto 173 0 0',wait=0.1); continue
    if m!=last: go(m,x,y,e); last=m
    cmd(f'tele {h(x,y)} {e}',wait=2); shot('z'+n)
