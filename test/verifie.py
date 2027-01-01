#!/usr/bin/env python3
"""Relit tous les dialogues sans le jeu : fautes de forme, noeuds perdus, recompenses qui se repetent, parties jouees au hasard.
Usage : python3 test/verifie.py [nombre de parties]      (rien n'est ecrit ; code de sortie 1 s'il y a une erreur)"""
import re,glob,random,sys,os,collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SRC=''.join(open(f,encoding='utf-8').read() for f in ('src/Dsl.cs','src/Texts.cs','src/Items.cs','src/Talk.cs','src/Crowds.cs','src/Late.cs','src/Things.cs','src/Station.cs','src/Bottom.cs','src/Begun.cs','src/Checks.cs','src/MapScripts.cs','src/Story.cs','src/Folk.cs','src/Make.cs','src/Content.cs','src/Quests.cs','src/Depths.cs','src/Echo.cs','src/Doctor.cs'))
def suites(raw):   # comme Dsl.Suites : "% phrase" donne le noeud "suite", ou menent les retours en cours de conversation
    o=[]; a=0
    while a<len(raw):
        b=a+1
        while b<len(raw) and not re.match(r'@|\+[A-Z]',raw[b]): b+=1
        has=any(s.startswith('%') for s in raw[a:b])
        i=a-1
        while i+1<b:
            i+=1; s=raw[i].rstrip()
            if not has: o.append((i+1,s)); continue
            if s=='%': continue
            if s.startswith('%'):
                o+=[(i+1,'= suite'),(i+1,s[1:].strip())]
                while i+1<b and raw[i+1].startswith('?'): i+=1; o.append((i+1,raw[i].rstrip()))   # les variantes de la phrase de milieu
                o.append((i+1,'+ retour,suite')); continue
            if s.startswith('+ '):
                z=[q.strip() for q in s[2:].split(',')]
                if 'retour' in z and 'suite' not in z: z.append('suite')
                s='+ '+','.join('retour' if q=='retour!' else q for q in z)
            elif s[:2] in('- ','~ '): s=re.sub(r'^([-~] )(\w+/)?retour(?=[ /])',lambda m:m[1]+(m[2] or '')+'suite',s)
            o.append((i+1,s))
        a=b
    return o
G={k:int(v) for k,v in re.findall(r'\["([A-Z]+)"\]=(\d+)',open('src/Dsl.cs',encoding='utf-8').read())}; INV={v:k for k,v in G.items()}
ITEMS=set(re.findall(r'^\s*Item\("([A-Z]+)"',open('src/Items.cs',encoding='utf-8').read(),re.M))|{'IRISPID','SIDOPID','CLASPID','BLANPID','ERDEPID','GILMPID'}
AREAS={'A_DB':61,'A_AB':62,'A_BE':63,'A_VV':64,'A_PR':65,'A_PE':66,'A_BK':67,'A_NC':68,'A_RL':69,'A_AV':70,'A_EG':71,'A_KE':72,'A_PA':73,'A_PB':74,'A_PC':75,'A_DP':99,'A_CK':97,'A_CA':101,'A_SO':102,'A_GU':103,'A_DH':104,'A_KA':105,'A_KB':106,'A_KC':107,'A_VA':108,'A_VB':109,'A_VC':110,'A_XA':111,'A_XB':112,'A_XC':113,'A_XD':114,'A_XE':115,'A_XF':116,'A_PO':98,'A_GU':97,'A_SO':96,'A_FE':95,'A_CO':94,'A_VI':93}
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
COND=re.compile(r'^(\$[A-Z0-9]+|[mlst]\d+|i%?\w+|c)(>=|<=|!=|=|<|>)(-?\d+)$')
SETQ=re.compile(r'^\$([A-Z]+)(=|!=|<)(-?\d+)\?(\d+)$'); SET=re.compile(r'^(\$[A-Z0-9]+|[ml]\d+):=(-?\d+)$')
WORDS={'hostile','fight','heal','healher','solde','fade','vanish','vanish1','meurt','relance','embuscade','charge','down','gate','join','waitf','leavef','near','far','barter'}
WORDS=set(WORDS)|{'coeurneuf','aveu','acier','desarme','fond','vannes','etage','cede','nuit','soir','matin','veillee'}
def is_cond(w): return w.startswith('x(') or w.startswith('ou(') or re.match(r'^b\d+(>=|<=|!=|=|<|>)\d+$',w) or w in('met','room','room=0','sans_quart') or w.startswith('fresh ') or re.match(r'^area \d',w) or COND.match(w)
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
        ok=is_cond(w) or SETQ.match(w) or SET.match(w) or re.match(r'^x\$[A-Z]+:=today$',w) or re.match(r'^\$SF[A-Z]+\+\d+$',w) or w in WORDS or a[0] in('msg','iq','voyage','bande','eau','etage','tue','meche','blesse','recule','souffle','docteur') or (a[0]=='rep' and len(a)==3) or (a[0]=='treve' and len(a)==2) or (a[0]=='hurt' and len(a)==2) or (a[0] in('xp','caps','karma','mark','go','barter') and len(a)==2) or (a[0] in('give','take','once') and len(a)==3) or (a[0]=='area' and a[1][0]=='$')
        if not ok: err(f,n,'incompris : '+w)
        if tests and not is_cond(w) and a[0]!='iq': err(f,n,'effet dans une condition : '+w)
    return out
