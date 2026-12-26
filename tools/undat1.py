#!/usr/bin/env python3
"""Extrait des fichiers d'une archive .dat de Fallout 1 : python3 undat1.py MASTER.DAT dossier morceau [morceau...]
Un fichier sort si son chemin (en minuscules, avec des /) contient un des morceaux. Rien de ce qui sort ne va dans git."""
import os,struct,sys
src,out=sys.argv[1:3]; want=[w.lower() for w in sys.argv[3:]]
def lzss(f,size):
    res=bytearray()
    while len(res)<size:
        n=struct.unpack('>h',f.read(2))[0]
        if n==0: break
        if n<0: res+=f.read(-n); continue
        end=f.tell()+n; d=bytearray(b' '*4096); do=4078
        while f.tell()<end:
            flags=f.read(1)[0]
            for _ in range(8):
                if f.tell()>=end: break
                if flags&1:
                    b=f.read(1)[0]; res.append(b); d[do]=b; do=(do+1)%4096
                else:
                    lo=f.read(1)[0]; hi=f.read(1)[0]; off=lo|((hi&0xF0)<<4); ln=(hi&0x0F)+3
                    for i in range(ln):
                        b=d[(off+i)%4096]; res.append(b); d[do]=b; do=(do+1)%4096
                flags>>=1
    return bytes(res[:size])
with open(src,'rb') as f:
    nd=struct.unpack('>I',f.read(4))[0]; f.read(12); dirs=[]
    for _ in range(nd): n=f.read(1)[0]; dirs.append(f.read(n).decode('latin-1'))
    files=[]
    for d in dirs:
        nf=struct.unpack('>I',f.read(4))[0]; f.read(12)
        for _ in range(nf):
            n=f.read(1)[0]; name=f.read(n).decode('latin-1'); attr,off,size,packed=struct.unpack('>IIII',f.read(16))
            files.append(((d+'\\'+name).replace('\\','/').lower(),attr,off,size,packed))
    n=0
    for path,attr,off,size,packed in files:
        if not any(w in path for w in want): continue
        f.seek(off); data=lzss(f,size) if attr==0x40 else f.read(size)
        to=os.path.join(out,path); os.makedirs(os.path.dirname(to),exist_ok=True); open(to,'wb').write(data); n+=1; print(path,len(data))
    print(n,'fichier(s)')
