#!/usr/bin/env python3
# Ecrit postes_avant.txt : les cases ou les versions precedentes de postes.txt (historique git) envoyaient chacun. A relancer avant de changer un poste deja installe.
import subprocess,re
def posts(t):
    sec=None; o={}
    for l in t.split('\n'):
        l=l.split('#')[0].strip(); m=re.match(r'\[(\S+) (\d)\]',l)
        if m: sec=(m[1],m[2]); continue
        m=re.match(r'([A-Z0-9]+) (\d+) (\d+) > (\d+) (\d+)\b',l)
        if m and sec: o[sec+(m[1],m[2],m[3])]=(m[4],m[5])
    return o
now=posts(open('postes.txt',encoding='utf-8').read()); old=set()
for h in subprocess.run(['git','log','--format=%h','--','postes.txt'],capture_output=True,text=True).stdout.split():
    for k,v in posts(subprocess.run(['git','show',h+':postes.txt'],capture_output=True,text=True).stdout).items():
        if k in now and now[k]!=v: old.add(k+v)
open('postes_avant.txt','w',encoding='utf-8').write('# carte etage script case_du_code ancien_poste (tools/postes_avant.py)\n'+''.join(' '.join(x)+'\n' for x in sorted(old))); print(len(old),'anciens postes')
