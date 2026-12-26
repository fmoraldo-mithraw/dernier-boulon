#!/usr/bin/env python3
"""Relit tous les dialogues sans le jeu : fautes de forme, noeuds perdus, recompenses qui se repetent, parties jouees au hasard.
Usage : python3 test/verifie.py [nombre de parties]      (rien n'est ecrit ; code de sortie 1 s'il y a une erreur)"""
import re,glob,random,sys,os,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=''.join(open(f,encoding='utf-8').read() for f in ('src/Dsl.cs','src/Arc.cs','src/Make.cs','src/Content.cs'))
def suites(raw):   # comme Dsl.Suites : "% phrase" donne le noeud "suite", ou menent les retours en cours de conversation
    o=[]; a=0
    while a<len(raw):
        b=a+1
        while b<len(raw) and not re.match(r'@|\+[A-Z]',raw[b]): b+=1
        has=any(s.startswith('%') for s in raw[a:b])
        for i in range(a,b):
            s=raw[i].rstrip()
            if not has: o.append((i+1,s)); continue
            if s=='%': continue
            if s.startswith('%'): o+=[(i+1,'= suite'),(i+1,s[1:].strip()),(i+1,'+ retour,suite')]; continue
            if s.startswith('+ '):
                z=[q.strip() for q in s[2:].split(',')]
                if 'retour' in z and 'suite' not in z: z.append('suite')
                s='+ '+','.join('retour' if q=='retour!' else q for q in z)
            elif s[:2] in('- ','~ '): s=re.sub(r'^([-~] )(\w+/)?retour(?=[ /])',lambda m:m[1]+(m[2] or '')+'suite',s)
            o.append((i+1,s))
        a=b
    return o
G={k:int(v) for k,v in re.findall(r'\["([A-Z]+)"\]=(\d+)',open('src/Dsl.cs',encoding='utf-8').read())}; INV={v:k for k,v in G.items()}
ITEMS=set(re.findall(r'^\s*Item\("([A-Z]+)"',open('src/Arc.cs',encoding='utf-8').read(),re.M))|{'IRISPID'}
AREAS={'A_DB':61,'A_AB':62,'A_BE':63,'A_VV':64,'A_PR':65,'A_PE':66,'A_BK':67,'A_NC':68,'A_RL':69,'A_AV':70,'A_EG':71}
errors=[]; warns=[]
def err(f,n,t): errors.append(f'{f}:{n}: {t}')
def warn(f,n,t): warns.append(f'{f}:{n}: {t}')
SEX=re.compile(r'<([^<>^]*)\^([^<>^]*)>')
def letters(f,n,t,what):
    for k in (1,2):
        u=SEX.sub(lambda m:m.group(k),t)
        bad={c for c in u if ord(c)>255 or c in 'ÉÀÊÈÇ|{}^<>¦'}
        if bad: err(f,n,f'lettre interdite {sorted(bad)} ({what}) : {u[:60]}')
def two(f,n,s):
    if ' | ' not in s: err(f,n,'pas d\'anglais : '+s[:60]); return s,s
    a,b=s.split(' | ',1); letters(f,n,a.strip(),'fr'); letters(f,n,b.strip(),'en')
    if ' | ' in b: err(f,n,'trois langues ?')
    return a.strip(),b.strip()
COND=re.compile(r'^(\$[A-Z]+|[mlst]\d+|i%?\w+|c)(>=|<=|!=|=|<|>)(-?\d+)$')
SETQ=re.compile(r'^\$([A-Z]+)(=|!=|<)(-?\d+)\?(\d+)$'); SET=re.compile(r'^(\$[A-Z]+|[ml]\d+):=(-?\d+)$')
WORDS={'hostile','fight','heal','healher','fade','vanish','vanish1','embuscade','charge','down','gate','join','waitf','leavef','near','far','barter'}
def is_cond(w): return w.startswith('x(') or w in('met','room','room=0') or w.startswith('fresh ') or re.match(r'^area \d',w) or COND.match(w)
def known(f,n,w):
    for v in re.findall(r'\$([A-Z_]+)',w):
        if v not in G and v not in AREAS and not v.startswith('M_'): err(f,n,'variable inconnue $'+v)
    for v in re.findall(r'%([A-Z]+)',w):
        if v not in ITEMS: err(f,n,'objet inconnu %'+v)
    if w.startswith('x(') and w.count('(')!=w.count(')'): err(f,n,'parentheses : '+w)
