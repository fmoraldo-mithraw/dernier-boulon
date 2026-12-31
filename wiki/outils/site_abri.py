# -*- coding: utf-8 -*-
"""L'habillage « abri » du wiki : wiki/index.html (page web complete, a ouvrir dans un navigateur) et les bandeaux des pages de GitHub. Appele par wiki.py."""
import base64,json,math,os,re,sys,unicodedata,carte
import plans_ville, lieux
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
def plan(r):
    """La carte cliquable, et la liste des villes avec leur distance depuis la Fosse."""
    x0,y0,x1,y1=carte.CADRE; b=lambda v:'data-l="%s"'%v['cle'] if v['cle'] else 'data-c="%s"'%v['nom']; v=carte.points(r)
    return '<div class="scroll"><div class="monde"><img id="monde" width="975" height="1140" alt="%s">'%('La carte du monde, avec les villes du mod au sud de la Fosse','The world map, with the mod\'s towns south of the Den')[r]+''.join('<button type="button" %s aria-label="%s%s" style="left:%.2f%%;top:%.2f%%"></button>'%(b(q),('Voir les quêtes : ','See the quests: ')[r],q['nom'],100*(q['x']-x0)/(x1-x0),100*(q['y']-y0)/(y1-y0)) for q in v if q['x'])+'</div></div><div><h2>%s</h2><ul>'%('Depuis la Fosse','From the Den')[r]+''.join('<li><button type="button" %s>%s</button><span>%s</span></li>'%(b(q),q['liste'],q['ou']) for q in v)+'</ul><p>%s</p></div>'%carte.TEXTE[r]+'<div id="debloquer"><h2>%s</h2><dl>'%('Comment débloquer chaque lieu','How to unlock each place')[r]+''.join('<dt class="titre">%s</dt>'%('Les lieux cachés','Hidden places')[r] if v is None else '<dt>%s</dt><dd>%s</dd>'%(v[r],v[3+r].replace('« ','«\u00a0').replace(' »','\u00a0»')) for v in carte.DEBLOQUER)+'</dl></div>'
def plan2(r):
    """La deuxieme partie : comment chaque lieu apparait."""
    return '<div id="debloquer"><h2>%s</h2><dl>'%('Comment débloquer chaque lieu','How to unlock each place')[r]+''.join('<dt>%s</dt><dd>%s</dd>'%(v[r],v[3+r].replace('« ','«\u00a0').replace(' »','\u00a0»')) for v in carte.DEBLOQUER2)+'</dl></div>'
def page(W,FR,EN,nom,ancre):
    """Une seule page pour les deux langues : les identifiants viennent du francais, pour que les cases cochees et les liens survivent au changement de langue."""
    plat=lambda t:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()).strip('-')
    ids={ancre(q['titre']):'q-'+plat(q['titre']) for p in FR['P'] for q in p['q']}; lien=lambda t:re.sub(r'\]\(#([^)]+)\)',lambda m:'](#'+ids[m.group(1)]+')',t)
    def donnees(L): return [dict(cle=p['cle'],partie=p['partie'],titre=p['titre'],intro=lien(p['intro']),plans=[dict(f=plans_ville.image(c,L['rang']),n=t[L['rang']]) for c,_,t in plans_ville.PLANS.get(p['cle'],[])],lieux=[dict(f=lieux.image(z),n=z[5+L['rang']]) for z in lieux.LIEUX.get(p['cle'],[])],q=[dict(id=ids[ancre(z['titre'])],titre=q['titre'],qui=q['qui'],pip=L['pip'].get(q['num'],''),note=lien(q['note']),etapes=[dict(t=lien(t),im=[dict(f=i,n=nom(L,i)) for i in im]) for t,im in q['etapes']],issues=[[lien(a),lien(b)] for a,b in q['issues']],rep=[[a,b,', '.join('%s %+d'%z for z in l)] for a,b,l in q.get('rep',[])]) for q,z in zip(p['q'],f['q'])]) for p,f in zip(L['P'],FR['P'])]
    D=dict(fr=donnees(FR),en=donnees(EN)); js=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\/').replace('},{"id"','},\n{"id"')
    t=open(W+'/outils/site_modele.html',encoding='utf-8').read().replace('__PORTE__',porte()).replace('__CARTES__',js(dict(fr=plan(0),en=plan(1),fr2=plan2(0),en2=plan2(1)))).replace('__DONNEES__',js(D)); open(W+'/index.html','w',encoding='utf-8',newline='\n').write(t)
    if '--seul' in sys.argv:   # la meme page, images comprises, en un seul fichier a envoyer ou a publier
        I={f:'data:image/jpeg;base64,'+base64.b64encode(open(W+'/images/'+f+'.jpg','rb').read()).decode() for f in ['carte','carte_en']+sorted({i['f'] for p in D['fr'] for q in p['q'] for e in q['etapes'] for i in e['im']}|{i['f'] for l in ('fr','en') for p in D[l] for i in p['plans']+p['lieux']})}
        open(sys.argv[sys.argv.index('--seul')+1],'w',encoding='utf-8',newline='\n').write(t.replace('const image=n=>`images/${n}.jpg`;','const IMAGES='+json.dumps(I,separators=(',\n',':'))+';\nconst image=n=>IMAGES[n];'))
def bandeau(f,titre,sous=''):
    from PIL import Image,ImageDraw,ImageFont
    S=2; w,h=1000*S,170*S; im=Image.new('RGB',(w,h),(29,79,159)); d=ImageDraw.Draw(im)
    for x in range(0,w,200*S): d.line((x,0,x,h),fill=(24,68,140),width=3*S)
    d.rectangle((0,h-16*S,w,h),fill=(28,36,48))
    for x in range(-20*S,w,44*S): d.polygon([(x,h),(x+16*S,h-16*S),(x+38*S,h-16*S),(x+22*S,h)],fill=(255,209,59))
    c=(w-105*S,72*S); d.polygon([(x+5*S,y+5*S) for x,y in roue(c[0],c[1],96*S)],fill=(20,58,120)); d.polygon(roue(c[0],c[1],96*S),fill=(154,166,174)); d.ellipse((c[0]-66*S,c[1]-66*S,c[0]+66*S,c[1]+66*S),fill=(255,209,59)); d.ellipse((c[0]-54*S,c[1]-54*S,c[0]+54*S,c[1]+54*S),fill=(29,79,159))
    P=next(p for p in ('/mnt/c/Windows/Fonts/ariblk.ttf','C:/Windows/Fonts/ariblk.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)); n=ImageFont.truetype(P,50*S); b=d.textbbox((0,0),'47',font=n); d.text((c[0]-(b[0]+b[2])/2,c[1]-(b[1]+b[3])/2),'47',font=n,fill=(255,209,59))
    z=44*S
    while True:
        t=ImageFont.truetype(P,z)
        if d.textlength(titre,font=t)<w-250*S: break
        z-=2*S
    y=(h-16*S)/2-(z*.72 if not sous else z*.95); d.text((32*S,y),titre,font=t,fill=(255,209,59))
    if sous: d.text((34*S,y+z*1.4),sous,font=ImageFont.truetype(next((q for q in ('/mnt/c/Windows/Fonts/arialbd.ttf','C:/Windows/Fonts/arialbd.ttf') if os.path.exists(q)),P),20*S),fill=(255,255,255))
    im.resize((1000,170),3).save(f,optimize=True)
