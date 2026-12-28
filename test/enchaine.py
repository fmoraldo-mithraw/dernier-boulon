"""python3 test/enchaine.py [secondes] [SCRIPT...] : la relecture des enchainements, replique par replique.
Joue des milliers de parties, note ce qui se suit VRAIMENT (la replique affichee, puis les reponses proposees dessous, puis ce qui
repond), et ecrit une fiche par personnage dans work/enchaine/ ; puis une liste de soupcons a juger a la main.
  --neuf             n'ecrit que les noeuds changes depuis la derniere relecture (test/relu.txt)
  --relu [SCRIPT...] note comme relus ces personnages (tous si rien n'est dit)
La methode est dans test/RELECTURE.md."""
import sys,os,re,time,random,collections,pickle,subprocess,tempfile,hashlib
H=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[:]; FLAG={a for a in A[1:] if a.startswith('--')}; ARG=[a for a in A[1:] if not a.startswith('--')]
KID=os.environ.get('ENCHAINE'); T=int(ARG.pop(0)) if ARG and ARG[0].isdigit() else 40; ONLY=set(ARG)
s=open(H+'/verifie.py',encoding='utf-8').read(); sys.argv=['x']; s=s.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); s=s[:s.index("FREE={(")]
VIS=collections.Counter(); PAIR=collections.Counter(); COME=collections.Counter(); DEAD=collections.Counter(); AGAIN=collections.Counter(); SAID=collections.Counter(); OFF=collections.Counter(); TAKE=collections.Counter()   # TAKE : on prend plus volontiers la reponse la moins essayee
def safe(st,w,who):
    try: return cond(st,w,who)
    except Exception: return False
def shown(p,nd,st): return next((k for k,l in enumerate(nd['lines']) if l[0] and all(safe(st,w,p.name) for w in l[0] if is_cond(w)) and not any(w.startswith('iq ') for w in l[0])),-1)
# ---- ceux qui sont morts ou partis selon l'etat de l'histoire : en parler au present est suspect
GONEWHO={'Vasseur':lambda g:g('$PROG') in(14,16,19),'Brandt':lambda g:g('$PROG') in(14,19),'Corbin':lambda g:g('$PROG') in(14,19),'Auguste':lambda g:g('$PROG') in(14,19),'Bruno':lambda g:g('$PROG') in(14,19),
 'Paulin':lambda g:g('$PROG') in(14,19),'Solène':lambda g:g('$PROG') in(14,19),'Durance':lambda g:g('$BOS')==6,'Carmin':lambda g:g('$SFRELAIS') in(2,8),'Iris':lambda g:g('$IRIS') in(2,4,6,7),
 'Malor':lambda g:g('$CAGE')==3,'Colin':lambda g:g('$APPR')==3,'Morel':lambda g:g('$TROI') in(3,4,5),'Casimir':lambda g:g('$SFCORDES')==3,'Hautmont':lambda g:g('$SFRELAIS') in(6,7),'Aldric':lambda g:g('$SFRELAIS') in(6,7),
 'Berthe':lambda g:g('$SFRELAIS') in(6,7),'Ysolde':lambda g:g('$SFRELAIS') in(6,7),'Mélisande':lambda g:g('$SFRELAIS') in(6,7),'Guibert':lambda g:g('$SFRELAIS') in(6,7)}
NM={n:re.compile(r'(?<![\w-])'+n+r'(?![\w-])') for n in GONEWHO}; HAS={}
def has(t):
    if t not in HAS: HAS[t]=[n for n,r in NM.items() if r.search(t)]
    return HAS[t]
def look(p,cur,nd,st,frm):
    v=shown(p,nd,st); VIS[(p.name,cur,v)]+=1; COME[(p.name,cur,frm)]+=1; st['_v']=v
    t=(nd['lines'][v][1] if v>=0 else nd['text'])[0]; g=lambda k:st.get(k,0)
    for n in has(t):
        OFF[(p.name,cur,'dit',v,n)]+=1
        if GONEWHO[n](g): DEAD[(p.name,cur,'dit',v,n)]+=1
