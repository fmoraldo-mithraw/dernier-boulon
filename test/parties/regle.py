# Regler une bande de la chasse sans refabriquer : elle est lue dans src/Trials.cs et posee par le banc. Une copie du fichier par bande : regle_ossekh.py, regle_togori.py... NIV et FOIS comme bagarres.py.
import sys,os,re,time
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bagarres.py'),encoding='utf-8').read(); exec(src[:src.index("names=[x for x")])
name=re.search(r'regle_([a-z]+)',os.path.basename(sys.argv[0]))[1]; T=open('src/Trials.cs',encoding='utf-8').read(); b=re.search(r'new Band\{(?:(?!new Band).)*?Key="'+name.upper()+r'".*?\}\}',T,re.S)[0]
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(n): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+n.lower()+r'2?\b',maps).group(1))
E=int((re.search(r',E=(\d)',b) or [0,0])[1]); mp=re.search(r'Map="(\w+)"',b)[1]; who=[(int(a),int(c),int(r),art.strip('"') if art[0]=='"' else 'haenro' if 'Woman' in art else 'hmboxb',int(l),int(m),int(hi),int(g),int(am)) for a,c,r,art,l,m,hi,g,am in re.findall(r'\((-?\d+),(-?\d+),(\d+),([\w."]+),(\d+),(\d+),(\d+),(\d+),(\d+)\)',b)]
log0=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','work','make.log'),encoding='utf-8',errors='replace').read(); tx,ty=map(int,re.search(r'togoril=(\d+),(\d+)',log0).groups())
SOUS=mp=='REPAIRE'; TEAM=int(re.search(r'Team=(\d+)',b)[1]) if SOUS else 249; at={'ossekh':(94,106),'hamekh':(104,108),'motekh':(86,110),'bataar':(86,86),'narans':(94,70),'kuchlu':(100,112),'togori':(tx+12,ty+4),'guetkh':(110,96),'guilde':(84,108),'hollba':(90,126)}[name]     # sous le motel, la carte pose la bande elle-meme : refabriquer d'abord
P['chasse']=dict(st=(7,7,8,4,5,9,7),sk={15:180,18:200},eq={15:(17,354,95,8,3),18:(381,354,95,8,5)}); XP[18]=171000
for n in [int(x) for x in os.environ.get('NIV','18').split(',')]:
    new(); q(*['sets bopo%s 1'%z for z in ('osse','hame','mote','bata','nara','kuch','togo','guet') if not (SOUS and name.startswith(z))],'sets bozebcav %d'%(0 if os.environ.get('BETES') else 1),'sets bozebmot 1','sets bogrifsu 1','sets bomotpas 1',*(['sets bo%s 2'%name] if SOUS else []),wait=.3); go(number(mp),at[0],at[1],E); q('garde 5',wait=2); l=[]
    for k in range(int(os.environ.get('FOIS','2'))):
        for essai in range(5):
            q('reprend 5',wait=3)
            try: prepare('chasse',n); break
            except TypeError: time.sleep(2)
        t=1 if n<14 else 2; SOUS or q(*['cree %d %d %d %d %d %d %d %d %s'%(w[4+t],w[0],w[1],E,249,w[7],w[8],w[2],w[3]) for w in who],wait=.4)
        q('tele %d %d'%(h(*at),E),wait=.5); q('auto 900 127 %d'%P['chasse']['eq'][n][2],wait=.3); q('vite 12',wait=.1); mark=len(log()); t=q('bagarre %d 0'%TEAM,wait=.3); e=re.search(r'bagarre (\d+)',t); r=None
        for _ in range(700):
            time.sleep(.3); r=re.search(r'BATAILLE (\w+) tours (\d+) pv (-?\d+)/(\d+) soins (\d+) restent (\d+)',log()[mark:])
            if r: break
        q('vite 1',wait=.1); l.append((e and e[1],r and r.groups())); print('  ',name,n,l[-1],flush=True)
    g=[r for _,r in l if r]; print('RES %-8s niv %2d ennemis %s : gagnes %d/%d, pv %s, tours %s, soins %s, restent %s'%(name,n,l[0][0],sum(r[0]=='GAGNEE' for r in g),len(g),['%s/%s'%(r[2],r[3]) for r in g],[int(r[1]) for r in g],[int(r[4]) for r in g],[int(r[5]) for r in g]),flush=True)
print('ECHECS',FAIL)