def words(f,n,body,tests):
    out=[w.strip() for w in body.split(';') if w.strip()]
    for w in out:
        known(f,n,w); a=w.split(' ')
        ok=is_cond(w) or SETQ.match(w) or SET.match(w) or re.match(r'^x\$[A-Z]+:=today$',w) or re.match(r'^\$SF[A-Z]+\+\d+$',w) or w in WORDS or a[0] in('msg','iq') or (a[0] in('xp','caps','karma','mark','go','barter') and len(a)==2) or (a[0] in('give','take','once') and len(a)==3) or (a[0]=='area' and a[1][0]=='$')
        if not ok: err(f,n,'incompris : '+w)
        if tests and not is_cond(w) and a[0]!='iq': err(f,n,'effet dans une condition : '+w)
    return out
class Npc:
    def __init__(s,name,kind,f): s.name,s.kind,s.file=name,kind,f; s.starts=[]; s.nodes={}; s.old=kind=='old'
npcs={}; OLD={}
def node(f,n,eff): return dict(eff=eff,lines=[],rep=[],text=('',''),line=n,file=f)
def old_nodes():
    t=open('src/Content.cs',encoding='utf-8').read()
    for m in re.finditer(r'public static D (\w+)\(\)\{ var d=new D\("(\w+)"(.*?)return d\.Done\(\);',t,re.S): OLD[m.group(1)]=set(re.findall(r'd\.N\("(\w+)"',m.group(3)))
old_nodes()
def load():
    for path in sorted(glob.glob('content/??_*.txt')):
        f=os.path.basename(path); who=None; attach=[]; cur=None; wants=False
        for n,raw in suites(open(path,encoding='utf-8').read().split('\n')):
            raw=re.sub(r'&([A-Z]+)(?= ?[=:!<>+])',lambda m:(G.setdefault('SF'+m.group(1),9000+len(G)),'$SF'+m.group(1))[1],raw)   # &NOM : variable de sfall
            s=raw.rstrip('\n').rstrip()
            if not s: continue
            if wants: who.nodes[cur]['text']=two(f,n,s); wants=False; continue
            if s[0]=='@':
                z=[x.strip() for x in s[1:].split('|')]
                if len(z)!=8: err(f,n,'en-tete a %d champs'%len(z)); z+=['']*8
                for x in z[1:5]+z[6:8]: letters(f,n,x,'en-tete')
                who=npcs[z[0]]=Npc(z[0],z[5],f); continue
            if s[0]=='!': two(f,n,s[1:].strip()); who.look=1; continue
            if s[0]=='+' and s[1:2].isupper():
                name=s[1:].strip()
                if name not in OLD: err(f,n,'inconnu '+name); continue
                who=npcs.setdefault(name,Npc(name,'old',f))
                for z in OLD[name]: who.nodes.setdefault(z,dict(node(f,0,[]),old=1))
                continue
            rest=s[1:].strip()
            if s[0]=='+':
                attach=[z.strip() for z in rest.split(',')]
                if len(attach)==1: cur=attach[0]
                for z in attach:
                    if z not in who.nodes: err(f,n,'pas de noeud '+z)
                continue
            a,b=rest.find('{'),rest.find('}'); head=rest if a<0 else rest[:a].strip(); body='' if a<0 else rest[a+1:b]; text='' if a<0 else rest[b+1:].strip()
            if s[0]=='*': who.starts.append((words(f,n,body,True),head,n))
            elif s[0]=='=':
                if head in who.nodes: err(f,n,'deux fois '+head)
                w=words(f,n,body,False); cur=head; attach=[head]; who.nodes[head]=node(f,n,w); wants=True
                if any(is_cond(x) and x!='met' for x in w): err(f,n,'condition dans un noeud')
            elif s[0]=='?': who.nodes[cur]['lines'].append((words(f,n,body,True),two(f,n,text),n))
            elif s[0] in '-~':
                w=words(f,n,body,False); r=dict(b=w,t=two(f,n,text),line=n,file=f,roll=None)
                if s[0]=='-': r['to']=head
                else:
                    z=head.split(' '); r['to'],r['no']=z[0].split('/'); r['roll']=(int(z[1]),int(z[2]))
                    if any(re.match(r'^(xp|give|karma) ',x) or SET.match(x) and x[0]=='$' for x in w): warn(f,n,'effet donne avant le jet, meme rate')
                for z in attach: who.nodes[z]['rep'].append(r)
            else: err(f,n,'ligne ? '+s[:40])
