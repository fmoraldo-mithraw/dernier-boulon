#!/usr/bin/env python3
"""Le Restoration Project dessine a part les fusils a lunette (p), les sabres laser (o), le wakizashi (q) et un lance-roquettes (s). Un dessin a nous qui ne les a pas rend invisible celui qui prend l'une de ces armes en main
(trouve le 29 decembre 2026 : notre propre fusil de sniper, avec notre propre armure). On leur donne donc le geste le plus proche.
  python3 tools/gestes.py DOSSIER     (recopie j en p, h en o, d en q, m en s, pour chaque dessin du dossier)
"""
import os,re,sys,shutil,struct
def corpse(path):
    """La derniere image d'une chute, seule : c'est elle que le jeu montre pour un corps deja tombe (ra, rb...). Sans elle, le mort reste debout (Josiah Stroud, le 29 decembre 2026)."""
    d=open(path,'rb').read(); ver,fps,act,n=struct.unpack('>IHHH',d[:10]); of=struct.unpack('>6I',d[34:58]); size=struct.unpack('>I',d[58:62])[0]; body=b''; at={}; new=[]
    for r in range(6):
        if of[r] not in at:
            p=62+of[r]
            if p>=62+size: at[of[r]]=at.get(of[0],0)
            else:
                for k in range(n): w,h,s,ox,oy=struct.unpack('>HHIhh',d[p:p+12]); px=d[p+12:p+12+s]; p+=12+s
                at[of[r]]=len(body); body+=struct.pack('>HHIhh',w,h,s,0,0)+px
        new.append(at[of[r]])
    return struct.pack('>IHHH',ver,fps,0,1)+bytes(24)+struct.pack('>6I',*new)+struct.pack('>I',len(body))+body
def complete(folder):
    n=0; near={'j':'p','h':'o','d':'q','m':'s'}
    for f in os.listdir(folder):
        m=re.match(r'^(.{6})([jhdm])([a-l])\.(fr.)$',f)
        if not m: continue
        to=os.path.join(folder,m[1]+near[m[2]]+m[3]+'.'+m[4])
        if not os.path.exists(to): shutil.copyfile(os.path.join(folder,f),to); n+=1
    dead=0
    for f in os.listdir(folder):
        m=re.match(r'^(.{6})b([a-p])\.(fr.)$',f)
        if not m: continue
        to=os.path.join(folder,m[1]+'r'+m[2]+'.'+m[3])
        if not os.path.exists(to): open(to,'wb').write(corpse(os.path.join(folder,f))); dead+=1
    print('gestes ajoutes :',n,', corps couches :',dead,'dans',folder); return n
if __name__=='__main__': complete(sys.argv[1])