def offered(p,cur,q,st,R):
    PAIR[(p.name,cur,st['_v'],id(q))]+=1; g=lambda k:st.get(k,0)
    for n in has(q['t'][0]):
        OFF[(p.name,cur,'rep',id(q),n)]+=1
        if GONEWHO[n](g): DEAD[(p.name,cur,'rep',id(q),n)]+=1
    # une reponse deja donnee, qui avait change l'histoire, et qu'on propose encore
    if (p.name,q['t'][0]) in R: AGAIN[(p.name,cur,id(q))]+=1
    if st.get('_d',{}).get((p.name,q['t'][0]),st['_n'])<st['_n']: SAID[(p.name,cur,id(q))]+=1
def story(ws): return [w for w in ws if (SETQ.match(w) or SET.match(w) and w[0] in '$m' or w.startswith(('give ','take ','once ','karma ','xp ')))]
s=s.replace("        for depth in range(15):\n","        frm=None; st['_n']=st.get('_n',0)+1\n        for depth in range(15):\n",1)
s=s.replace("            if depth==14: break\n","            look(p,cur,nd,st,frm)\n            if depth==14: break\n",1)
s=s.replace("            r=random.choice(opts)\n","            for q in opts: offered(p,cur,q,st,st.setdefault('_r',set()))\n            r=random.choices(opts,[(1+TAKE[id(q)])**-.6 for q in opts])[0]; TAKE[id(r)]+=1; frm=id(r); st.setdefault('_d',{}).setdefault((p.name,r['t'][0]),st['_n'])\n",1)
s=s.replace("else r['no']\n    return got\n","else r['no']\n            if story(r['b']) or cur in p.nodes and story(p.nodes[cur]['eff']): st['_r'].add((p.name,r['t'][0]))\n    return got\n",1)
assert s.count('offered(p,cur')==1 and s.count("look(p,cur")==1 and "story(r['b'])" in s
s=s.replace("STUCK={}; CROWD=0","STUCK={}; CROWD=1",1)
exec(s)
# les reponses portent un numero stable d'un processus a l'autre
ALLR=[]; NUM={}
for p in npcs.values():
    for k,nd in p.nodes.items():
        for r in nd['rep']:
            if id(r) not in NUM: NUM[id(r)]=len(ALLR); ALLR.append(r)
if KID:
    t=time.time(); n=0
    while time.time()-t<T: play(int(KID)*100000+n,random.Random(n).choice((400,1500,4000))); n+=1
    z=lambda C:collections.Counter({tuple(('#',NUM[x]) if x in NUM and isinstance(x,int) and x>99999 else x for x in k):c for k,c in C.items()})
    pickle.dump([z(C) for C in (VIS,PAIR,COME,DEAD,AGAIN,OFF,SAID)],open(os.environ['ENCHAINE_F'],'wb')); sys.exit()
def fp(p,k,nd):
    x=[nd['text'],nd['eff']]+[(l[0],l[1]) for l in nd['lines']]+[(r['b'],r['t'],r['to'],r.get('no')) for r in nd['rep']]
    return hashlib.md5(re.sub(r"'l'?0",'l0',repr(x)).encode()).hexdigest()[:10]
LU=H+'/relu.txt'; READ=dict(l.split() for l in open(LU,encoding='utf-8') if len(l.split())==2 and l[0]!='#') if os.path.exists(LU) else {}
if '--relu' in FLAG:
    for p in npcs.values():
        if ONLY and p.name not in ONLY: continue
        for z in [z for z in READ if z.split('.')[0]==p.name]: del READ[z]
        for k,nd in p.nodes.items(): READ[p.name+'.'+k]=fp(p,k,nd)
    open(LU,'w',encoding='utf-8').write("# noeuds relus avec test/enchaine.py : nom du noeud, empreinte de son texte, de ses conditions et de ses reponses\n"+''.join(f'{a} {b}\n' for a,b in sorted(READ.items()))); print(len(READ),'noeuds relus'); sys.exit()
