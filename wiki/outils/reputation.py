# -*- coding: utf-8 -*-
"""La reputation que rapporte ou coute chaque choix d'une quete, lue dans les dialogues eux-memes : elle ne peut pas etre en retard sur le mod."""
import re,glob,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); lire=lambda p:open(R+'/'+p,encoding='utf-8').read()
D=lire('src/Dsl.cs'); GV={a:b for a,b in re.findall(r'\["(\w+)"\]=(\d+)',D)}; NOM={}
for l in lire('reputation.txt').split('\n'):
    c=[z.strip() for z in l.split('|')]
    if len(c)>=3 and re.fullmatch('[A-Z]{2}',c[0]): NOM[c[0]]=(c[1],c[2])
SUIVI={}
for part in re.split(r'(?=case ")',D[D.index('public static string Follow'):]):
    for g in set(re.findall(r',\s*(\d{2,3})\s*,\s*"\d+"',part))|set(re.findall(r',(\d{2,3}),S\(',part)): SUIVI.setdefault(g,set()).update(re.findall(r'S\("(\w+)"\)',part))
ROMANCE={'ROMIRI','ROMSID','ROMBLA'}; NOEUDS={}; REPONSES=[]
for f in sorted(glob.glob(R+'/content/*.txt')):
    who=node=''
    for l in open(f,encoding='utf-8'):
        if l.startswith('@ '): who=l[2:9].strip()
        elif l.startswith('= '): node=l.split()[1]; NOEUDS[who,node]=l[l.index('{')+1:l.index('}')] if '{' in l else ''
        elif l[0] in '-~':
            m=re.match(r'[-~] (\S+)(?: \d+ -?\d+)? \{([^}]*)\} (.*)',l)
            if m: REPONSES.append((who,node,m.group(1).split('/')[0],m.group(2),m.group(3)))
def quete(num,noms,rang):
    """[(la reponse, [(lieu, points)])] pour toutes les reponses qui font avancer cette quete et changent une reputation"""
    vs=['$'+a for a,b in GV.items() if b==num]+['&'+v for v in sorted(SUIVI.get(num,()))if v not in ROMANCE]; o={}
    for who,node,to,e,t in REPONSES:
        tout=e+';'+NOEUDS.get((who,to),''); r=re.findall(r'rep (\w+) (-?\d+)',tout)
        if not r or not any(re.search(re.escape(v)+r'(?::=|\+|=\d+\?|<\d+\?|!=\d+\?)\d+',tout) for v in vs): continue
        p=t.strip().split(' | '); x=re.sub(r'<([^<>^]*)\^[^<>]*>',r'\1',p[rang] if len(p)>rang else p[0]).strip(); s={}
        for c,n in r: s[c]=s.get(c,0)+int(n)
        o.setdefault((noms.get(who,who),x),[(NOM.get(c,(c,c))[rang],n) for c,n in s.items()])
    return [(q,x,l) for (q,x),l in o.items()]