class Npc:
    def __init__(s,name,kind,f): s.name,s.kind,s.file=name,kind,f; s.starts=[]; s.nodes={}; s.old=kind=='old'
npcs={}; OLD={}
def node(f,n,eff): return dict(eff=eff,lines=[],rep=[],text=('',''),line=n,file=f)
# ---- les habitants ecrits dans src/Content.cs (Basile, Firmin, Odile, Nino, Josette, Leo), lus comme les autres
CQ=dict(re.findall(r'(\w+)=(\d+)',re.search(r'class Q \{(.*?)\}',open('src/Content.cs',encoding='utf-8').read()).group(1))); CM=dict(re.findall(r'(\w+)=(\d+)',re.search(r'class M \{(.*?)\}',open('src/Content.cs',encoding='utf-8').read()).group(1)))
OPN={'AtLeast':'>=','AtMost':'<=','Equal':'=','NotEqual':'!=','MoreThan':'>','LessThan':'<'}
def split_args(s):
    out=[]; d=0; q=False; cur=''; k=0
    while k<len(s):
        c=s[k]
        if q:
            cur+=c
            if c=='\\': cur+=s[k+1]; k+=1
            elif c=='"': q=False
        elif c=='"': q=True; cur+=c
        elif c in '([{': d+=1; cur+=c
        elif c in ')]}': d-=1; cur+=c
        elif c==',' and d==0: out.append(cur.strip()); cur=''
        else: cur+=c
        k+=1
    if cur.strip(): out.append(cur.strip())
    return out
def calls(s):   # d.X(...) avec les parentheses equilibrees, et les boucles foreach deroulees
    out=[]; k=0
    while True:
        m=re.compile(r'd\.(N|Line|Start|R|Roll)\(|foreach\(var n in new\[\]\{([^}]*)\}\)').search(s,k)
        if not m: return out
        if m.group(2) is not None:
            names=re.findall(r'"(\w+)"',m.group(2)); e=m.end()
            while s[e].isspace(): e+=1
            if s[e]=='{': f=close(s,e); body=s[e+1:f]; k=f+1
            else: f=s.index(';',close(s,s.index('(',e))); body=s[e:f+1]; k=f+1
            for z in names: out+=calls(re.sub(r'\b(d\.(?:R|Roll)\()n,',lambda q:q.group(1)+'"'+z+'",',body))
            continue
        f=close(s,m.end()-1); out.append((m.group(1),split_args(s[m.end():f]))); k=f+1
def close(s,k):
    d=0; q=False
    while True:
        c=s[k]
        if q:
            if c=='\\': k+=1
            elif c=='"': q=False
        elif c=='"': q=True
        elif c in '([{': d+=1
        elif c in ')]}':
            d-=1
            if d==0: return k
        k+=1
CONST=dict(SPEECH='14',REPAIR='13',PER='1',CHA='3',STIM='40',POWDER='273',PART='229',JACKET='74',CKNIFE='236')
def one(a):   # une condition ou un effet de Content.cs, dans la langue des dialogues ; None : sans effet pour le simulateur
    m=re.match(r'(C|A|Dsl)\.(\w+)\((.*)\)$',a,re.S)
    if not m: return None
    k,z=m.group(2),split_args(m.group(3)); z=[CONST.get(v,v) for v in z]
    q=lambda v:'$'+INV.get(int(CQ.get(v[2:],v) if v.startswith('Q.') else v),v if v[0]!='Q' else CQ[v[2:]])
    b=lambda v:'b'+CM[v[2:]]
    if m.group(1)=='Dsl': return '$SF%s:=1'%z[0].strip('"') if k=='Knows' else None
    if m.group(1)=='C':
        if k=='At': return q(z[0])+'='+z[1]
        if k=='Quest': return q(z[0])+OPN[z[1].split('.')[1]]+z[2]
        if k=='Is': return b(z[0])+'='+z[1]
        if k=='MVar': return b(z[0])+OPN[z[1].split('.')[1]]+z[2]
        if k=='Item': return 'i%s>=%s'%(z[0],z[1])
        if k=='Skill': return 's%s>=%s'%(z[0],z[1])
        if k=='Stat': return 't%s>=%s'%(z[0],z[1])
        if k=='Met': return 'met' if z[0]=='true' else 'l0=0'
        if k=='Or': return 'or '+one(z[0])
    if k=='Quest': return q(z[0])+':='+z[1]
    if k=='MVar': return b(z[0])+':='+z[1]
    if k=='Xp': return 'xp '+z[0]
    if k=='Caps': return 'caps '+z[0]
    if k=='Karma': return 'karma '+z[0]
    if k=='Give': return 'give %s %s'%(z[0],z[1])
    if k=='Take': return 'take %s %s'%(z[0],z[1])
    if k=='Met': return 'met'
    if k=='Barter': return 'barter'
    return None
