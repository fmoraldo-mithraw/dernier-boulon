# ajoute le dossier hd2d au dernier mod.zip prepare, comme paquet.sh le fera
import zipfile,hashlib,io,os
R='E:/gitroot/dernier-boulon/hd2d/'; a=zipfile.ZipFile('E:/hd2d-essai/inst/mod.zip'); o=zipfile.ZipFile('E:/hd2d-essai/inst/mod_hd.zip','w')
s=[l for l in a.read('sommes.txt').decode().splitlines() if len(l)>66]
for e in a.infolist():
    if e.filename!='sommes.txt' and not e.is_dir(): o.writestr(zipfile.ZipInfo(e.filename,e.date_time),a.read(e),zipfile.ZIP_STORED)
b=io.BytesIO(); z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
for d in ('source','fabrication'):
    for n in os.listdir(R+d): z.write(R+d+'/'+n,d+'/'+n)
z.write(R+'LISEZMOI.md','LISEZMOI.md'); z.close()
for n,x in [(k,open(R+k,'rb').read()) for k in ('ddraw.dll','hd2d.ini','LICENCE-sfall.txt')]+[('source.zip',b.getvalue())]: o.writestr('hd2d/'+n,x); s.append(hashlib.sha256(x).hexdigest()+'  hd2d/'+n)
o.writestr('sommes.txt','\n'.join(s)+'\n'); o.close(); print(len(s),'fichiers')