d=tempfile.mkdtemp(); L=[subprocess.Popen([sys.executable,A[0],str(T)],env=dict(os.environ,ENCHAINE=str(i),ENCHAINE_F=f'{d}/{i}')) for i in range(1,6)]
for x in L: x.wait()
for i in range(1,6):
    for C,D in zip((VIS,PAIR,COME,DEAD,AGAIN,OFF,SAID),pickle.load(open(f'{d}/{i}','rb'))): C.update(D)
sh=lambda w:re.sub(r'global_var\((\d+)\)',r'g\1',w.replace('$SF','&').replace('game_time / 864000','jour').replace('obj_is_carrying_obj_pid(dude_obj, ','porte('))
RUN=re.compile(r"\(?g?l?o?b?a?l?_?v?a?r?\(?\$PROG\)? < 12 or global_var\(\$PROG\) == 13 or global_var\(\$PROG\) == 17 or global_var\(\$PROG\) == 18\)?")
END_="global_var($PLAN) == 2 or global_var($BOS) == 3 or global_var($BOS) == 8 or global_var($PROG) == 12 or global_var($PROG) == 14 or global_var($PROG) == 15 or global_var($PROG) == 16 or global_var($PROG) == 19 or map_var(4) >= 1"
_sh=sh; sh=lambda w:_sh(RUN.sub('ABRI_ACTIF',w.replace(END_,'ABRI_SANS_GARDE'))).replace('global_var(','(')
cs=lambda ws,keep=is_cond:'{'+'; '.join(sh(w) for w in ws if keep(w))+'}' if any(keep(w) for w in ws) else ''
ef=lambda ws:'<'+'; '.join(sh(w) for w in ws if not is_cond(w) and not w.startswith('iq') and w!='met')+'>' if any(not is_cond(w) and not w.startswith('iq') and w!='met' for w in ws) else ''
O='work/enchaine'; os.makedirs(O,exist_ok=True); tot=new=0
for f in glob.glob(O+'/*.txt'): os.remove(f)
for p in npcs.values():
    if ONLY and p.name not in ONLY: continue
    out=[]
    for k,nd in p.nodes.items():
        tot+=1
        if '--neuf' in FLAG and READ.get(p.name+'.'+k)==fp(p,k,nd): continue
        new+=1; V=sum(c for (a,b,v),c in VIS.items() if (a,b)==(p.name,k)) if 0 else sum(VIS[(p.name,k,v)] for v in range(-1,len(nd['lines'])))
        out.append(f"\n== {k} {ef(nd['eff'])}"+('' if V else '   (JAMAIS JOUE)'))
        st_=[cs(c) or '{}' for c,z,_ in p.starts if z==k]
        if st_: out.append('   debut '+' ou '.join(st_))
        seen=set()
        for (a,b,x),c in COME.items():
            if (a,b)==(p.name,k) and x:
                t=ALLR[x[1]]; seen.add(t['t'][0]+(' [rate]' if t.get('no')==k and t['to']!=k else ''))
        for t in sorted(seen)[:12]: out.append('   > '+t)
        tag=lambda v:'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[v+1] if v<25 else '?'
        for v in [*range(len(nd['lines'])),-1]:
            c=VIS[(p.name,k,v)]; w,t=(nd['lines'][v][:2] if v>=0 else ([],nd['text'])); iq=any(z.startswith('iq') for z in w)
            out.append(f"  {tag(v)} {cs(w)}{' (idiot)' if iq else '' if c or not V else ' JAMAIS VUE'} {t[0]}")
        same=0
        for r in nd['rep']:
            if k=='suite' and 'retour' in p.nodes and any(r is q for q in p.nodes['retour']['rep']) and PAIR[(p.name,k,-1,('#',NUM[id(r)]))]*1==PAIR[(p.name,k,-1,('#',NUM[id(r)]))] : same+=1; continue
            vs=[v for v in range(-1,len(nd['lines'])) if PAIR[(p.name,k,v,('#',NUM[id(r)]))] and VIS[(p.name,k,v)]]; al=[v for v in range(-1,len(nd['lines'])) if VIS[(p.name,k,v)]]
            idi=any(z.startswith('iq -') for z in r['b']); w='' if vs==al else ' sous '+''.join(tag(v) for v in vs) if vs else '' if idi or not V else ' JAMAIS'
            out.append(f"   - {'(idiot) ' if idi else ''}{r['t'][0]}  {cs(r['b'])}{ef(r['b'])} ->{r['to']}{'/'+r['no'] if r.get('no') else ''}{w}")
        if same: out.append(f'   - ({same} reponses communes avec retour)')
    if out: open(f'{O}/{p.name}.txt','w',encoding='utf-8').write(f'#### {p.name} ({p.kind}, {p.file})'+'\n'.join(out)+'\n')