def parts(l):   # P(...) ; C.Or(a),b : l'une ou l'autre
    z=[one(a) for a in l]; out=[]
    for w in [w for w in z if w]:
        if out and out[-1].startswith('or '): out[-1]='ou('+out[-1][3:]+'|'+w+')'
        else: out.append(w)
    return out
def old_nodes():
    t=open('src/Content.cs',encoding='utf-8').read(); s1=lambda v:re.sub(r'\\(.)',r'\1',v[1:-1])
    for m in re.finditer(r'public static D (\w+)\(\)\{ var d=new D\("(\w+)"(.*?)return d\.Done\(\);',t,re.S):
        who=OLD[m.group(1)]=dict(nodes={},starts=[]); f='Content.cs'
        for k,z in calls(m.group(3)):
            z=[re.sub(r'^\w+:','',a) if not a.startswith('"') else a for a in z]
            if k=='N': who['nodes'][s1(z[0])]=dict(node(f,0,parts(z[2:])),old=1,text=(s1(z[1]),s1(z[1])))
            elif k=='Line': who['nodes'][s1(z[0])]['lines'].append((parts(z[2:]),(s1(z[1]),)*2,0))
            elif k=='Start': who['starts'].append((parts(z[1:]),s1(z[0]),0))
            else:
                roll=(int(CONST.get(z[2],z[2])),int(CONST.get(z[3],z[3]))) if k=='Roll' else None; to=z[4] if roll else z[2]; no=z[5] if roll else None; rest=z[6:] if roll else z[3:]
                p=next((a for a in rest if a.startswith('P(')),None); iq=next((a for a in rest if re.match(r'-?\d+$',a)),'4'); b=parts(split_args(p[2:-1])) if p else []
                for x in s1(z[0]).split(','):
                    r=dict(b=b+['iq '+iq],t=(s1(z[1]),)*2,line=0,file=f+' '+m.group(1),roll=roll,to='.' if to=='null' else s1(to))
                    if roll: r['no']='.' if no=='null' else s1(no)
                    who['nodes'][x]['rep'].append(r)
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
                if z[0] in npcs: err(f,n,'deux personnages portent le meme script : '+z[0])
                who=npcs[z[0]]=Npc(z[0],z[5],f); continue
            if s[0]=='!': two(f,n,s[1:].strip()); who.look=1; continue
            if s[0]=='+' and s[1:2].isupper():
                name=s[1:].strip()
                if name not in OLD: err(f,n,'inconnu '+name); continue
                who=npcs.setdefault(name,Npc(name,'old',f))
                for z,nd in OLD[name]['nodes'].items(): who.nodes.setdefault(z,nd)
                who.starts=who.starts or list(OLD[name]['starts']); who.old=False; who.kind='town'
                continue
            rest=s[1:].strip()
            if s[0]=='+':
                attach=[z.strip() for z in rest.split(',')]
                if len(attach)==1 or attach==['retour','suite']: cur=attach[0]
                for z in attach:
                    if z not in who.nodes: err(f,n,'pas de noeud '+z)
                continue
            a,b=rest.find('{'),rest.find('}'); head=rest if a<0 else rest[:a].strip(); body='' if a<0 else rest[a+1:b]; text='' if a<0 else rest[b+1:].strip()
            if s[0]=='*': who.starts.append((words(f,n,body,True),head.lstrip('! '),n)) if not head.startswith('!') else who.starts.insert(0,(words(f,n,body,True),head.lstrip('! '),n))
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
MAPS={'M_VI':214,'M_PO':212,'M_CK':213,'M_CC':214,'M_CA':215,'M_SO':216,'M_GR':217,'M_GU':218,'M_DH':219,'M_VT':220,'M_N4':221,**{'M_K%d'%k:221+k for k in range(1,5)},**{'M_J%d'%k:208+k for k in range(1,4)},'M_DB':170,'M_AB':171,'M_BE':172,'M_VV':173,'M_PR':174,'M_PE':175,'M_RI':176,'M_ZE':177,'M_PA':178,'M_BK':179,'M_NC':180,'M_RL':181,'M_AV':182,'M_EG':183,'M_ST':184,'M_F1':185,'M_F2':186,'M_FA':185,'M_FB':186,'M_F3':191,'M_FC':191,'M_KE':187,**{'M_X'+c:229+i for i,c in enumerate('ABCDEFG')}}; HERE={61:170,62:171,63:172,64:173,65:174,66:175,67:179,68:180,69:181,70:182,71:183,**{111+i:229+i for i in range(6)}}
def evalx(st,w):
    w=re.sub(r'\$(M_[A-Z0-9]+)',lambda m:str(MAPS[m.group(1)]),w).replace('cur_map_index',str(HERE.get(st['area'],0))).replace('elevation(dude_obj)','0').replace('elevation(self_obj)','0')
    e=re.sub(r'\$(SF[A-Z]+)',lambda m:str(st.get('$'+m.group(1),0)),w[1:]); e=re.sub(r'\$([A-Z]+)',lambda m:str(G[m.group(1)]),e)
    e=re.sub(r'global_var\((\d+)\)',lambda m:str(st.get('$'+INV.get(int(m.group(1)),m.group(1)),0)),e)
    e=re.sub(r'obj_is_carrying_obj_pid\(dude_obj, %([A-Z]+)\)',lambda m:str(st.get('i%'+m.group(1),0)),e)
    e=e.replace('(game_time / 864000)',str(st['day'])).replace('party_member_obj(%IRISPID) == self_obj','0').replace('party_member_obj(%SIDOPID)',str(st.get('pBOSIDON',0))).replace('party_member_obj(%ERDEPID)',str(st.get('pBOERDEM',0))).replace('party_member_obj(%GILMPID)',str(st.get('pBOGILMO',0))).replace('party_member_obj(%CLASPID)',str(st.get('pBOCLASS',0))).replace('party_member_obj(%BLANPID)',str(st.get('pBOBLAND',0))).replace('item_caps_total(dude_obj)',str(st.get('c',0))).replace('party_member_obj(%IRISPID)',str(st.get('party',0)))
    e=re.sub(r'party_member_obj\(\d+\)','0',e).replace('critter_inven_obj(dude_obj, 0)',str(st['armor'])).replace('elevation(self_obj)','0').replace('bwand','&')
    e=re.sub(r'&([A-Z]+)',lambda m:str(st.get('$SF'+m.group(1),0)),e)
    e=re.sub(r'has_skill\(dude_obj, \d+\)',str(st.get('skill',60)),e); e=re.sub(r'get_pc_stat\(1\)',str(st.get('niveau',10)),e)
    e=e.replace('get_kill_counter(0)',str(st.get('morts',st['day']*7%31))).replace('get_kill_counter(1)','0').replace('get_kill_counter(2)','0'); e=re.sub(r'get_sfall_global_int\("(\w+)"\)',lambda m:str(st.get('sf'+m.group(1),0)),e); e=re.sub(r'get_critter_stat\(dude_obj, \d+\)',str(st.get('stat',6)),e); e=re.sub(r'obj_is_carrying_obj_pid\(dude_obj, (\d+)\)',lambda m:str(st.get('i'+m.group(1),0)),e)
    e=re.sub(r'map_var\((\d+)\)',lambda m:str(st.get('m'+m.group(1),0)),e)
    e=e.replace('game_time_hour >= 2100 or game_time_hour < 500',str(st['day']%2==1)).replace('game_time_hour < 2100 and game_time_hour >= 500',str(st['day']%2==0))
    e=e.replace('game_time_hour',str(2200 if st['day']%2 else 1000))
    if 'critter' in e: return False
    return bool(eval(e))
