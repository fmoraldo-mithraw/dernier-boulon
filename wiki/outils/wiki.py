# -*- coding: utf-8 -*-
"""Fabrique le wiki des quetes, en francais (wiki/*.md) et en anglais (wiki/en/*.md), plus la page web bilingue (wiki/index.html), depuis quetes.py et quetes_en.py.
Controle : images presentes, reponses citees mot pour mot dans chaque langue, les quetes du Pip-Boy toutes la, les deux langues avec les memes etapes.
python3 wiki/outils/wiki.py [--seul fichier.html]"""
import os,re,glob,html,sys
I=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(I); R=os.path.dirname(W); sys.path.insert(0,I)
import site_abri as site, carte, reputation, plans_ville, lieux
lire=lambda p:open(p,encoding='utf-8').read()
exec(lire(I+'/quetes.py')); exec(lire(I+'/quetes_en.py'))
pb=[]
norme=lambda t:re.sub(r'<([^<>^\n]*)\^[^<>\n]*>',r'\1',t).replace('\\"','"').lower()
lignes=[l.rstrip('\n').split(' | ') for f in glob.glob(R+'/content/*.txt') for l in lire(f).split('\n')]; code=lire(R+'/src/Content.cs')+''.join(lire(R+'/src/'+n+'.cs') for n in ('Texts', 'Items', 'Talk', 'Crowds', 'Late', 'Things', 'Station', 'Bottom', 'Begun', 'Checks', 'MapScripts', 'Story', 'Folk'))
ancre=lambda s:re.sub(r'[^\w\- ]','',s.lower()).replace(' ','-')
NOMS_FR=dict(terminal_tourelles='Le terminal de sécurité',BODOCTE='Un homme en noeud papillon',BOSILEN='Quelqu\'un',BOANTEN='Le pupitre de la station météo',BOMARSH='Hank Marsh',BOIDAPE='Ida Pell',BOACHET='Un monsieur poli',BORUDGE='Rudge',BOMACHI='La dernière de sa série',BOGRANG='La grange, à Trois-Citernes',trou_motel='Le trou, dans le grand bain',fil_repaire='Un fil tendu',registre4='L\'écran des dortoirs',sous_station='La machine de la station',terminal_porte='Le terminal de la grande porte',sacoche='La sacoche du facteur',coffre_seraphin='Le coffre de Séraphin',BOCHEFD='Le chef de dortoir',BOTABLO='Le stand piégé',BOBASIL='Basile, le maire',BOFIRMI='Firmin, le marchand',BOODILE='Odile, à l\'usine',BONINO='Nino',BOJOSET='Josette',BOLEO='Léo, dans les galeries',BORAT='Les rats de la cave',BORATG='La Grosse',BOPOLIC='Un policier de Providence',BODEBOU='Le numéro 3',BOPRADE='Monsieur Pradel',BOANSEL='Anselme, le fossoyeur',
 trappe_interphone='L\'interphone de la trappe',generatrice='La génératrice',caisse_piece='La caisse en métal',caisse_nino='La caisse, chez Nino',presse='Une presse de l\'usine',puits_boulon='Le puits de Dernier Boulon',console='La console du programme',ascenseur='L\'ascenseur, niveau 1',armoire_vasseur='Le placard de Vasseur',trappe_bonne_entente='La trappe, près du puits',coffre_disque='Le coffre du disque',souche='La bonne souche',futs='Les fûts de poudre grise',echelle_station='L\'échelle de la station',manne='La Manne',brouette='La brouette',pompe_rivets='La pompe en panne',relique='La relique 214',pupitre='Le pupitre allumé',terminal_pause='Le terminal de la salle de pause',valves='L\'écran des quatre villages',coffre_poste1='Le coffre de la station',coffre_poste2='Le coffre de la Casse',coffre_poste3='Le coffre de la ferme',pompes='Une des trois pompes')
