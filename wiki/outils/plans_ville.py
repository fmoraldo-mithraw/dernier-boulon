# -*- coding: utf-8 -*-
"""Les ecrans de choix de la destination (les plans de ville du mod) pour le wiki, avec les reperes et les noms la ou le jeu les met.
python3 wiki/outils/plans_ville.py DOSSIER     DOSSIER : city.txt et worldmap.msg (fr.msg, en.msg) du mod fabrique, et du jeu, jamais dans git, font1.aaf, art_intrface_hotspot1.frm, color.pal (town get ...)"""
import struct,re,sys,os
I=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(I); R=os.path.dirname(W)
# page du wiki -> plans : dessin (art/twnXXXX.frm), nom du lieu dans city.txt, legende
PLANS={'dernier-boulon':[('boul','Dernier Boulon',('Dernier Boulon : où entrer','Last Bolt: where to enter')),('bonn','Bonne-Entente',('Bonne-Entente : où entrer','Harmony: where to enter'))],
 'vis-a-vis':[('visv','Vis-a-Vis',('Vis-à-Vis : où entrer','Loggerheads: where to enter'))],'providence':[('prov','Providence',('Providence : où entrer','Providence: where to enter'))],
 'bunker':[('bunk','Bunker de la Confrerie',('Le Tribut et le bunker : où entrer','Tribute and the bunker: where to enter'))],'depotville':[('depo','Depotville',('Dépôtville : où entrer','Junktown: where to enter'))],
 'eau-claire':[('ravi','Le ravin',('Le ravin : où entrer','The ravine: where to enter'))],'khans':[('mote','Le motel',('Le motel : où entrer','The motel: where to enter'))]}
NOTE=('L\'écran où l\'on choisit sa destination, en arrivant. Certains quartiers n\'y apparaissent qu\'après une première visite.','The screen where you choose your destination on arrival. Some districts only show there after a first visit.')
def image(cle,rang): return 'plan_'+cle+('_en' if rang else '')
def frm(p):
    b=open(p,'rb').read(); o=struct.unpack('>6I',b[34:58])[0]; w,h=struct.unpack('>HH',b[62+o:66+o]); return w,h,b[74+o:74+o+w*h]
def main(D):
    from PIL import Image
    pal=open(D+'/color.pal','rb').read(); rgb=lambda i:tuple(min(255,c*4) for c in pal[i*3:i*3+3])
    a=open(D+'/font1.aaf','rb').read(); haut,entre,mot,_=struct.unpack('>4H',a[4:12]); G=[struct.unpack('>HHI',a[12+8*k:20+8*k]) for k in range(256)]; base=12+8*256
    large=lambda t:sum((mot if c==' ' else G[ord(c)][0])+entre for c in t)
    villes={}
    for z in re.split(r'(?m)^\[Area ',open(D+'/city.txt',encoding='latin-1').read())[1:]:
        villes[re.search(r'(?m)^area_name=(.*?)\s*$',z)[1]]=(int(re.match(r'\d+',z)[0]),[tuple(map(int,e.split(',')[1:3])) for e in re.findall(r'(?m)^entrance_\d+=(.*)$',z)])
    hw,hh,hp=frm(D+'/art_intrface_hotspot1.frm')
    for L in PLANS.values():
        for cle,nom,_ in L:
            n,E=villes[nom]
            for rang,(lg,dos) in enumerate((('fr','french/'),('en',''))):
                M=dict((int(k),v) for k,v in re.findall(r'\{(\d+)\}\{[^}]*\}\{([^}]*)\}',open(D+'/'+lg+'.msg',encoding='latin-1').read()))
                w,h,px=frm(R+'/art/'+dos+'twn'+cle+'.frm'); im=Image.new('RGB',(w,h)); im.putdata([rgb(c) for c in px]); P=im.load()
                def pose(x,y,c):
                    if 0<=x<w and 0<=y<h: P[x,y]=c
                for k,(x,y) in enumerate(E):
                    if x<0: continue
                    x-=22; y-=21                       # le plan commence a (22,21) dans la fenetre du jeu
                    for j in range(hh):
                        for i in range(hw):
                            if hp[j*hw+i]: pose(x+i,y+j,rgb(hp[j*hw+i]))
                    t=M.get(200+10*n+k,''); X=x+hw//2-large(t)//2; Y=y+hh+2
                    for ombre in (1,0):
                        cx=X+ombre
                        for c in t:
                            gw,gh,go=G[ord(c)]
                            for j in range(gh):
                                for i in range(gw):
                                    v=a[base+go+j*gw+i]
                                    if v: pose(cx+i,Y+ombre+haut-gh+j,(0,0,0) if ombre else (60,248,0))
                            cx+=(mot if c==' ' else gw)+entre
                f=W+'/images/'+image(cle,rang)+'.jpg'; im.save(f,quality=88); print(f[len(W)+1:],w,h,[M.get(200+10*n+k) for k in range(len(E))])
if __name__=='__main__': main(sys.argv[1])