def cond(st,w,who):
    if w=='met': return st.get('l0'+who,0)==1
    if w=='room': return True
    if w=='sans_quart': return st.get('i%AFFICHE',0)>=1
    if w=='room=0': return False
    if w.startswith('fresh '): return not st.get('$ONCE',0)>>int(w.split()[1])&1
    if w.startswith('area '): return st['area']==int(w.split()[1])
    if w.startswith('x('): return evalx(st,w)
    if w.startswith('ou('): return any(cond(st,z,who) for z in w[3:-1].split('|'))
    if re.match(r'^b\d',w): v,o,x=re.match(r'^(b\d+)(>=|<=|!=|=|<|>)(\d+)$',w).groups(); return OPS[o](st.get(v,0),int(x))
    v,o,x=COND.match(w).groups(); k=v+(who if v[0]=='l' else ''); return OPS[o](st.get(k,{'s':st['skill'],'t':st['stat']}.get(v[0],0)),int(x))
# ---- une question ne doit pas retomber sur le menu : il faut une reponse
for p in npcs.values():
    for k,nd in p.nodes.items():
        for r in nd['rep']:
            if r['to'] in('suite','retour') and '?' in r['t'][0] and not any(w.startswith('barter') for w in r['b']): warn(r['file'],r['line'],f'question sans reponse, elle ramene au menu : {p.name}.{k}')