# --- les textes propres a chaque langue
FR=dict(l='fr',rang=0,P=P,noms=NOMS_FR,cite=r'« ([^»]*) »',dos='',img='images/',prefixe='',fichier={p['cle']:p['cle'] for p in P},n=lambda n:'%d quêtes'%n if n>1 else '1 quête',
 accueil='Accueil du wiki',autre='[English version](%s)',qui='Qui la donne :',finir='Comment finir',gain='Ce que tu gagnes',haut='Haut de la page',titre='Le wiki des quêtes',sous='Dernier Boulon, manuel du résident',long='Le wiki des quêtes de Dernier Boulon',
 intro=['Les quêtes du mod, étape par étape, avec une image de chaque personne à qui parler et de chaque objet à cliquer (entouré en jaune).','','⚠️ **Tout est dévoilé**, y compris les fins.','','- Les images montrent la ville sans ses toits, pour voir l\'intérieur des maisons.','- « Discours, difficile » : un jet de compétence. S\'il rate, il revient le lendemain.','- Les gains sont ceux du mod. Une compétence ou une réputation peuvent ouvrir d\'autres réponses.'],
 debloquer='Comment débloquer chaque lieu',comment='Comment le faire apparaître',caches='Les lieux cachés',carte='La carte',alt='Les villes du mod sur la carte du monde, au sud de la Fosse',ville='Ville',fosse='Depuis la Fosse',debut='Par où commencer',d1='1. [Les rats de la cave](%s), puis [la trappe des galeries](%s) : l\'histoire principale commence là.',d2='2. [Le programme Bon Voisin](%s) : comment entrer dans l\'abri, et les huit façons de décider de son sort.',
 merci='Les dessins de l\'armure des Rangers de la RNC sont de **Goat_Boy11**, avec son accord ; ils ont été faits à l\'origine pour **Fallout Yesterday**.',
 parties=('Première partie : Dernier Boulon','Deuxième partie : Dépôtville'),mot=('Au sud de la Fosse. À jouer dès le début, à tout niveau.','Au sud, entre l\'Abri 13 et l\'Abri 15, dans la RNC. Pour un personnage de niveau 10 au moins ; on y va en parlant au sénateur Tibbets, dans le bureau de la présidente Tandi.'),
 reput='Réputation',choix='Ta réponse',effet='Ce que ça change',toutes='Toutes les quêtes, par lieu',quete='Quête',donne='Qui la donne')
EN=dict(l='en',rang=1,P=EN,noms=NOMS,cite=r'“([^”]*)”',dos='en/',img='../images/',prefixe='en_',fichier={'compagnons':'companions','dernier-boulon':'last-bolt','abri-47':'vault-47','vis-a-vis':'loggerheads','providence':'providence','peage':'tollhouse','bunker':'bunker','relais':'relay','neuf-cents':'nine-hundred','church-city':'church-city','kermesse':'funfair','depotville':'junktown','eau-claire':'clear-water','khans':'khans','veilleur':'watchman'},n=lambda n:'%d quests'%n if n>1 else '1 quest',
 accueil='Wiki home',autre='[Version française](%s)',qui='Who gives it:',finir='How to finish',gain='What you get',haut='Back to top',titre='The quest wiki',sous='Last Bolt, a dweller\'s handbook',long='The Last Bolt quest wiki',
 intro=['Every quest in the mod, step by step, with a picture of each person to talk to and each object to click (ringed in yellow).','','⚠️ **Everything is given away**, endings included.','','- The pictures show the towns without their roofs, so you can see inside the houses.','- “Speech, hard” means a skill roll. If it fails, you can try again the next day.','- Rewards are the mod\'s own. A skill or a reputation may open other replies.'],
 debloquer='How to unlock each place',comment='How to make it appear',caches='Hidden places',carte='The map',alt='The mod\'s towns on the world map, south of the Den',ville='Town',fosse='From the Den',debut='Where to start',d1='1. [The rats in the cellar](%s), then [the hatch in the tunnels](%s): the main story starts there.',d2='2. [The Good Neighbor Program](%s): how to get into the Vault, and the eight ways to decide its fate.',
 merci='The sprites of the NCR Ranger armor are by **Goat_Boy11**, used with his permission; they were originally made for **Fallout Yesterday**.',
 parties=('Part one: Last Bolt','Part two: Junktown'),mot=('South of the Den. Playable from the start, at any level.','To the south, between Vault 13 and Vault 15, in the NCR. For a character of level 10 or more; you get there by talking to Senator Tibbets, in President Tandi\'s office.'),
 reput='Reputation',choix='Your reply',effet='What it changes',toutes='All the quests, by place',quete='Quest',donne='Who gives it')
# --- l'anglais prend ses images dans le francais, et doit avoir les memes etapes
for a,b in zip(FR['P'],EN['P']):
    if a['cle']!=b['cle'] or [x['num'] for x in a['q']]!=[x['num'] for x in b['q']]: sys.exit('quetes.py et quetes_en.py different : '+a['cle'])
    for x,y in zip(a['q'],b['q']):
        if (len(x['etapes']),len(x['issues']),bool(x['note']))!=(len(y['etapes']),len(y['issues']),bool(y['note'])): pb.append('pas les memes etapes en anglais : '+x['num'])
        y['etapes']=[(t,im) for t,(_,im) in zip(y['etapes'],x['etapes'])]
