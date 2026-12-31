import sys,os,shutil,importlib.util
s=importlib.util.spec_from_file_location('hd','E:/gitroot/dernier-boulon/hd2d/installe.py'); hd=importlib.util.module_from_spec(s); s.loader.exec_module(hd)
for a in [(2560,1440,True,True,(2560,1440)),(640,480,False,False,(1920,1080)),(1280,720,False,True,(1920,1080)),(1920,1080,False,False,(1920,1080)),(1024,768,False,False,(3840,2160)),(800,600,False,False,(1366,768)),(1280,720,False,False,None),(1920,1200,True,False,(1920,1200)),(640,480,False,True,(2560,1440))]: print(a,'->',hd.affichage(*a))
F='E:/hd2d-essai/faux'; O='E:/hd2d-essai/origine/'; shutil.rmtree(F,ignore_errors=True); os.makedirs(F)
for n in ('ddraw.dll','ddraw.ini','f2_res.ini'): shutil.copy(O+n,F)
shutil.copy('E:/hd2d-essai/essai_jeu/d3dx9_43.dll',F); N=hd.octets('E:/gitroot/dernier-boulon/hd2d/ddraw.dll'); M=hd.octets('E:/gitroot/dernier-boulon/hd2d/hd2d.ini')
print('version',hd.version(hd.octets(O+'ddraw.dll')),'| notre',hd.version(N)); print('pose',hd.poser(F,N,M,(2560,1440)),hd.pose(F),'| encore',hd.poser(F,N,M,(2560,1440)))
print(open(F+'/_anciens_mods/hd2d_avant.txt').read().replace('\n',' ')); print('enleve',hd.enlever(F),[n for n in ('ddraw.dll','ddraw.ini','f2_res.ini') if hd.octets(O+n)!=hd.octets(F+'/'+n)],'| encore',hd.enlever(F)); shutil.rmtree(F)