# ---- une variable d'histoire lue doit etre posee quelque part (dialogue ou code)
ALL=''.join(open(f,encoding='utf-8').read() for f in glob.glob('content/[0-9]*.txt'))
for v in sorted({x for x in re.findall(r'&([A-Z]+)(?= ?[=!<>])',ALL)}):
    if re.match(r'(BAN|REP)[A-Z]{2}$|EC[A-Z]{4}$|FOND[AC]$',v): continue   # posees par gl_boulon (src/Fame.cs), ou par les cartes (src/Echo.cs)
    if v not in("BROUIL","CADVU","CLARAN","BLASOI","RASPOA","RASPOB","RASPOC","GINMOR","MARMOR","CARMOR","GUIMOR","SABRAD","MAJPIP","VISVTE","GOUVER","LEVENT","EBOULA","AVEUSC") and not re.search(r'&%s(:=|\+|[=!<]+-?\d+\?)'%v,ALL) and not re.search(r'(Key|Knows)\("%s"\)|\bSet\("%s"|set_sfall_global\(""bo%s_*""'%(v,v,v.lower()),SRC): err('content',0,'variable lue mais jamais posee : &'+v)
WIDE={}; gain=collections.defaultdict(collections.Counter); states=collections.defaultdict(set)
def effect(st,w,who,key,got):
    a=w.split(' ')
    if w=='met': st['l0'+who]=1
    elif w=='docteur maitre': st['$SFMAITRE']=1
    elif w=='docteur salue': st['sfbodocsal']=1
    elif w=='docteur menti': st['sfbodocmen']=st['day']+1
    elif w=='docteur puni': st['$SFDOCPUN']=st['day']+30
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
    elif w in('join','leavef'):
        k='party' if who=='BOIRIS' else 'p'+who; st[k]=int(w=='join')
    elif w=='solde': st['c']=max(0,st.get('c',0)-15*st.get('$SFSIDDET',0)); st['$SFSIDDET']=0
    elif re.match(r'^x\$',w): st['$'+re.match(r'^x\$([A-Z]+)',w).group(1)]=st['day']
    elif re.match(r'^\$SF[A-Z]+\+\d+$',w): v,y=w.split('+'); st[v]=st.get(v,0)+int(y)
    elif SETQ.match(w):
        v,o,x,y=SETQ.match(w).groups()
        if OPS[o](st.get('$'+v,0),int(x)): st['$'+v]=int(y); states[v].add(int(y))
    elif re.match(r'^b\d+:=\d+$',w): v,y=w.split(':='); st[v]=int(y)
    elif re.match(r'^eau \d$',w): st['$SFEAUDEP']=int(w[4]); states['SFEAUDEP'].add(int(w[4]))
    elif SET.match(w):
        v,y=SET.match(w).groups(); st[v+(who if v[0]=='l' else '')]=int(y)
        if v[0]=='$': states[v[1:]].add(int(y))
