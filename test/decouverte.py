"""python3 test/decouverte.py [secondes] : joue des parties au hasard et signale chaque reponse du joueur qui parle d'une chose (un nom commun peu courant :
remede, toux, trappe, petition...) que RIEN de ce qu'il a lu dans cette partie n'a encore evoquee. Fabien : pas de remede propose si on ne sait pas que quelqu'un est malade.
Une liste a juger a la main : le joueur a aussi le droit a ses propres mots."""
import sys,os,re,time,random,collections,unicodedata,subprocess,tempfile,pickle
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[:]; T=int(A[1]) if len(A)>1 else 45; s=open(H+'/verifie.py',encoding='utf-8').read(); sys.argv=['x']
s=s.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); s=s[:s.index("FREE={(")]
def stem(w): w=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c)); return re.sub(r'(e?s|x|e)$','',w)[:7]
def words_of(t): return {stem(w) for w in re.findall(r"[A-Za-zÀ-ÿ]{5,}",re.sub(r'<([^<>^]*)\^([^<>^]*)>',r' \1 \2 ',t))}
KNOWN=set(); note=collections.defaultdict(collections.Counter); shown=collections.Counter()
def read(t): KNOWN.update(words_of(t))
s=s.replace("            nd=p.nodes[cur]\n","            nd=p.nodes[cur]; read(next((l[1][0] for l in nd['lines'] if l[0] and all(safe(st,w,p.name) for w in l[0] if is_cond(w)) and not any(w.startswith('iq ') for w in l[0])),nd['text'][0]))\n",1)
s=s.replace("            r=random.choice(opts)\n","            for q in opts: judge(p,cur,q)\n            r=random.choice(opts); read(r['t'][0])\n",1)
s=s.replace("    for _ in range(steps):\n        p=random.choice(list(npcs.values()))","    KNOWN.clear(); read(START)\n    for _ in range(steps):\n        p=random.choice(list(npcs.values()))",1)
START="village usine mayor maire boutique arme arroyo tribu monde guerre"
def safe(st,w,who):
    try: return cond(st,w,who)
    except Exception: return False
exec(s)
# les mots que beaucoup de gens emploient ne disent rien : on ne garde que ceux de six personnages au plus
use=collections.defaultdict(set)
for p in npcs.values():
    for nd in p.nodes.values():
        for t in [nd['text'][0]]+[l[1][0] for l in nd['lines']]+[r['t'][0] for r in nd['rep']]:
            for w in words_of(t): use[w].add(p.name)
# seulement les noms : un mot qui suit le plus souvent un article ou un possessif
noun=collections.Counter(); seen_w=collections.Counter()
for p in npcs.values():
    for nd in p.nodes.values():
        for x in [nd['text'][0]]+[l[1][0] for l in nd['lines']]+[r['t'][0] for r in nd['rep']]:
            for a,w in re.findall(r"(?:(\b(?:le|la|les|un|une|des|du|au|aux|de|ce|cet|cette|ces|mon|ma|mes|ton|ta|tes|son|sa|ses|notre|nos|votre|vos|leur|leurs|quel|quelle|deux|trois)\s+|\b[ld]'))?([A-Za-zÀ-ÿ]{5,})",x,re.I): seen_w[stem(w)]+=1; noun[stem(w)]+=1 if a else 0
KEEP={w for w,u in use.items() if len(u)<=int(os.environ.get('MAX','18')) and noun[w]*2>=seen_w[w]}; W={}
def judge(p,cur,q):
    k=(q['file'],q['line'],p.name,q['t'][0]); shown[k]+=1
    if k not in W: W[k]=words_of(q['t'][0])&KEEP
    m=W[k]-KNOWN
    if m: note[k][tuple(sorted(m))+(cur,)]+=1
if len(A)>3:
    t=time.time(); n=0
    while time.time()-t<T: play(int(A[2])*100000+n,random.Random(n).choice((60,200,600))); n+=1
    pickle.dump((dict(note),shown),open(A[3],'wb')); sys.exit()
d=tempfile.mkdtemp(); L=[subprocess.Popen([sys.executable,A[0],str(T),str(i),f'{d}/{i}']) for i in range(1,5)]
for x in L: x.wait()
for i in range(1,5):
    a,b=pickle.load(open(f'{d}/{i}','rb')); shown+=b
    for k,c in a.items(): note[k]+=c
for k in sorted(note,key=lambda k:(str(k[0]),k[1])):
    n=sum(note[k].values())
    if n*100>=5*shown[k]:
        c=note[k].most_common(1)[0][0]; r=next(r for nd in npcs[k[2]].nodes.values() for r in nd['rep'] if r['t'][0]==k[3])
        print(f"{k[0]}:{k[1]} {k[2]}.{c[-1]} {100*n//shown[k]}% [{' '.join(c[:-1])}] {k[3][:88]}  {{{'; '.join(w for w in r['b'] if is_cond(w))[:90]}}}".replace('$SF','&').replace('global_var','g'))