s=lire(R+'/src/Make.cs'); i=s.index('var qs=new[]{'); tr={norme(l[0]):l[1] for l in lignes if len(l)>1}
pip={{'Q.Rats':'680','Q.Leo':'681','Q.Gen':'682','Q.Vol':'683'}.get(g,g)+('b' if n=='20' else ''):(t.replace('\\"','"').split('¦') if '¦' in t else [t,tr.get(norme(t),'')]) for g,n,t in re.findall(r'\((?:area|depot)(?:\+\d+)?,([\w.]+),(\d+),"((?:[^"\\]|\\.)*)"\)',s[i:s.index('};',i)])}
for L in (FR,EN):
    r=L['rang']; L['pip']={k:v[r] for k,v in pip.items()}; L['noms']={**{l[0][2:].strip():l[1+r].strip() for l in lignes if l[0].startswith('@ ') and len(l)>2},**L['noms']}; L['tout']=norme('\n'.join(l[r] for l in lignes if len(l)>r)+code)
for L in (FR,EN): L['noms'].update({lieux.image(z):z[5+L['rang']] for l in lieux.LIEUX.values() for z in l})
nom=lambda L,i:L['noms'].get(i,i)
def nom_sur(L,i,ou):
    if i not in L['noms']: pb.append(ou+' : pas de nom '+L['l']+' pour '+i)
    return nom(L,i)
def cible(L,h):
    """Un lien interne s'ecrit toujours avec l'ancre francaise."""
    for a,b in zip(FR['P'],L['P']):
        for x,y in zip(a['q'],b['q']):
            if ancre(x['titre'])==h: return ancre(y['titre'])
    pb.append('lien perdu #'+h); return h
def md(L,t,ou):
    for c in re.findall(L['cite'],t):
        if norme(c).strip() not in L['tout']: pb.append(ou+' : pas trouve « '+c+' »')
    t=t.replace('« ','«\u00a0').replace(' »','\u00a0»'); t=re.sub(r'\]\(#([^)]+)\)',lambda m:'](#'+cible(L,m.group(1))+')',t); return re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',t)
