# -*- coding: utf-8 -*-
"""L'habillage « abri » du wiki : wiki/index.html (page web complete, a ouvrir dans un navigateur) et les bandeaux des pages de GitHub. Appele par wiki.py."""
import base64,json,math,os,re,sys
def roue(cx,cy,r,n=12,creux=.86,largeur=.62):
    p=[]
    for k in range(n):
        a=2*math.pi*k/n; d=math.pi/n
        for q,rr in ((-d,creux),(-d*largeur,creux),(-d*largeur*.8,1),(d*largeur*.8,1),(d*largeur,creux)): p.append((cx+r*rr*math.cos(a+q),cy+r*rr*math.sin(a+q)))
    return p
pts=lambda l:' '.join('%.1f,%.1f'%q for q in l)
def porte():
    """La grande porte, roulee sur le cote : l'ouverture eclairee, le mur de tole, la roue et son 47."""
    s=['<svg id="porte" viewBox="0 0 640 400" preserveAspectRatio="xMidYMax slice" role="img" aria-label="La grande porte de l\'Abri 47, une roue dentée roulée sur le côté"><defs><clipPath id="trou"><circle cx="205" cy="212" r="142"/></clipPath><linearGradient id="lum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b8"/><stop offset="1" stop-color="#ffd13b"/></linearGradient><linearGradient id="fer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c3ccd2"/><stop offset="1" stop-color="#7c8a94"/></linearGradient></defs>']
    s.append('<rect width="640" height="400" fill="#6f7f8c"/>')
    for x in range(0,640,128): s.append('<rect x="%d" y="0" width="124" height="362" fill="#8796a1"/><rect x="%d" y="0" width="124" height="7" fill="#a5b2bb"/>'%(x+2,x+2)+''.join('<circle cx="%d" cy="%d" r="4.5" fill="#5c6b77"/>'%(x+a,y) for a in(16,112) for y in(24,340)))
    s.append('<polygon points="%s" fill="#45525e"/><circle cx="205" cy="212" r="150" fill="#2f3a45"/><circle cx="205" cy="212" r="142" fill="url(#lum)"/>'%pts(roue(205,212,186)))
    s.append('<g clip-path="url(#trou)"><polygon points="60,70 140,140 140,275 60,370" fill="#4f79bd"/><polygon points="350,70 270,140 270,275 350,370" fill="#1d4f9f"/><polygon points="60,370 140,275 270,275 350,370" fill="#e0a92a"/><polygon points="60,54 140,140 270,140 350,54" fill="#fff8d8"/><rect x="140" y="140" width="130" height="135" fill="#fffbe6"/>')
    s.append('<g fill="#143a78"><circle cx="205" cy="168" r="17"/><path d="M181 190h48l9 58h-13l-3-27v70h-15v-46h-6v46h-15v-70l-3 27h-13z"/></g><path d="M201 190h8v52h-8z" fill="#ffd13b"/><rect x="183" y="237" width="44" height="7" fill="#ffd13b"/></g>')
    s.append('<rect y="352" width="640" height="48" fill="#3c4853"/><rect y="352" width="640" height="6" fill="#64727e"/>'+''.join('<polygon points="%d,400 %d,372 %d,372 %d,400" fill="#ffd13b"/>'%(x,x+22,x+50,x+28) for x in range(-20,660,56)))
    s.append('<polygon points="%s" fill="#33404b"/><polygon points="%s" fill="url(#fer)"/>'%(pts(roue(478,206,166)),pts(roue(470,200,166))))
    s.append('<circle cx="470" cy="200" r="118" fill="#6b7a86"/><circle cx="467" cy="197" r="112" fill="#ffd13b"/><circle cx="467" cy="197" r="94" fill="#1d4f9f"/>'+''.join('<circle cx="%.1f" cy="%.1f" r="6" fill="#4d5b67"/>'%(470+130*math.cos(a*math.pi/6),200+130*math.sin(a*math.pi/6)) for a in range(12)))
    s.append('<text x="467" y="233" text-anchor="middle" font-family="Bowlby One,Arial Black,Impact,sans-serif" font-size="98" fill="#ffd13b">47</text></svg>'); return ''.join(s)
