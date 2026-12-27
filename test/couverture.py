"""python3 test/couverture.py [secondes] : joue de longues parties au hasard (quatre processus) et dit ce que personne n'atteint jamais :
noeuds, reponses, variantes ; puis, pour chaque variable d'histoire, la part des longues parties qui finit a chaque valeur."""
import sys,os,collections,pickle,time,subprocess,tempfile
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[:]; T=int(A[1]) if len(A)>1 and A[1].isdigit() else 60
s=open(H+'/verifie.py',encoding='utf-8').read(); sys.argv=['x']; s=s.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); s=s[:s.index("FREE={(")]
VIS=collections.Counter();VAR=collections.Counter();OFF=collections.Counter();END=[]
def safe(st,w,who):
    try: return cond(st,w,who)
    except Exception: return False
def seen_(p,cur,nd,st):
    VIS[(p.name,cur)]+=1; v=next((k for k,l in enumerate(nd['lines']) if l[0] and all(safe(st,w,p.name) for w in l[0] if is_cond(w)) and not any(w.startswith('iq ') for w in l[0])),-1); VAR[(p.name,cur,v)]+=1
s=s.replace("            if depth==14: break\n","            seen_(p,cur,nd,st)\n            if depth==14: break\n",1).replace("STUCK={}; CROWD=0","STUCK={}; CROWD=1",1).replace("            r=random.choice(opts)\n","            for q in opts: OFF[(q['file'],q['line'],p.name,cur,q['t'][0])]+=1\n            r=random.choice(opts)\n",1).replace("    return got\n","    END.append(dict({k:v for k,v in st.items() if isinstance(v,(int,bool))},pas=steps)); return got\n",1)
exec(s)
if len(A)>3 and A[2]=='un':
    t=time.time(); n=0
    while time.time()-t<T: play(int(A[3])*100000+n,random.Random(n).choice((900,2500,4000))); n+=1
    pickle.dump((VIS,VAR,OFF,END),open(A[4],'wb')); sys.exit()
d=tempfile.mkdtemp(); L=[subprocess.Popen([sys.executable,A[0],str(T),'un',str(i),f'{d}/{i}']) for i in range(1,5)]
for x in L: x.wait()
for i in range(1,5):
    a,b,c,e=pickle.load(open(f'{d}/{i}','rb')); VIS+=a; VAR+=b; OFF+=c; END+=e
print(len(END),'parties')
for p in npcs.values():
    if p.name.startswith('BOLIFT'): continue
    m=[k for k in p.nodes if not VIS[(p.name,k)]]
    if m: print('NOEUD jamais joue ',p.name,', '.join(m))
once=set()
for p in npcs.values():
    for k,nd in p.nodes.items():
        for r in nd['rep']:
            if VIS[(p.name,k)]>20 and not OFF[(r['file'],r['line'],p.name,k,r['t'][0])] and not any(w.startswith('iq -') for w in r['b']) and (p.name,r['t'][0]) not in once and not any(OFF[(r['file'],r['line'],p.name,z,r['t'][0])] for z in('retour','suite')): once.add((p.name,r['t'][0])); print('REPONSE jamais proposee ',r['file'],r['line'],p.name+'.'+k,'{'+'; '.join(w for w in r['b'] if is_cond(w))[:120]+'}',r['t'][0][:60])
        for i,l in enumerate(nd['lines']):
            if l[0] and VIS[(p.name,k)]>60 and not VAR[(p.name,k,i)] and not any(w.startswith('iq') for w in l[0]): print('VARIANTE jamais montree ',p.name+'.'+k,l[0],l[1][0][:50])
E=[e for e in END if e['pas']>=2500]; print(len(E),'longues parties, issue par issue (en pour cent) :')
for v in sorted({k for e in E for k in e if k[0]=='$' and not k.startswith('$SFBR')}):
    c=collections.Counter(e.get(v,0) for e in E)
    if 1<len(c)<14: print(' ',v.replace('$SF','&'),' '.join(f'{k}:{100*n/len(E):.0f}' for k,n in sorted(c.items())))
