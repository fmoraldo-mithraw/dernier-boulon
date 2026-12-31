#!/usr/bin/env python3
# Retire un toit orphelin (Peage, Church-City) dans une partie deja commencee : usage tools/toit_peage.py PEAGE.SAV|EGLISE.SAV sortie.SAV
# Le jeu ne laisse aucun script toucher aux toits. Seules les dalles du deuxieme toit changent, et seulement si ce sont bien elles ; le reste du fichier est garde octet pour octet.
import sys,gzip,struct
src,out=sys.argv[1:3]; raw=open(src,'rb').read(); packed=raw[:2]==b'\x1f\x8b'; d=bytearray(gzip.decompress(raw) if packed else raw)
w=lambda o:struct.unpack('>i',d[o:o+4])[0]
name=bytes(d[4:20]).split(b'\0')[0].decode('latin1').upper()
if not name.startswith(('PEAGE','EGLISE')): sys.exit('ni le Peage ni Church-City : '+name)
locals_,flags,globals_=w(0x20),w(0x28),w(0x30); at=0xEC+4*(max(0,globals_)+max(0,locals_))     # en-tete, puis variables de carte et variables locales
if flags&2: sys.exit('etage 0 absent')
WANT={64:{94:723,96:724},66:{92:727,94:728,96:729,98:730,100:731},68:{92:732,94:733,96:734,98:735,100:736},70:{92:737,94:738,96:739,98:740,100:741},72:{94:743,96:744,98:745}}
if name.startswith('EGLISE'): WANT={y:{74:a,76:b} for y,a,b in ((92,387,393),(94,398,346),(96,403,409),(98,404,409),(100,405,401),(102,406,409),(104,407,401),(106,408,409),(108,489,440))}
n=0
for y,row in WANT.items():
    for x,tile in row.items():
        i=(y//2)*100+(199-x)//2; o=at+4*i; roof=struct.unpack('>H',d[o:o+2])[0]
        if roof&0xFFF==1: continue
        if roof&0xFFF!=tile: sys.exit('dalle inattendue en %d,%d : %d au lieu de %d, rien n\'est ecrit'%(x,y,roof&0xFFF,tile))
        d[o:o+2]=struct.pack('>H',(roof&0xF000)|1); n+=1
open(out,'wb').write(gzip.compress(bytes(d),mtime=0) if packed else bytes(d)); print(n,'dalles retirees')
