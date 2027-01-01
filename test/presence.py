#!/usr/bin/env python3
"""Sans le jeu : qui est ou (src/Presence.cs). Joue des milliers de parties au hasard avec le modele de verifie.py, et dit si quelqu'un est un jour a deux endroits a la fois.
Usage : python3 test/presence.py [secondes]      (apres ./build.sh ssl ou ./build.sh, qui ecrivent work/presence.txt ; code de sortie 1 s'il y a un double)"""
import re,os,sys,time,collections
H=os.path.dirname(os.path.abspath(__file__)); T=int(sys.argv[1]) if len(sys.argv)>1 else 40; TABLE=os.environ.get('TABLE',H+'/../work/presence.txt')
s=open(H+'/verifie.py',encoding='utf-8').read(); sys.argv=['x']; s=s.replace("os.path.dirname(os.path.abspath(__file__))",repr(H)); s=s[:s.index("FREE={(")]
s=s.replace("            if depth==14: break\n","            REGARDE(st)\n            if depth==14: break\n",1).replace("STUCK={}; CROWD=0","STUCK={}; CROWD=1",1)
def traduit(e):      # une condition de script, lue sur l'etat du modele
    e=re.sub(r'get_sfall_global_int\("([^"]+)"\)',lambda m:'S(%r)'%m[1],e); e=re.sub(r'global_var\((\d+)\)',r'V(\1)',e)
    e=e.replace('(game_time / 864000)','J'); e=re.sub(r'(?<![!<>=])=(?!=)','==',e)
    return None if re.search(r'self_obj|dude_obj|map_var|cur_map_index',e) else compile(e,'t','eval')
people=collections.OrderedDict()
for l in open(TABLE,encoding='utf-8'):
    nom,carte,script,_,quand=l.rstrip('\n').split('|',4); people.setdefault(nom,[]).append((carte,script,traduit(quand)))
FOIS=collections.Counter(); VU=0; DOUBLE={}; NULLE=collections.Counter()
def REGARDE(st):
    global VU
    VU+=1
    if VU%7: return
    cles={k[3:].lower().ljust(6,'_')[:6]:v for k,v in st.items() if isinstance(k,str) and k.startswith('$SF')}
    env={'S':lambda k:cles.get(k[2:8],0),'V':lambda n:st.get('$'+INV.get(n,str(n)),st.get(str(n),0)) or 0,'J':st.get('day',0)}
    for nom,l in people.items():
        ou=[(c,sc) for c,sc,e in l if e is not None and eval(e,env)]
        for c,_ in ou: FOIS[(nom,c)]+=1
        if not ou: NULLE[nom]+=1
        if len(ou)>1:
            k=(nom,tuple(c for c,_ in ou))
            if k not in DOUBLE: DOUBLE[k]=[0,{a:b for a,b in cles.items() if b}]
            DOUBLE[k][0]+=1
exec(s)
t=time.time(); n=0
while time.time()-t<T: play(n,(700,1500,3000)[n%3]); n+=1
print(n,'parties,',VU//7,'instants regardes')
for nom,l in people.items():
    print('  %-28s %s  nulle part %d %%'%(nom,', '.join('%s %s'%(c,'?' if e is None else '%d %%'%round(100*FOIS[(nom,c)]/max(1,VU//7))) for c,_,e in l),round(100*NULLE[nom]/max(1,VU//7))))
for (nom,ou),(k,etat) in DOUBLE.items(): print('!!! DOUBLE',nom,'a la fois a',' et '.join(ou),k,'fois ; par exemple',{a:b for a,b in etat.items() if any(a in l.lower() for l in open(TABLE,encoding='utf-8') if l.startswith(nom))})
sys.exit(1 if DOUBLE else 0)