def page(W,P,pip,nom,ancre,secret=()):
    ids={}
    for p in P:
        for q in p['q']: ids[(p['cle'],ancre(q['titre']))]='q-'+re.sub(r'[^a-z0-9]+','-',__import__('unicodedata').normalize('NFD',q['titre']).encode('ascii','ignore').decode().lower()).strip('-')
    def lien(t,cle):
        def f(m):
            c,_,h=m.group(2).partition('#'); c=c[:-3] or cle
            return '[%s](#%s)'%(m.group(1),ids.get((c,h)) or next(v for (a,b),v in ids.items() if a==c))
        return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',f,t)
    D=[dict(cle=p['cle'],secret=p['cle'] in secret,titre=p['titre'],intro=lien(p['intro'],p['cle']),q=[dict(id=ids[(p['cle'],ancre(q['titre']))],titre=q['titre'],qui=q['qui'],pip=pip.get(q['num'],'').replace('\\"','"'),note=lien(q['note'],p['cle']),etapes=[dict(t=lien(t,p['cle']),im=[dict(f=i,n=nom(i)) for i in im]) for t,im in q['etapes']],issues=[[lien(a,p['cle']),lien(b,p['cle'])] for a,b in q['issues']]) for q in p['q']]) for p in P]
    t=open(W+'/outils/site_modele.html',encoding='utf-8').read().replace('__PORTE__',porte()).replace('__DONNEES__',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/').replace('},{"id"','},\n{"id"')); open(W+'/index.html','w',encoding='utf-8').write(t)
    if '--seul' in sys.argv:   # la meme page, images comprises, en un seul fichier a envoyer ou a publier
        I={i['f']:'data:image/jpeg;base64,'+base64.b64encode(open(W+'/images/'+i['f']+'.jpg','rb').read()).decode() for p in D for q in p['q'] for e in q['etapes'] for i in e['im']}
        open(sys.argv[sys.argv.index('--seul')+1],'w',encoding='utf-8').write(t.replace('const image=n=>`images/${n}.jpg`;','const IMAGES='+json.dumps(I,separators=(',\n',':'))+';\nconst image=n=>IMAGES[n];'))
def bandeau(f,titre,sous=''):
    from PIL import Image,ImageDraw,ImageFont
    S=2; w,h=1000*S,170*S; im=Image.new('RGB',(w,h),(29,79,159)); d=ImageDraw.Draw(im)
    for x in range(0,w,200*S): d.line((x,0,x,h),fill=(24,68,140),width=3*S)
    d.rectangle((0,h-16*S,w,h),fill=(28,36,48))
    for x in range(-20*S,w,44*S): d.polygon([(x,h),(x+16*S,h-16*S),(x+38*S,h-16*S),(x+22*S,h)],fill=(255,209,59))
    c=(w-105*S,72*S); d.polygon([(x+5*S,y+5*S) for x,y in roue(c[0],c[1],96*S)],fill=(20,58,120)); d.polygon(roue(c[0],c[1],96*S),fill=(154,166,174)); d.ellipse((c[0]-66*S,c[1]-66*S,c[0]+66*S,c[1]+66*S),fill=(255,209,59)); d.ellipse((c[0]-54*S,c[1]-54*S,c[0]+54*S,c[1]+54*S),fill=(29,79,159))
    P=next(p for p in ('/mnt/c/Windows/Fonts/ariblk.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)); n=ImageFont.truetype(P,50*S); b=d.textbbox((0,0),'47',font=n); d.text((c[0]-(b[0]+b[2])/2,c[1]-(b[1]+b[3])/2),'47',font=n,fill=(255,209,59))
    z=44*S
    while True:
        t=ImageFont.truetype(P,z)
        if d.textlength(titre,font=t)<w-250*S: break
        z-=2*S
    y=(h-16*S)/2-(z*.72 if not sous else z*.95); d.text((32*S,y),titre,font=t,fill=(255,209,59))
    if sous: d.text((34*S,y+z*1.4),sous,font=ImageFont.truetype('/mnt/c/Windows/Fonts/arialbd.ttf' if os.path.exists('/mnt/c/Windows/Fonts/arialbd.ttf') else P,20*S),fill=(255,255,255))
    im.resize((1000,170),3).save(f,optimize=True)
