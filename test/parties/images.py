import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
S=('setg 680 1','setg 684 2','setg 672 1','setg 685 1','setg 690 3')
new(); cmd(*S); cmd('stat 0 9')
V=[('01_dernier_boulon',173,[(88,100,0)]),('02_usine',173,[(118,92,0)]),('03_enclos_et_dortoir',173,[(72,112,0)]),('04_galeries_trappe',173,[(126,67,2)]),('05_abri_porte',174,[(100,109,0)]),('06_abri_entree',174,[(106,76,0)]),('07_abri_quartiers',174,[(95,114,1)]),('08_abri_science',174,[(92,106,2)]),('08b_abri_cafeteria',174,[(105,92,2)]),('09_abri_commandement',174,[(133,112,2)]),('10_bonne_entente',175,[(92,104,0)]),('10b_salle_commune',175,[(82,103,0)]),('12_vis_a_vis',176,[(93,103,0)]),('12b_vis_a_vis_est',176,[(114,103,0)]),('13_providence',177,[(100,95,0)]),('13b_providence_manne',177,[(98,112,0)]),('14_peage',178,[(88,102,0)]),('14b_peage_file',178,[(76,101,0)]),('16_rivets_chez_bertille',179,[(106,80,0)]),('16b_rivets_cimetiere',179,[(92,126,0)]),('17_zero',180,[(96,104,0)]),('17b_zero_la_cage',180,[(106,112,0)]),('18_pas_encore',181,[(98,100,0)]),('19_neuf_cents',183,[(96,103,0)]),('19b_neuf_cents_barbecue',183,[(126,124,0)]),('20_bunker_surface',182,[(97,100,0)]),('21_bunker_niveau_1',182,[(101,98,1)]),('21b_bunker_infirmerie',182,[(116,110,1)]),('22_bunker_niveau_2',182,[(100,110,2)]),('23_bunker_archives',182,[(84,90,2)]),('24_bunker_conseil',182,[(121,84,2)])]
last=None
for n,m,p in V:
    x,y,e=p[0]
    if m!=last: go(m,x,y,e); last=m
    cmd(f'tele {h(x,y)} {e}',wait=2); shot('z'+n)
# une page avec toutes les photos : test/bench/photos/index.html
import shutil,html
D=W+'/photos'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
names={173:'Dernier Boulon',174:"L'Abri 47",175:'Bonne-Entente',176:'Vis-a-Vis',177:'Providence',178:'Le Peage',179:'Les Rivets',180:'Le Zero',181:'Les Pas-Encore',182:'Le bunker',183:'Neuf-Cents'}; out=[]; old=None
for n,m,p in V:
    if not os.path.exists(f'{W}/z{n}.jpg'): continue
    shutil.copy(f'{W}/z{n}.jpg',f'{D}/{n}.jpg')
    if m!=old: out.append(f'<h2>{names[m]}</h2>'); old=m
    out.append(f'<figure><img src="{n}.jpg" loading="lazy"><figcaption>{html.escape(n[n.index("_")+1:].replace("_"," "))}</figcaption></figure>')
open(D+'/index.html','w',encoding='utf-8').write('<!doctype html><meta charset="utf-8"><title>Dernier Boulon : les zones</title><style>body{background:#15120d;color:#d8c69a;font:16px Georgia,serif;margin:2em auto;max-width:1320px}figure{margin:0 0 1.6em}img{width:100%;border:1px solid #4a3d24}figcaption{color:#9c8b62;margin-top:.3em}h2{border-bottom:1px solid #4a3d24}</style><h1>La vallee de Dernier Boulon</h1>'+''.join(out))
print(len(out),'elements dans',D)
