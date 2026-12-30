# Une vue geante de chaque niveau d'une liste de cartes : hd_N.py lit hd_N.txt (nom niveau tuile [variable=valeur...]). hd/brut/NOM_NIVEAU.png ; gens : NOM_NIVEAU.txt
import sys,os,re,time,subprocess; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from drv import *
OUT=os.path.expanduser('~/boulon-banc/hd/brut'); os.makedirs(OUT,exist_ok=True)
maps=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench','data','data','maps.txt'),encoding='latin1').read()
def number(name): return int(re.search(r'(?is)\[Map (\d+)\](?:(?!\[Map).)*?map_name\s*=\s*'+name.replace('saltfrk','saltfr')+r'2?\b',maps).group(1))
def until(c,rx,sec=30):   # envoie la commande et attend la ligne, le moteur etant lent a cette taille
    n=len(log()); cmd(c,wait=0.1); end=time.time()+sec
    while time.time()<end:
        m=re.search(rx,log()[n:],re.S)
        if m: return m,log()[n:]
        time.sleep(0.2)
    return None,log()[n:]
def carte(): m,_=until('where',r'\[T\] map (\d+)'); return int(m[1]) if m else -1
new(); until('photo 20100 0',r'\[P\] fin'); last=None
for l in open(os.path.splitext(os.path.abspath(__file__))[0]+'.txt'):
    w=l.split(); name,e,tile=w[0],int(w[1]),w[2]
    if name!=last:
        cmd('endcombat','heal',*['sets '+v.replace('=',' ') for v in w[3:]],wait=0.2); k=number(name.lower())
        for _ in range(4):
            cmd(f'goto {k} {tile} 0',wait=1)
            if any(carte()==k or time.sleep(0.5) for _ in range(12)): break
        else: print('!!! carte jamais atteinte',name); continue
        time.sleep(2); last=name
    if carte()!=k: print('!!! mauvaise carte',name,e); last=None; continue
    m,t=until(f'photo 20100 {e}',r'\[P\] fin'); f=f'{OUT}/{name}_{e}'
    if not m: print('!!! pas de photo',name,e); continue
    time.sleep(1); open(f+'.txt','w').write('\n'.join(x[4:] for x in t.splitlines() if x.startswith('[P] '))); r=subprocess.run(['import','-window','root','-quality','10',f+'.png'],env=ENV); print('   OK',name,e,t.count('[P] ')-1,r.returncode,flush=True)
