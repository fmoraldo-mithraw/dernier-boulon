"""python3 test/repete.py [parties...] : rejoue les parties de test/parties sans le jeu, avec le modele de verifie.py. Dit les pick() qui ne trouvent plus leur reponse
et les gv() faux. Avec --corrige, retrouve dans l'historique git ou menait l'ancienne reponse et recrit la partie avec le texte actuel : relire le diff. Ne connait que les dialogues : les combats, les objets ramasses et les scripts de carte ne sont joues que par le banc."""
import sys,os,re,random,types,collections,glob
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[1:]; s=open(H+'/verifie.py',encoding='utf-8').read(); sys.argv=['x']
s=s.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); exec(s[:s.index("# ---- forme")])
OPL=re.search(r"^OPS=.*$",s,re.M); exec(OPL.group(0) if OPL else ''); exec(s[s.index("MAPS={"):s.index("# ---- une question ne doit pas")]); exec(s[s.index("WIDE={}"):s.index("FREE={(")])
SHOW=collections.defaultdict(list)
for f in glob.glob('content/[0-9]*.txt'):
    for l in open(f,encoding='utf-8'):
        if l[0]=='@': q=[z.strip() for z in l[1:].split('|')]; SHOW[q[6] or q[1]].append(q[0])
for n in ('Basile','Firmin','Odile','Nino','Josette','Leo'): SHOW[n].append(n)
MACHINE={553:'BOCONSO',1820:'BOMANNE',174:None}; ITEM0=597; IT=['TAG','FIOLE','DOSSIER','LOG','REMEDE','RAPV','RAPP','FICHE','BILAN','CLE','COEUR','CAISSE','PAIN']
AREA={173:61,174:62,175:63,176:64,177:65,178:66,179:61,180:64,181:65,182:67,183:68,184:69,185:70,186:71}
class Tous(str):   # la foule : ces noms repondent a toutes les recherches
    __hash__=str.__hash__
    def __eq__(s,o): return True
    def __contains__(s,o): return True
PLAIN=lambda x:SEX.sub(lambda m:m.group(1),x)
OLD=collections.defaultdict(set)   # (personnage, ancien texte) -> noeuds ou menait la reponse, d'apres l'historique git
def history():
    import subprocess
    git=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout
    for c in git('log','--format=%h','--','content').split():
        for f in git('ls-tree','--name-only',c,'content/').split():
            if not re.search(r'/\d\d_',f): continue
            who=None
            for l in git('show',c+':'+f).split('\n'):
                m=re.match(r'^@ (\w+)|^\+([A-Z]\w+)\s*$',l)
                if m: who=m[1] or m[2]; continue
                m=re.match(r'^[-~] (\S+)(?: -?\d+ -?\d+)?(?: \{[^}]*\})? (.*)$',l)
                if m and who: OLD[who,PLAIN(m[2].split(' | ')[0].strip())].add(m[1].split('/')[0])