def world(st):
    P=st.get('$PROG',0); B=st.get('$BOS',0)
    if P in(12,14,15,16,19) and 1<=st.get('$MANNE',0)<5: st['$MANNE']=5; st['$MANNEJ']=st['day']
    st['c']=st.get('c',0)+random.choice((0,0,200)); st['day']+=random.choice((0,0,1,3))
    if st.get('$DOSE',0)==1 and random.random()<.1 and st.get('i%FIOLE',0): st['$DOSE']=2; st['$EAU']=1; st['i%FIOLE']-=1
    if st.get('$DOSE',0)==1 and random.random()<.05: st['$SFCAPTEU']=1              # le capteur bricole au puits
    if st.get('$SFPRISES',0)==2: st['$SFPRISES']=3; states['SFPRISES'].add(3)
    for k in('CAMPBA','STATKH','SABOTE','CARRBA','TEMUBA','CONVOI','ERDKEB','GILKEB','DANKEB'):
        if st.get('$SF'+k,0)==2: st['$SF'+k]=3; states['SF'+k].add(3)      # la bande est battue
    if st.get('$SFTEMUBA',0)==3 and not st.get('$SFTEMFIN',0): st['$SFTEMFIN']=1; states['SFTEMFIN'].add(1)      # il est mort
    if st.get('$SFSTATKH',0) in(1,3) and st.get('$SFSOIF',0)==0: st.update({'$SFSOIF':1,'$SFEAUDEP':2})      # le dernier fut est verse : la carte de la Station le dit
    if st.get('$SFDESMOR',0) and random.random()<.1: st['$SFMAJPIP']=1             # le Pip-Boy se met a jour, une semaine apres le Directeur
    if st.get('$SFSEAU',0)<2 and random.random()<.04: st['$SFSEAU']=2; st['$SFSUPOMP']=1      # la pompe reparee dans la rue
    if random.random()<.04: st['$SFCRAN']=1                                   # le cran de la presse
    if st.get('$SFPUITS',0)==1 and random.random()<.04: st['$SFPUITS']=2      # la pompe du Tribut
    if random.random()<.03: st['$SFPUIZER']=1                                 # le puits du Zero repare
    if random.random()<.05: st['$SFBROUET']=1; st['$IGUA']=2 if st.get('$IGUA',0)==1 else st.get('$IGUA',0)   # la brouette, derriere chez Bertille
    if st.get('$PORTE',0)==0 and st.get('$RATS',0)==3: st['$PORTE']=1
    def now(p): return random.random()<p
    if st.get('$RATS',0)<3 and now(.15): st['b0']=0; st['b1']=0; st['i%TAG']=1
    if now(.05): st['b3']=1                                                        # la caisse cachee chez Nino
    if st.get('$682',0)<3 and now(.05): st['b2']=1                    # la generatrice reparee
    if st.get('$LEO',0) in(1,2) and now(.1): st['$LEO']=random.choice((2,3))
    if now(.05): k=random.choice(('40','144','41','273','276','81','3','213','75','77')); st['i'+k]=st.get('i'+k,0)+random.choice((1,3,10))
    if st.get('$PORTE',0)>=2 and st.get('i%CLE',0) and now(.3) and not st.get('dos'): st['i%DOSSIER']=1; st['dos']=1
    if 1<=st.get('$PROG',0)<10 and now(.0006): st['$PROG']=16                        # Vasseur tuee
    if st.get('$BOS',0) in(1,2) and now(.0006): st['$BOS']=6                         # Durance tue
    if st.get('$SFRELAIS',0)==1 and now(.01): st['$SFRELAIS']=2                     # Carmin tue
    if 1<=st.get('$SFEMBUS',0)<4 and now(.3): st['$SFEMBUS']+=1
    if now(.004): st['$SFAVANT']=min(3,st.get('$SFAVANT',0)+1)
    if now(.004): st['m6']=1
    if st.get('party',0) and now(.002): st['party']=0; st['$IRIS']=7; st['$AVEU']=7 if st.get('$AVEU',0) in(1,2,5) else 8
    for g,v in ((82,8),(101,3),(370,4),(390,2),(470,1),(474,2),(502,2),(565,4),(631,6),(494,8),(11,1)):
        if now(.002): st['$'+INV.get(g,str(g))]=v
    for v,g in (('$SFRAVIT',495),('$SFCOMPTE',514),('$SFSEAU',515),('$SFMAIRE',727),('$SFTROIS',297),('$SFSEPT',374)):    # Dsl.Follow, en gros
        if st.get(v,0): st['$'+INV.get(g,str(g))]=st[v]
    r=st.get('$SFRELAIS',0); st['$'+INV.get(694,'694')]=5 if r in(6,7) else 3 if r in(2,8) else 4 if r in(3,9) else 2 if r in(4,5,10,11) else 1 if r else 0
    if st.get('$SFCORDES',0)==4: st['$'+INV.get(514,'514')]=4
    if st.get('pBOSIDON'):                                                       # la paie de Sidonie, puis sa greve
        if now(.02): st['$SFSIDDET']=st.get('$SFSIDDET',0)+1
        if st.get('$SFSIDDET',0)>=6: st['pBOSIDON']=0; st['$SFSIDONI']=6; st['$SFSIDDET']=0
    if st.get('pBOBLAND') and now(.02): st['$SFBLASOI']=st.get('$SFBLASOI',0)+1
    if st.get('pBOCLASS') and now(.02): st['$SFCLARAN']=1                        # Classeur 9 range
    for n,v in (('BOSIDON','SIDONI'),('BOCLASS','CLASSE'),('BOBLAND','BLANDI')):
        if st.get('p'+n) and now(.001): st['p'+n]=0; st['$SF'+v]=7
    g=lambda k:st.get(k,0); F=lambda v,n,q: st.__setitem__('$SF'+v,n) if now(q) else None
    dead=g('$SFRELAIS') in(6,7) or g('$SFRELAIS')>=10; runs=P<12 or P in(13,17,18)
    if g('$SFSOUCHE')<2 and now(.03): st['$SFSOUCHE']=2                              # la moisissure ramassee dans la station
    if g('$SFGRISAI')==1: F('PIGMEN',1,.1)                                           # les futs de pigment
    if g('$SFCHASSE') in(1,2) and now(.15): st['$SFCHASSE']+=1                       # les deux hommes devant chez Pipo
    if g('$SFKERMES')==4 and now(.05): st['$SFKERMES']=5
    if g('$SFRANCON')==1: F('RANCON',5,.03)
    if g('$SFMURPRO')==2: F('MURPRO',3,.1)
    if g('$SFPATROU')==2: F('PATROU',3,.1)
    if g('$SFBRAHMI')==2: F('BRAHMI',3,.1)
    if g('$SFEMBUS')>=1: F('MORTS',2,.05)
    if g('$TROI')<2 and now(.0006): st['$TROI']=5
    if P in(12,14,15,16,19) and g('$LAZ') in(1,2): st['$LAZ']=6
    if P in(11,14,15,16,19) or g('$BOS') in(3,8):
        if g('$SFARTICL') in(2,4): st['$SFARTICL']={2:6,4:7}[g('$SFARTICL')]
    if P in(11,12,14,15,16,19) and g('$SFSEPT') in(1,2): st['$SFSEPT']=5
    if P in(14,19) and g('$SFARTICL')==1: st['$SFARTICL']=8
    if g('$PORTE')>=2: F('FONDC',1,.004); F('FONDA',1,.004)
    for k,w,n in (('NINO',g('$JOS')==3 and runs,7),('ODET',g('$CAGE')>=2 and g('$SFCORDES')!=4,6),('CORD',g('$TROI')==6,3),('COUV',g('$FILA') in(3,5) and g('$SFCOUBRU')!=1,7),('CABI',g('$SFCABINE')==3,5),('POMP',g('$SFSEAU')==2 and runs,8),
      ('NAVE',g('$SFNAVETS')==1 and not dead,9),('COLI',g('$APPR')==3 and not dead,12),('FINA',P>=12,7),('KERM',1<=g('$SFKERMES')<4,16),('KEDB',g('$SFKERMES')==4 and g('$SFKERCIB')==1,5),('KEPR',g('$SFKERMES')==4 and g('$SFKERCIB')==2,5),('KEEG',g('$SFKERMES')==4 and g('$SFKERCIB')==3,5),
      ('POST',g('$SFINSPEC')==4,1),('SOLE',g('$SFINSPEC')==4 and g('$SFINSOLE')!=1,3),('MENT',g('$SFPATROU') in(3,4) and g('$SFANSOIN')!=1,6),('MAIT',g('$SFRELIQU')==3,8),('MURE',g('$SFMURFIN')==1,6),('CARA',g('$SFCOLONN')==3,1),('ROUT',g('$SFCOLONN')==4,1),('BARN',g('$SFCAISSV') in(4,5),7)):   # src/Echo.cs
        v='$SFEC'+k
        if g(v)==0 and w: st[v]=st['day']+n+1
        elif g(v)>1 and st['day']>=g(v) and w: st[v]=1