ecrire=lambda p,o:open(p,'w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n')
for L in (FR,EN):
    D=W+'/'+L['dos']; os.makedirs(D,exist_ok=True); autre=EN if L is FR else FR; vers='en/%s.md' if L is FR else '../%s.md'
    for p in L['P']:
        site.bandeau(W+'/images/'+L['prefixe']+'bandeau_'+p['cle']+'.png',p['titre'],L['n'](len(p['q'])))
        o=['![%s](%s%sbandeau_%s.png)'%(p['titre'],L['img'],L['prefixe'],p['cle']),'','# '+p['titre'],'','['+L['accueil']+'](README.md) · '+L['autre']%(vers%autre['fichier'][p['cle']]),'','<!-- Page fabriquee par wiki/outils/wiki.py : modifier wiki/outils/quetes.py ou quetes_en.py -->','',p['intro'],'']
        if p['cle'] in plans_ville.PLANS:
            Z=plans_ville.PLANS[p['cle']]; o+=['<table><tr>'+''.join('<td align="center"><img src="%s%s.jpg" width="340" alt="%s"><br><sub>%s</sub></td>'%(L['img'],plans_ville.image(c,L['rang']),html.escape(t[L['rang']]),html.escape(t[L['rang']])) for c,_,t in Z)+'</tr></table>','','*'+plans_ville.NOTE[L['rang']]+'*','']; pb+=['plan absent '+c for c,_,_ in Z if not os.path.exists(W+'/images/'+plans_ville.image(c,L['rang'])+'.jpg')]
        if p['cle'] in lieux.LIEUX:
            Z=lieux.LIEUX[p['cle']]; K=2; o+=['<table>']+['<tr>'+''.join('<td align="center"><img src="%s%s.jpg" width="430" alt="%s"><br><sub>%s</sub></td>'%(L['img'],lieux.image(z),html.escape(z[5+L['rang']]),html.escape(z[5+L['rang']])) for z in Z[i:i+K])+'</tr>' for i in range(0,len(Z),K)]+['</table>','','*'+lieux.NOTE[L['rang']]+'*','']; pb+=['vue absente '+lieux.image(z) for z in Z if not os.path.exists(W+'/images/'+lieux.image(z)+'.jpg')]
        for x in p['q']: o.append('- [%s](#%s)'%(x['titre'],ancre(x['titre'])))
        for x in p['q']:
            ou=L['l']+'/'+p['cle']+'/'+x['titre']
            if x['num'].rstrip('b').isdigit() and not L['pip'].get(x['num']): pb.append(ou+' : pas au Pip-Boy '+x['num'])
            o+=['','## '+x['titre'],'','> *'+L['pip'].get(x['num'],'')+'*','','**'+L['qui']+'** '+x['qui']+'.','','<table>']
            for n,(t,im) in enumerate(x['etapes'],1):
                cell=''
                for m in im:
                    if not os.path.exists(W+'/images/'+m+'.jpg'): pb.append(ou+' : image absente '+m)
                    z=html.escape(nom_sur(L,m,ou)); cell+='<img src="%s%s.jpg" width="230" alt="%s"><br><sub>%s</sub><br>'%(L['img'],m,z,z)
                o.append('<tr><td width="250" valign="top">%s</td><td valign="top"><b>%d.</b> %s</td></tr>'%(cell,n,md(L,t,ou)))
            o+=['</table>','','| %s | %s |'%(L['finir'],L['gain']),'|---|---|']+['| %s | %s |'%(md(L,a,ou),md(L,b,ou)) for a,b in x['issues']]
            x['rep']=reputation.quete(x['num'],L['noms'],L['rang'])
            if x['rep']: o+=['','**'+L['reput']+'**','','| %s | %s |'%(L['choix'],L['effet']),'|---|---|']+['| %s : %s | %s |'%(q,html.escape(t).replace('|','/'),', '.join('%s %+d'%z for z in l)) for q,t,l in x['rep']]
            if x['note']: o+=['','💡 '+md(L,x['note'],ou)]
            o+=['','[%s](#%s)'%(L['haut'],ancre(p['titre']))]
        ecrire(D+L['fichier'][p['cle']]+'.md',o)
    lien=lambda num:next(L['fichier'][p['cle']]+'.md#'+ancre(x['titre']) for p in L['P'] for x in p['q'] if x['num']==num)
    site.bandeau(W+'/images/'+L['prefixe']+'bandeau_accueil.png',L['titre'],L['sous'])
    o=['![%s](%s%sbandeau_accueil.png)'%(L['titre'],L['img'],L['prefixe']),'','# '+L['long'],'',L['autre']%(vers%'README'),'']+L['intro']+['','## '+L['carte'],'','![%s](%scarte%s.jpg)'%(L['alt'],L['img'],'_en' if L is EN else ''),'','| %s | %s |'%(L['ville'],L['fosse']),'|---|---|']
    o+=['| %s | %s |'%('[%s](%s.md)'%(v['liste'],L['fichier'][v['cle']]) if v['cle'] else v['liste'],v['ou']) for v in carte.points(L['rang'])]+['',carte.TEXTE[L['rang']],'','## '+L['debloquer'],'','| %s | %s |'%(L['ville'],L['comment']),'|---|---|']+['| **%s** | |'%L['caches'] if v is None else '| %s | %s |'%('[%s](%s.md)'%(v[L['rang']],L['fichier'][v[2]]) if v[2] else v[L['rang']],md(L,v[3+L['rang']],L['l']+'/debloquer')) for v in carte.DEBLOQUER]+['','**'+L['parties'][1]+'**','','| %s | %s |'%(L['ville'],L['comment']),'|---|---|']+['| [%s](%s.md) | %s |'%(v[L['rang']],L['fichier'][v[2]],md(L,v[3+L['rang']],L['l']+'/debloquer2')) for v in carte.DEBLOQUER2]+['','## '+L['debut'],'',L['d1']%(lien('680'),lien('684')),L['d2']%lien('685'),'','## '+L['toutes']]; avant=0
    for p in L['P']:
        if p['partie']!=avant: avant=p['partie']; o+=['','### '+L['parties'][avant-1],'',L['mot'][avant-1]]
        o+=['','#### [%s](%s.md)'%(p['titre'],L['fichier'][p['cle']]),'','| %s | %s |'%(L['quete'],L['donne']),'|---|---|']+['| [%s](%s.md#%s) | %s |'%(x['titre'],L['fichier'][p['cle']],ancre(x['titre']),x['qui']) for x in p['q']]
    o+=['','---','',L['merci']]
    ecrire(D+'README.md',o)
site.page(W,FR,EN,nom,ancre)
vus={x['num'] for p in P for x in p['q']}
print(len(vus),'quetes ;','oubliees :',[(n,t[0][:50]) for n,t in pip.items() if n not in vus]); print('\n'.join('!!! '+z for z in pb) or 'tout est bon')