load()
# ---- forme
seen=collections.Counter()
for p in npcs.values():
    targets={s[1] for s in p.starts}
    for name,nd in p.nodes.items():
        for r in nd['rep']:
            for t in (r['to'],r.get('no')):
                if t and t!='.':
                    targets.add(t)
                    if t not in p.nodes: err(r['file'],r['line'],'noeud absent '+t)
        if not nd.get('old'):
            if not nd['rep']: err(nd['file'],nd['line'],'aucune reponse dans '+name)
            elif not any(all(not is_cond(w) for w in r['b']) for r in nd['rep']): warn(nd['file'],nd['line'],'toutes les reponses ont une condition : '+name)
            for t in [nd['text']]+[l[1] for l in nd['lines']]:
                for k,lang in ((0,'fr'),(1,'en')):
                    if len(t[k])>430: warn(nd['file'],nd['line'],f'texte long ({len(t[k])}, {lang}) : {name}')
            for a in range(len(nd['lines'])):
                if not nd['lines'][a][0]: err(nd['file'],nd['lines'][a][2],'variante sans condition')
    for name,nd in p.nodes.items():
        if name not in targets and not nd.get('old') and name not in('suit','attente'): err(nd['file'],nd['line'],'noeud jamais atteint : '+name)
# ---- traduction des textes du code
TR={}
for n,l in enumerate(open('content/tr.txt',encoding='utf-8'),1):
    if l.strip(): a,b=two('tr.txt',n,l.rstrip('\n')); TR[a]=b
used=set()
for m in re.finditer(r'"((?:[^"\\]|\\.)*)"',SRC):
    t=m.group(1).replace('\\"','"')
    if '¦' in t:
        a,b=t.split('¦',1)
        for x in (a,b): letters('src',0,x.replace('\\n',' '),'code')
    elif t in TR: used.add(t)
for t in TR:
    if t not in used and t not in('Basile','Firmin','Odile','Nino','Josette','Léo','Gus','Iris'): warn('tr.txt',0,'traduction inutile : '+t[:70])
for m in re.finditer(r'd\.(?:N|Line|R|Roll)\("[^"]*","((?:[^"\\]|\\.)*)"',open('src/Content.cs',encoding='utf-8').read()):
    if m.group(1).replace('\\"','"') not in TR: err('Content.cs',0,'pas d\'anglais : '+m.group(1)[:70])
# ---- parties au hasard
OPS={'>=':lambda a,b:a>=b,'<=':lambda a,b:a<=b,'=':lambda a,b:a==b,'!=':lambda a,b:a!=b,'<':lambda a,b:a<b,'>':lambda a,b:a>b}
def evalx(st,w):
    e=re.sub(r'\$(SF[A-Z]+)',lambda m:str(st.get('$'+m.group(1),0)),w[1:]); e=re.sub(r'\$([A-Z]+)',lambda m:str(G[m.group(1)]),e)
    e=re.sub(r'global_var\((\d+)\)',lambda m:str(st.get('$'+INV.get(int(m.group(1)),m.group(1)),0)),e)
    e=re.sub(r'obj_is_carrying_obj_pid\(dude_obj, %([A-Z]+)\)',lambda m:str(st.get('i%'+m.group(1),0)),e)
    e=e.replace('(game_time / 864000)',str(st['day'])).replace('party_member_obj(%IRISPID) == self_obj','0').replace('party_member_obj(%IRISPID)',str(st.get('party',0)))
    e=re.sub(r'party_member_obj\(\d+\)','0',e).replace('critter_inven_obj(dude_obj, 0)',str(st['armor'])).replace('elevation(self_obj)','0').replace('bwand','&')
    e=re.sub(r'map_var\((\d+)\)',lambda m:str(st.get('m'+m.group(1),0)),e)
    if 'critter' in e: return False
    return bool(eval(e))