# morts, partis ou caches selon l'histoire : on ne leur parle plus
def with_you(p,st): return p.name=='BOIRIS' and st.get('party') or p.kind=='mate' and st.get('p'+p.name)
DOCWHO={'BOSILEN':4,'BOANTEN':4,'BOMARSH':5,'BOIDAPE':5,'BOLOUMA':5,'BOTEDPE':5,'BOPUIMA':5,'BOPUIPE':5,'BORUDGE':7,'BOMACHI':7}; DOCAREA={1:71,8:71,2:111,3:112,4:113,5:114,6:115,7:116}   # la quete du Docteur (src/Doctor.cs) : qui est ou, et ce que les scripts posent sans dialogue
def docteur(p,st):
    q=st.get('$SFDOCQUE',0)
    if q==0 and random.random()<.02: st['$SFDOCQUE']=q=1
    if q==2 and random.random()<.1: st['$SFDOCANG']=2
    if q==4 and random.random()<.1: st['$SFDOCNOT']=random.randint(0,6); st['$SFDOCMAG']=1
    if q==5 and st.get('$SFPAIXMA',0)>=1 and st.get('$SFPAIXPE',0)>=1 and st.get('$SFDEUXET',0)==0: st['$SFDEUXET']=random.choice((2,2,3))
    if p.name=='BODOCTE':
        if q not in DOCAREA or (q==8 and st['day']%7==3): return True
        st['docarea']=DOCAREA[q]; return False
    if p.name=='BOMAITR': st['docarea']=61; return q!=9 or st.get('$SFMAITRE',0)>=1
    if p.name in DOCWHO: st['docarea']=DOCAREA[DOCWHO[p.name]]; return q!=DOCWHO[p.name]
    if p.name=='BOACHET': st['docarea']=61; return st.get('$SFDOCBOI',0)!=1 or st.get('$SFACHMOR',0)==1
    return False
def absent(p,st):
    if p.file.startswith('74_'): return docteur(p,st)
    g=lambda k:st.get(k,0); P=g('$PROG'); dead=g('$SFRELAIS') in(6,7) or g('$SFRELAIS')>=10
    if p.kind=='vault': return P in(14,19) or g('$BOS') in(3,8) or p.name=='BOVASSE' and P==16 or p.name=='BOBRAND' and g('m4')>=1
    if p.kind=='fort': return dead
    if p.kind=='bos': return g('$BOS')==6 and p.name=='BOPALAD'
    if p.name=='BOSIDON' and g('$SFSIDONI')==7 or p.name=='BOCLASS' and g('$SFCLASSE')==7 or p.name=='BOBLAND' and g('$SFBLANDI')==7: return True
    if p.kind=='mate': p.kind='mate'; return p.name=='BOCLASS' and g('$PORTE')<2
    if p.name=='BOCARMI': return g('$SFRELAIS') in(2,8)
    if p.name=='BODILON': return g('$SFARTICL') in(2,4) or g('$SFARTICL')>=6 or P in(14,19) or g('$BOS') in(3,8)
    if p.name=='BOBEAUF': return g('$SFECODET')!=1
    if p.name=='BOCASIM': return g('$SFCORDES')==3
    if p.name=='BOTHEOB': return g('$SFECCARA')==1
    return False