def run(name,quiet=False,fix=False):
    edits={}
    st={'day':50,'c':0,'area':61,'armor':0,'skill':30,'stat':5,'b0':6,'b1':9}; cur=[None,None]; bad=[]; G2={v:k for k,v in G.items()}; got=collections.Counter(); sk={}; ts={}; mp=[173]
    key8=lambda v:('bo'+v[3:].lower())[:8].ljust(8,'_') if v.startswith('$SF') else None
    def ckey(w): return w
    def c_(w):
        m=re.match(r'^([st])(\d+)(>=|<=|!=|=|<|>)(-?\d+)$',w)
        if m: return OPS[m[3]]((sk if m[1]=='s' else ts).get(int(m[2]),30 if m[1]=='s' else 5),int(m[4]))
        return cond(st,w,cur[0].name)
    def opts():
        if not cur[0] or cur[1] in(None,'.'): return []
        return [r for r in cur[0].nodes[cur[1]]['rep'] if not any(w.startswith('iq -') for w in r['b']) and all(c_(w) for w in r['b'] if is_cond(w))]
    def enter(n):
        cur[1]=n
        if n=='.': return
        for w in cur[0].nodes[n]['eff']: effect(st,w,cur[0].name,('',0,n),got)
        if n=='suite' or n.endswith('2') and len(cur[0].nodes[n]['rep'])>3:
            if not [r for r in opts() if r['to']!='.']: cur[1]='.' if n=='suite' else 'suite'
    line=[0]
    def out(t): bad.append(t); quiet or print('  !!!',t)
    def cmd(*a,**k):
        for x in a:
            z=x.split(); 
            if z[0]=='setg': st['$'+G2.get(int(z[1]),z[1])]=int(z[2])
            elif z[0]=='sets':
                m=[v for v in G if v.startswith('SF') and key8('$'+v)==z[1]]; (st.__setitem__('$'+m[0],int(z[2])) if m else out('variable inconnue '+z[1]))
            elif z[0]=='sk': sk[int(z[1])]=int(z[2])
            elif z[0]=='stat': ts[int(z[1])]=int(z[2])
            elif z[0]=='setm': st['m'+z[1]]=int(z[2])
            elif z[0]=='kill' and mp[0]==184: st['$SFRELAIS']=2   # Carmin
            elif z[0]=='days': st['day']+=int(z[1])
            elif z[0]=='give':
                p=int(z[1]); n=int(z[2])
                if p==41: st['c']+=n
                st['i'+z[1]]=st.get('i'+z[1],0)+n
                if 0<=p-ITEM0<len(IT): st['i%'+IT[p-ITEM0]]=st.get('i%'+IT[p-ITEM0],0)+n
        return ''
    def begin(p):
        cur[0]=p; world2(); cur[1]=None
        n='suit' if p.name=='BOIRIS' and st.get('party') else next((n for cs,n,l in p.starts if all(c_(w) for w in cs if is_cond(w))),None)
        if n is None: out('pas de debut pour '+p.name); return False
        enter(n); return True
    def world2():
        P=st.get('$PROG',0)
        if P in(12,14,15,16,19) and 1<=st.get('$MANNE',0)<5: st['$MANNE']=5; st['$MANNEJ']=st['day']
        for v,g in (('$SFRAVIT',495),('$SFSEAU',515),('$SFMAIRE',727),('$SFTROIS',297),('$SFSEPT',374)):
            if st.get(v,0): st['$'+INV.get(g,str(g))]=st[v]
        if st.get('$SFCABINE',0)>=1 or st.get('$SFDOCTEU',0)>=1: st['$695']=max(1,st.get('$SFCABINE',0))
        if st.get('$SFDOCTR',0): st['$375']=st['$SFDOCTR']+2
        elif st.get('$SFACCRE',0) in(1,2): st['$375']=st['$SFACCRE']
        r=st.get('$SFRELAIS',0); st['$694']=5 if r in(6,7) or r>=10 else 3 if r in(2,8) else 4 if r in(3,9) else 2 if r in(4,5) else 1 if r else st.get('$694',0)
        if st.get('$SFCOMPTE',0): st['$514']=1
        if st.get('$SFCORDES',0)>=2: st['$514']=st['$SFCORDES']
    lost=[0]
    def meet(who,e=0,n=0):
        lost[0]=0
        q=sorted([x for x in SHOW if who in x],key=lambda x:('?' in x,x!=who))      # la copie du niveau 7 s'appelle « Basile ? »
        if not q: quiet or print('  (foule ou inconnu)',who); cur[0]=None; return False
        return begin(npcs[SHOW[q[0]][min(n,len(SHOW[q[0]])-1)]])
    def seek(t):
        '''chemin de reponses vers celle qui remplace l'ancien texte t'''
        import copy
        p=cur[0]
        if p is None: return None
        goal=set().union(*[v for (w,x),v in OLD.items() if w==p.name and t in x] or [set()])-{'.','retour','suite'}
        keep=(copy.deepcopy(st),cur[1],lost[0]); seen=set(); todo=[([],keep[0],cur[1])]; res=None
        while todo and res is None:
            path,s0,n=todo.pop(0)
            if len(path)>3 or n in seen: continue
            seen.add(n); st.clear(); st.update(copy.deepcopy(s0)); cur[1]=n
            O=opts(); hit=next((r for r in O if t in PLAIN(r['t'][0])),None) if path else None; hit=hit or next((r for r in O if r['to'] in goal),None)
            if hit: res=path+[PLAIN(hit['t'][0])]; break
            for r in O:
                if r['to']=='.' or r['roll']: continue
                st.clear(); st.update(copy.deepcopy(s0)); cur[1]=n
                for w in r['b']:
                    if not is_cond(w): effect(st,w,p.name,('',0,''),got)
                enter(r['to']); todo.append((path+[PLAIN(r['t'][0])],copy.deepcopy(st),cur[1]))
        st.clear(); st.update(keep[0]); cur[1]=keep[1]; return res
    def pick(i,t,wait=0):
        if not isinstance(i,int): i,t=-1,i
        if fix and cur[0] and not lost[0] and not [r for r in opts() if t in PLAIN(r['t'][0])]:
            w=seek(t)
            if w: edits[i]=(t,w); quiet or print(f'  ~~ {cur[0].name}.{cur[1]} {t!r} => {w}'); return all([one(x) for x in w])
        return one(t)
    def one(t):
        L=[r for r in opts() if t in SEX.sub(lambda m:m.group(1),r['t'][0])]
        if not L:
            if lost[0]: return False
            lost[0]=1; out(f"{cur[0].name if cur[0] else '-'}.{cur[1]} : pick({t!r}) parmi {[SEX.sub(lambda m:m.group(1),r['t'][0]) for r in opts()]}"); return False
        r=L[0]
        for w in r['b']:
            if not is_cond(w): effect(st,w,cur[0].name,('',0,''),got)
        ok=r['roll'] is None or sk.get(r['roll'][0],30)+r['roll'][1]>=50; enter(r['to'] if ok else r['no']); world2(); OPEN[0]=0 if cur[1]=='.' else 1; return True
    def leave():
        cur[1]='.'
    def usex(x,y,e,pid,wait=0):
        lost[0]=0; m=MACHINE.get(pid&0xffffff)
        if m: begin(npcs[m])
        else: cur[0]=None; quiet or print('  (objet)',pid&0xffffff)
    def gv(i,v):
        world2(); r=st.get('$'+G2.get(i,str(i)),0)
        if r!=v: out(f'gv({i},{v}) : {r}')
    def go(m,*a): mp[0]=m; st['area']=AREA.get(m,61)
    def iris(): lost[0]=0; begin(npcs['BOIRIS'])
    OPEN=[0]; D=types.ModuleType('drv')
    class Any_(list):
        def __getattr__(s,n): return lambda *a,**k:None
    env=dict(cmd=cmd,meet=meet,pick=pick,leave=leave,usex=usex,gv=gv,close=leave,slay=lambda *a,**k:True,go=go,iris=iris,OPEN=OPEN,FAIL=[],new=lambda:None,shot=lambda *a,**k:None,show=lambda:'',log=lambda:'',key=lambda *a,**k:None,h=lambda x,y:0,folk=lambda e=0:[(Tous(n),0,0,0,0,0,0) for n in ('un','deux','trois')],options=lambda:({},''),talk=lambda *a,**k:False,W='',LOG='',ENV={},time=types.SimpleNamespace(sleep=lambda s:None),os=os,sys=sys,re=re,subprocess=types.SimpleNamespace(run=lambda *a,**k:None))
    D.__dict__.update(env); D.__all__=list(env); sys.modules['drv']=D
    src=open(H+f'/parties/{name}.py',encoding='utf-8').read(); import io,contextlib
    n_=[-1]
    def num(m): n_[0]+=1; return f'pick({n_[0]},'
    raw=src; src=re.sub(r'(?<!\w)pick\(',num,src)
    try:
        with contextlib.redirect_stdout(io.StringIO() if quiet else sys.stdout): exec(compile(src,name,'exec'),{'__file__':H+f'/parties/{name}.py','__name__':'x'})
    except Exception as x: out(f'{type(x).__name__} {x}')
    if fix and edits:
        n_[0]=-1
        def new(m):
            n_[0]+=1
            if n_[0] not in edits: return m[0]
            w=[x if x in m[0] else (x[:60] if x[:60].strip() else x) for x in edits[n_[0]][1]]
            s=' and '.join('pick('+repr(x)+')' for x in w); return '('+s+')' if len(w)>1 else s
        raw=re.sub(r"(?<!\w)pick\((?:'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")\)",new,raw); open(H+f'/parties/{name}.py','w',encoding='utf-8').write(raw)
    return bad
if __name__=='__main__':
    fix='--corrige' in A; A=[a for a in A if a!='--corrige']; fix and history()
    for n in A or sorted(os.path.basename(f)[:-3] for f in glob.glob(H+'/parties/*.py')):
        print('#####',n); b=run(n,fix=fix); print(f'== {n} : {len(b)} a revoir')