def cond(st,w,who):
    if w=='met': return st.get('l0'+who,0)==1
    if w=='room': return True
    if w=='room=0': return False
    if w.startswith('fresh '): return not st.get('$ONCE',0)>>int(w.split()[1])&1
    if w.startswith('area '): return st['area']==int(w.split()[1])
    if w.startswith('x('): return evalx(st,w)
    v,o,x=COND.match(w).groups(); k=v+(who if v[0]=='l' else ''); return OPS[o](st.get(k,{'s':st['skill'],'t':st['stat']}.get(v[0],0)),int(x))
# ---- une question ne doit pas retomber sur le menu : il faut une reponse
for p in npcs.values():
    for k,nd in p.nodes.items():
        for r in nd['rep']:
            if r['to'] in('suite','retour') and '?' in r['t'][0] and not any(w.startswith('barter') for w in r['b']): warn(r['file'],r['line'],f'question sans reponse, elle ramene au menu : {p.name}.{k}')
# ---- une variable d'histoire lue doit etre posee quelque part (dialogue ou code)
ALL=''.join(open(f,encoding='utf-8').read() for f in glob.glob('content/[0-9]*.txt'))
for v in sorted({x for x in re.findall(r'&([A-Z]+)(?= ?[=!<>])',ALL)}):
    if not re.search(r'&%s(:=|\+|[=!<]+-?\d+\?)'%v,ALL) and not re.search(r'(Key|Knows)\("%s"\)'%v,SRC): err('content',0,'variable lue mais jamais posee : &'+v)
WIDE={}; gain=collections.defaultdict(collections.Counter); states=collections.defaultdict(set)
def effect(st,w,who,key,got):
    a=w.split(' ')
    if w=='met': st['l0'+who]=1
    elif a[0]=='once':
        if not st.get('$ONCE',0)>>int(a[1])&1: got[('xp',)+key]+=1
        st['$ONCE']=st.get('$ONCE',0)|1<<int(a[1])
    elif a[0]=='mark': st['$ONCE']=st.get('$ONCE',0)|1<<int(a[1])
    elif a[0] in('xp','karma') and int(a[1])>0: got[(a[0],)+key]+=1
    elif a[0]=='caps':
        n=int(a[1]); 
        if n<0 and st.get('c',0)<-n: warn(key[0],key[1],'paiement sans argent : '+w)
        st['c']=max(0,st.get('c',0)+n)
        if n>0: got[('caps',)+key]+=1
    elif a[0]=='give': st['i'+a[1]]=st.get('i'+a[1],0)+int(a[2])
    elif a[0]=='take':
        if st.get('i'+a[1],0)<int(a[2]): warn(key[0],key[1],'objet pris sans test : '+w)
        st['i'+a[1]]=max(0,st.get('i'+a[1],0)-int(a[2]))
    elif w=='join': st['party']=1
    elif w=='leavef': st['party']=0
    elif re.match(r'^x\$',w): st['$'+re.match(r'^x\$([A-Z]+)',w).group(1)]=st['day']
    elif re.match(r'^\$SF[A-Z]+\+\d+$',w): v,y=w.split('+'); st[v]=st.get(v,0)+int(y)
    elif SETQ.match(w):
        v,o,x,y=SETQ.match(w).groups()
        if OPS[o](st.get('$'+v,0),int(x)): st['$'+v]=int(y); states[v].add(int(y))
    elif SET.match(w):
        v,y=SET.match(w).groups(); st[v+(who if v[0]=='l' else '')]=int(y)
        if v[0]=='$': states[v[1:]].add(int(y))
def world(st):
    P=st.get('$PROG',0); B=st.get('$BOS',0)
    if P in(12,14,15,16,19) and 1<=st.get('$MANNE',0)<5: st['$MANNE']=5; st['$MANNEJ']=st['day']
    st['c']=st.get('c',0)+random.choice((0,0,200)); st['day']+=random.choice((0,0,1,3))
    if st.get('$DOSE',0)==1 and random.random()<.1 and st.get('i%FIOLE',0): st['$DOSE']=2; st['$EAU']=1; st['i%FIOLE']-=1
    if st.get('$PORTE',0)==0 and st.get('$RATS',0)==3: st['$PORTE']=1