print(tot,'noeuds,',new,'a relire, dans',O)
# ---- sans jouer : une variante cachee par une plus generale placee avant elle, ou rendue impossible par l'effet de son propre noeud
def sat(w):   # les valeurs de 0 a 40 qu'une condition simple laisse a sa variable
    m=COND.match(w); return (m[1],{x for x in range(41) if OPS[m[2]](x,int(m[3]))}) if m and int(m[3])<40 else (w,None)
def implies(a,b):   # tout ce qui remplit les conditions b remplit aussi les conditions a
    A,B=[sat(w) for w in a],[sat(w) for w in b]; return all(any(k==q and (v is None and z is None or v is not None and z is not None and z<=v) for q,z in B) for k,v in A)
def after(eff):   # ce que les effets du noeud ont forcement laisse
    d={}
    for w in eff:
        m=SET.match(w); q=SETQ.match(w)
        if m: d[m[1]]={int(m[2])}
        elif w=='met': d['l0']={1}
        elif q and q[2]=='=': d['$'+q[1]]=set(range(41))-{int(q[3])}|{int(q[4])}
    return d
S=[]
for p in npcs.values():
    if ONLY and p.name not in ONLY: continue
    for k,nd in p.nodes.items():
        L_=nd['lines']; F=after(nd['eff'])
        for j,(w,t,_) in enumerate(L_):
            i=next((i for i in range(j) if implies([z for z in L_[i][0] if is_cond(z)],[z for z in w if is_cond(z)]) and [z for z in L_[i][0] if z.startswith('iq')]==[z for z in w if z.startswith('iq')]),None)
            if i is not None: S.append(('MASQUEE',f"{p.name}.{k} {cs(w)} derriere {cs(L_[i][0])} : {t[0][:90]}"))
            for z in w:
                a,b=sat(z) if is_cond(z) else (0,None)
                if b is not None and a in F and not b&F[a]: S.append(('IMPOSSIBLE',f"{p.name}.{k} {cs(w)} apres {ef(nd['eff'])} : {t[0][:90]}"))
        for r in nd['rep']:
            for z in r['b']:
                a,b=sat(z) if is_cond(z) else (0,None)
                if b is not None and a in F and not b&F[a]: S.append(('IMPOSSIBLE',f"{p.name}.{k} reponse {cs(r['b'])} apres {ef(nd['eff'])} : {r['t'][0][:90]}"))
    for j,(w,k,_) in enumerate(p.starts):
        i=next((i for i in range(j) if implies(p.starts[i][0],w)),None)
        if i is not None: S.append(('MASQUEE',f"{p.name} debut {k} {cs(w)} derriere {p.starts[i][1]} {cs(p.starts[i][0])}"))
