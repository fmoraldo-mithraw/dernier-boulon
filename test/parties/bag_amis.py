# Les affrontements des compagnons, joues par le combattant de bagarres.py, seul (sans le compagnon ni Danvers) : bag_amis:erdkeb, bag_amis:basset... Repere : c'est le pire des cas, en jeu on est toujours deux.
import os,re,sys
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bagarres.py'),encoding='utf-8').read(); exec(src[:src.index("names=[x for x")])
KEY,_,LV=os.environ['NOM'].split('_',2)[2].partition('_'); fois=int(os.environ.get('FOIS','4')); b=B[KEY]
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
g=re.search(r'Map="(\w+)"[^{}]*Key="'+KEY.upper()+'"',open('src/Trials.cs',encoding='utf-8').read())[1]
b['map']=int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+g.lower()+r'2?\b',maps)[1]); hard=g in ('CAMPKH','GUE','SOURCE')
b['at']={'fauxlu':(86,134),'erdkeb':(98,104)}.get(KEY,b['at'])          # la case d'ou l'on voit tout le monde : ailleurs, une tente ou une pile gene le tir
b['who']=[(w[0],w[1],w[2],w[4] if hard else w[3],w[4],w[5],*((16777216,)*0),w[6],w[7]) for w in b['who']]
for n in ([int(LV)] if LV else [5,10,15] if not hard else [10,15]):
    new(); go(b['map'],b['at'][0],b['at'][1],b['e']); q('garde 5',wait=2); l=[]
    for k in range(fois):
        r=None
        for essai in range(3):
            try: q('reprend 5',wait=3); r=une(KEY,b,'combat',n)
            except Exception as x: print('  relance',x); time.sleep(2); continue
            if r[2]: break
        l.append(r); print('  ',KEY,n,r,flush=True)
    z=[r for _,_,r in l if r]; print('RES %-8s niv %2d ennemis %s : gagnes %d/%d, pv %s, tours %s, soins %s'%(KEY,n,l[0][0],sum(r[0]=='GAGNEE' for r in z),len(z),['%s/%s'%(r[2],r[3]) for r in z],[int(r[1]) for r in z],[int(r[4]) for r in z]),flush=True)
print('ECHECS',FAIL)