# ceux qui s'en vont pour de bon
GONE=dict(Leo=('$LEO',(2,3,4)),BOMALOR=('$CAGE',(2,3)),BOCOLIN=('$APPR',(3,)),BOBLAIS=('$GOUL',(3,5)),BOPOTEA=('$TROI',(2,3,4,6)),BOBRULE=('$SOLE',(4,)))
WHERE=dict(vault=62,fort=67,iris=62,none=62)
def play(seed,steps=400):
    random.seed(seed); WHO=list(npcs.values()); WHO=random.sample(WHO,random.choice((25,50,len(WHO)))) if CROWD else WHO; smart=random.random()>.12
    st={'b0':6,'b1':9,'day':50,'c':500,'area':61,'armor':random.choice((0,1)),'skill':random.choice((20,60,120,140)),'stat':random.choice((4,6,9)),'$RATS':random.choice((0,3)),'683':0,'0':random.choice((0,-400,800))}; st['$'+'683']=random.choice((0,0,3,4)); st['$'+'0']=st['0']; st['$LEO']=random.choice((0,3,3,4)); got=collections.Counter(); st['i81']=random.choice((0,3)); st['i40']=1; st['i125']=1
    for _ in range(steps):
        p=random.choice(WHO); world(st)
        if absent(p,st) or p.name.startswith('BOLIFT'): continue
        if p.kind in('vault','iris','none') and p.name not in('BOINTER','BOMANNE') and st.get('$PORTE',0)<2: continue
        if p.name in GONE and st.get(GONE[p.name][0],0) in GONE[p.name][1]: continue
        st['area']=random.choice((61,61,62,63,64,65,66,67,68,69,70,71)) if with_you(p,st) else WHERE.get(p.kind,random.choice((61,63,64,65,66,68)))
        if p.file.startswith('74_'): st['area']=st['docarea']
        if with_you(p,st): cur='suit'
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
            if cur in('suite','retour') and len(opts)>1 and not any('.' in (r['to'],r.get('no')) for r in opts): STUCK[(p.name,cur)]=STUCK.get((p.name,cur),0)+1      # un menu qui revient doit toujours laisser partir
            n=sum(max(1,-(-len(r['t'][0])//62)) for r in opts); w=WIDE.setdefault((p.name,cur),[0,0,0]); w[0]+=1; w[1]+=n>8; (n>8 and p.name=='BOAUGUS' and __import__('os').environ.get('LONG') and print([r['t'][0][:70] for r in opts])); w[2]=max(w[2],n)   # une fenetre montre huit lignes de reponses
            if not opts:
                if smart and nd['rep']: warn(nd['file'],nd['line'],'plus aucune reponse dans '+cur)
                break
            r=random.choice(opts)
            for w in r['b']:
                if not is_cond(w): effect(st,w,p.name,(r['file'],r['line'],r['to']),got)
            cur=r['to'] if r['roll'] is None or random.random()<.5 else r['no']
    return got
STUCK={}; CROWD=0   # CROWD=1 : peu de gens par partie, donc des histoires menees plus loin (enchaine.py)
FREE={('03_vasse.txt','paye'),('09_gaspa.txt','des_gagne')}   # la paye de la semaine, et les des
N=int(sys.argv[1]) if len(sys.argv)>1 else 1500; worst={}
for s in range(N):
    for k,c in play(s).items():
        if c>1 and (k[1],k[3]) not in FREE and c>worst.get(k,0): worst[k]=c
for k,c in sorted(worst.items(),key=lambda z:-z[1]): err(k[1],k[2],f'{k[0]} donne {c} fois dans une partie ({k[3]})')
for (w,n),(tot,big,top) in sorted(WIDE.items()):
    if big*50>tot: warn(npcs[w].file,npcs[w].nodes[n]['line'],f'menu trop long {100*big//tot} fois sur cent, {top} lignes : {w}.{n}')
for (w,n),k in sorted(STUCK.items()): err(npcs[w].file,npcs[w].nodes[n]['line'],f'pas d au revoir dans un menu ({k} fois) : {w}.{n}')
words_=sum(len((nd['text'][0]+' '.join(l[1][0] for l in nd['lines'])+' '.join(r['t'][0] for r in nd['rep'])).split()) for p in npcs.values() for nd in p.nodes.values())
for w in sorted(set(warns)): print('  ',w)
for e in errors: print('!!!',e)
print(f'{len(npcs)} personnages, {sum(len(p.nodes) for p in npcs.values())} noeuds, {words_} mots en francais, {N} parties au hasard, {len(errors)} erreurs, {len(set(warns))} avertissements'); sys.exit(1 if errors else 0)