for p in npcs.values():
    if ONLY and p.name not in ONLY: continue
    for k,nd in p.nodes.items():
        if nd['rep'] and all(r['to']=='.' and not r.get('no') for r in nd['rep'] if not any(w.startswith('iq -') for w in r['b'])) and not any(k==z[1] for z in p.starts) and not any(w in('hostile','fight','down','gate','vanish','vanish1','meurt','relance','leavef','fond','fade') or re.match(r'm\d+:=1$',w) for r in nd['rep'] for w in r['b']+nd['eff']) and p.kind!='none': S.append(('SORTIE SEULE',f"{p.name}.{k} {nd['text'][0][-90:]} / {' / '.join(r['t'][0] for r in nd['rep'])[:120]}"))
        V=sum(VIS[(p.name,k,v)] for v in range(-1,len(nd['lines'])))
        if not nd.get('old') or nd['lines']:
            for v in [*range(len(nd['lines'])),-1]:
                w,t=(nd['lines'][v][:2] if v>=0 else ([],nd['text']))
                if V>60 and not VIS[(p.name,k,v)] and not any(z.startswith('iq') for z in w): S.append(('MUETTE',f"{p.name}.{k} {cs(w)} {t[0][:110]}"))
                for n in has(t[0]):
                    a,b=DEAD[(p.name,k,'dit',v,n)],OFF[(p.name,k,'dit',v,n)]
                    if a>2: S.append(('MORT DIT',f"{n} {100*a//b}% {p.name}.{k} {cs(w)} {t[0][:260]}"))
        for r in nd['rep']:
            z=('#',NUM[id(r)])
            for n in has(r['t'][0]):
                a,b=DEAD[(p.name,k,'rep',z,n)],OFF[(p.name,k,'rep',z,n)]
                if a>2: S.append(('MORT REPONSE',f"{n} {100*a//b}% {p.name}.{k} {r['t'][0][:150]} {cs(r['b'])}"))
            c=AGAIN[(p.name,k,z)]
            t=r['t'][0]
            if SAID[(p.name,k,z)]>2 and c<=2 and '?' not in t and t[:1] not in '["' and r['to'] not in ('.','suite','encore','neuf2','lieux2','divers2') and k in('accueil','retour','suite','apres','fini','fin','sauve','promis') and r['to'] in p.nodes and not story(p.nodes[r['to']]['eff']) and not re.search(r'^(Je (veux|voudrais|viens chercher)|J.aimerais|Rappelez|Rappelle|Parle|Racontez|Reparlons|Donne|Il me faudrait|Il faudrait|Lisez|Relisez)',t) and not any(w.startswith(('barter','caps','hostile','fight')) for w in r['b']): S.append(('ANNONCE',f"{p.name}.{k} {t[:130]} {cs(r['b'])} ->{r['to']}"))
            if not nd.get('old') or 1:
                if re.search(r"\b(?:[Jj]e (?:me |m')?(?:suis|serai|serais|reste)|[Jj]'(?:étais|ai été)|[Jj]e ne (?:me |m')?(?:suis|serai)(?: pas)?) (?:pas |bien |très |vraiment |tout |désormais )*(?:[a-zé]+(?:é|i|u)|sûr|certain|prêt|content|seul|mort|perdu|venu|curieux|heureux|étranger|nouveau|obligé|désolé)\b(?!<)",re.sub(r'<[^>]*>','<',t)): S.append(('ACCORD',f"{p.name}.{k} {t[:140]}"))
            if c>2: S.append(('REDITE',f"{p.name}.{k} {r['t'][0][:130]} {cs(r['b'])}{ef(r['b'])} ->{r['to']} {ef(p.nodes[r['to']]['eff']) if r['to'] in p.nodes else ''}"))
seen=set(); f=open(O+'/_soupcons.txt','w',encoding='utf-8')
for a,b in sorted(S,key=lambda z:z[0]):
    if (a,re.sub(r'\.(retour|suite|accueil) ','. ',b)) in seen: continue
    seen.add((a,re.sub(r'\.(retour|suite|accueil) ','. ',b))); f.write(a+' | '+b+'\n')
f.close(); print(collections.Counter(a for a,b in seen))