# ceux qui s'en vont pour de bon
GONE=dict(BOMALOR=('$CAGE',(2,3)),BOCOLIN=('$APPR',(3,)),BOBLAIS=('$GOUL',(3,5)),BOPOTEA=('$TROI',(2,3,4,6)),BOBRULE=('$SOLE',(4,)))
WHERE=dict(vault=62,fort=67,iris=62,none=62)
def play(seed,steps=400):
    random.seed(seed); smart=random.random()>.12
    st={'day':50,'c':500,'area':61,'armor':random.choice((0,1)),'skill':random.choice((20,60,120)),'stat':random.choice((4,6,9)),'$RATS':random.choice((0,3)),'683':0,'0':random.choice((0,-400,800))}; st['$'+'683']=random.choice((0,0,3,4)); st['$'+'0']=st['0']; st['$LEO']=random.choice((0,3,3,4)); got=collections.Counter(); st['i81']=random.choice((0,3)); st['i40']=1; st['i125']=1
    for _ in range(steps):
        p=random.choice(list(npcs.values())); world(st)
        if p.kind=='vault' and st.get('$PROG',0)==14 or p.old or p.name.startswith('BOLIFT'): continue
        if p.kind in('vault','iris','none') and p.name not in('BOINTER','BOMANNE') and st.get('$PORTE',0)<2: continue
        if p.name in GONE and st.get(GONE[p.name][0],0) in GONE[p.name][1]: continue
        st['area']=WHERE.get(p.kind,random.choice((61,63,64,65,66,68)))
        if p.name=='BOIRIS' and st.get('party'): cur='suit'
        else: cur=next((n for cs,n,l in p.starts if all(cond(st,c,p.name) for c in cs)),None)
        for depth in range(15):
            if cur in(None,'.'): break
            nd=p.nodes[cur]
            for w in nd['eff']: effect(st,w,p.name,(nd['file'],nd['line'],cur),got)
            if depth==14: break
            opts=[]
            for r in nd['rep']:
                iq=next((int(w.split()[1]) for w in r['b'] if w.startswith('iq ')),4 if r['to']!='.' else 0)
                if (iq<0)==smart and iq!=0: continue
                if all(cond(st,w,p.name) for w in r['b'] if is_cond(w)): opts.append(r)
            n=sum(max(1,-(-len(r['t'][0])//62)) for r in opts); w=WIDE.setdefault((p.name,cur),[0,0,0]); w[0]+=1; w[1]+=n>8; w[2]=max(w[2],n)   # une fenetre montre huit lignes de reponses
            if not opts:
                if smart and nd['rep']: warn(nd['file'],nd['line'],'plus aucune reponse dans '+cur)
                break
            r=random.choice(opts)
            for w in r['b']:
                if not is_cond(w): effect(st,w,p.name,(r['file'],r['line'],r['to']),got)
            cur=r['to'] if r['roll'] is None or random.random()<.5 else r['no']
    return got
FREE={('03_vasse.txt','paye'),('09_gaspa.txt','des_gagne')}   # la paye de la semaine, et les des
N=int(sys.argv[1]) if len(sys.argv)>1 else 1500; worst={}
for s in range(N):
    for k,c in play(s).items():
        if c>1 and (k[1],k[3]) not in FREE and c>worst.get(k,0): worst[k]=c
for k,c in sorted(worst.items(),key=lambda z:-z[1]): err(k[1],k[2],f'{k[0]} donne {c} fois dans une partie ({k[3]})')
for (w,n),(tot,big,top) in sorted(WIDE.items()):
    if big*50>tot: warn(npcs[w].file,npcs[w].nodes[n]['line'],f'menu trop long {100*big//tot} fois sur cent, {top} lignes : {w}.{n}')
words_=sum(len((nd['text'][0]+' '.join(l[1][0] for l in nd['lines'])+' '.join(r['t'][0] for r in nd['rep'])).split()) for p in npcs.values() for nd in p.nodes.values())
for w in sorted(set(warns)): print('  ',w)
for e in errors: print('!!!',e)
print(f'{len(npcs)} personnages, {sum(len(p.nodes) for p in npcs.values())} noeuds, {words_} mots en francais, {N} parties au hasard, {len(errors)} erreurs, {len(set(warns))} avertissements'); sys.exit(1 if errors else 0)
