import os,sys,struct,zlib
root,out,*subs=sys.argv[1:]
ents=[];pos=0
with open(out,'wb') as f:
    for s in subs:
        for d,_,fs in os.walk(os.path.join(root,s)):
            for x in fs:
                p=os.path.join(d,x); data=open(p,'rb').read(); z=zlib.compress(data,9)
                name=os.path.relpath(p,root).replace('/','\\'); f.write(z); ents.append((name,1,len(data),len(z),pos)); pos+=len(z)
    ents.sort(key=lambda e:e[0].lower()); t=struct.pack('<I',len(ents))
    for n,c,r,z,o in ents: t+=struct.pack('<I',len(n))+n.encode('latin1')+struct.pack('<BIII',c,r,z,o)
    f.write(t); f.write(struct.pack('<II',len(t),pos+len(t)+8))
print(len(ents))
