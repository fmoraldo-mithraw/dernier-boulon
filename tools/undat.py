"""Extrait une archive .dat de Fallout 2 : python3 undat.py archive.dat dossier [prefixe]"""
import os,struct,sys,zlib
src,out=sys.argv[1:3]; prefix=(sys.argv[3] if len(sys.argv)>3 else '').lower()
with open(src,'rb') as f:
    f.seek(-8,2); tree,size=struct.unpack('<II',f.read(8)); f.seek(size-tree-8); count=struct.unpack('<I',f.read(4))[0]; table=f.read(tree-4); at=0
    for _ in range(count):
        n=struct.unpack_from('<I',table,at)[0]; name=table[at+4:at+4+n].decode('latin1').replace('\\','/').lower().lstrip('/'); at+=4+n
        packed,real,stored,pos=struct.unpack_from('<BIII',table,at); at+=13
        if not name.startswith(prefix) or '..' in name.split('/'): continue
        f.seek(pos); data=f.read(stored); data=zlib.decompress(data) if packed else data
        path=os.path.join(out,name); os.makedirs(os.path.dirname(path) or '.',exist_ok=True); open(path,'wb').write(data)
