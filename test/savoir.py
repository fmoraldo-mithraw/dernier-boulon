"""python3 test/savoir.py [secondes] : joue des conversations au hasard et signale toute reponse du joueur qui cite un nom
(personne, lieu, objet d'histoire) que rien de ce qu'il a lu dans cette partie ne lui a encore appris."""
import sys,re,os,time,random,collections
H=os.path.dirname(os.path.abspath(__file__)); src=open(H+'/verifie.py',encoding='utf-8').read(); T=int(sys.argv[1]) if len(sys.argv)>1 else 40; sys.argv=['x']
src=src.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); exec(src[:src.index("FREE={(")])
NAMES="Josette Nino Firmin Basile Odile Léo Gus Bertille Anselme Simone Blaise Marcel Clovis Rosalie Gaston Ferdinand Vasseur Corbin Brandt Auguste Solène Paulin Gaspard Bruno Iris Edmée Octave Ghislaine Moïse Narcisse Hortense Achille Célestin Perpétue Anicet Léonie Zoé Zéphyrin Malor Odette Denis Gédéon Casimir Anatole Félicité Séraphin Lazare Honorine Fulgence Charité Barnabé Agathe Placide Prudence Colin Ursule Fulbert Morel Durance Théodule Aldric Hautmont Berthe Mélisande Ysolde Guibert Gontran Colas Lambert Josse Taillefer Onésime Léonard Carmin Horace Clémence Tibère Dolorès Hubert Hector Hermine Ginette Pradel Tobias Raymond Régis Becky Metzger Harold Providence Vis-à-Vis Bonne-Entente Neuf-Cents Péage Rivets Pas-Encore Réserve Tribut Relais Church-City Confrérie Manne Coupe-Route Imprévus Collines Sérénité Protocole Bon-Voisin Peaudouce Conseil Portes Fenêtres Cabine Docteur Mérite Pairs Impairs Coeur bunker trappe interphone tampon certificat badge botte pétition".split()
RX={n:re.compile(r'(?<![\w-])'+re.escape(n)+r'(?![\w-])') for n in NAMES}
def names(t): return {n for n,r in RX.items() if n in t and r.search(t)}
START=names(open('src/Content.cs',encoding='utf-8').read())|{'Dernier','Gus'}
TOWN=names(open('content/14_town.txt',encoding='utf-8').read())
SHOWN={}
import glob
for f in glob.glob('content/[0-9]*.txt'):
    for l in open(f,encoding='utf-8'):
        if l[0]=='@': q=[z.strip() for z in l[1:].split('|')]; SHOWN[q[0]]=names(q[1]+' '+q[6])
def passes(st,w,who):
    try: return cond(st,w,who)
    except Exception: return False
bad=collections.Counter(); ok=collections.Counter(); note={}
def run(seed,steps):
    random.seed(seed); known=set(START); got=collections.Counter()
    st={'day':50,'c':500,'area':61,'armor':random.choice((0,1)),'skill':random.choice((20,60,120)),'stat':random.choice((4,6,9)),'$RATS':random.choice((0,3)),'683':0,'0':0}; st['$683']=random.choice((0,0,3,4)); st['$0']=0
    P=list(npcs.values())
    for _ in range(steps):
        p=random.choice(P); world(st)
        if p.kind=='vault' and st.get('$PROG',0)==14 or p.old or p.name.startswith('BOLIFT'): continue
        if p.kind in('vault','iris','none') and p.name not in('BOINTER','BOMANNE') and st.get('$PORTE',0)<2: continue
        if p.name in GONE and st.get(GONE[p.name][0],0) in GONE[p.name][1]: continue
        st['area']=WHERE.get(p.kind,random.choice((61,63,64,65,66,68)))
        cur='suit' if p.name=='BOIRIS' and st.get('party') else next((n for cs,n,l in p.starts if all(cond(st,c,p.name) for c in cs)),None)
        known|=SHOWN.get(p.name,set())
        for depth in range(15):
            if cur in(None,'.'): break
            nd=p.nodes[cur]
            text=next((l[1][0] for l in nd['lines'] if l[0] and all(passes(st,w,p.name) for w in l[0] if is_cond(w)) and not any(w.startswith('iq ') for w in l[0])),nd['text'][0]); known|=names(text)
            for w in nd['eff']: effect(st,w,p.name,(nd['file'],nd['line'],cur),got)
            if depth==14: break
            opts=[r for r in nd['rep'] if not any(w.startswith('iq -') for w in r['b']) and all(cond(st,w,p.name) for w in r['b'] if is_cond(w))]
            for r in opts:
                k=(r['file'],r['line'],p.name,cur); m=names(r['t'][0])-known
                if m: bad[k]+=1; note.setdefault(k,(r['t'][0],set()))[1].update(m)
                else: ok[k]+=1
            if not opts: break
            r=random.choice(opts); known|=names(r['t'][0])
            for w in r['b']:
                if not is_cond(w): effect(st,w,p.name,(r['file'],r['line'],r['to']),got)
            cur=r['to'] if r['roll'] is None or random.random()<.5 else r['no']
t0=time.time(); n=0
while time.time()-t0<T: run(n,random.choice((60,300,1500))); n+=1
print(n,'parties')
for k,c in sorted(bad.items()):
    t,m=note[k]; 
    if m<=TOWN and c<ok[k]: continue   # appris peut-etre au village, que ce controle ne joue pas
    print(f'{k[0][8:] if k[0].startswith("content") else k[0]}:{k[1]} {k[2]}.{k[3]} {100*c//(c+ok[k])}% sans savoir {",".join(sorted(m))} : {t[:110]}')
