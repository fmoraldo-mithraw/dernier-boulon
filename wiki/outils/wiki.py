# -*- coding: utf-8 -*-
"""Fabrique le wiki des quetes (wiki/*.md) depuis quetes.py, et le controle : images presentes, reponses citees mot pour mot, les 65 quetes du Pip-Boy.
python3 wiki/outils/wiki.py"""
import os,re,glob,html,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import site_abri as site
I=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(I); R=os.path.dirname(W); exec(open(I+'/quetes.py',encoding='utf-8').read())
norme=lambda t:re.sub(r'<([^<>^]*)\^[^<>]*>',r'\1',t).replace('\\"','"').lower()
tout=norme('\n'.join(l.split(' | ')[0] for f in glob.glob(R+'/content/*.txt') for l in open(f,encoding='utf-8'))+open(R+'/src/Content.cs',encoding='utf-8').read()+open(R+'/src/Arc.cs',encoding='utf-8').read())
noms={}
for f in glob.glob(R+'/content/*.txt'):
    for l in open(f,encoding='utf-8'):
        if l.startswith('@ '): p=l[2:].split(' | '); noms[p[0].strip()]=p[1].strip()
noms.update(BOTABLO='Le stand piégé',BOBASIL='Basile, le maire',BOFIRMI='Firmin, le marchand',BOODILE='Odile, à l\'usine',BONINO='Nino',BOJOSET='Josette',BOLEO='Léo, dans les galeries',BORAT='Les rats de la cave',BORATG='La Grosse',BOPOLIC='Un policier de Providence',BODEBOU='Le numéro 3',BOPRADE='Monsieur Pradel',BOANSEL='Anselme, le fossoyeur',
 trappe_interphone='L\'interphone de la trappe',generatrice='La génératrice',caisse_piece='La caisse en métal',caisse_nino='La caisse, chez Nino',presse='Une presse de l\'usine',puits_boulon='Le puits de Dernier Boulon',console='La console du programme',ascenseur='L\'ascenseur, niveau 1',armoire_vasseur='Le placard de Vasseur',trappe_bonne_entente='La trappe, près du puits',coffre_disque='Le coffre du disque',souche='La bonne souche',futs='Les fûts de poudre grise',echelle_station='L\'échelle de la station',manne='La Manne',brouette='La brouette',pompe_rivets='La pompe en panne',relique='La relique 214',pupitre='Le pupitre allumé',terminal_pause='Le terminal de la salle de pause',valves='L\'écran des quatre villages',coffre_poste1='Le coffre de la station',coffre_poste2='Le coffre de la Casse',coffre_poste3='Le coffre de la ferme',pompes='Une des trois pompes')
SECRET={'suite'}   # jamais sur l'accueil, dans les filtres ni dans la recherche : enorme revelation (demande de Fabien). On y arrive par la fiche du programme Bon Voisin.
pb=[]; vus=set()
def md(t,ou):
    for c in re.findall(r'« ([^»]*) »',t):
        if len(c)>9 and norme(c).strip() not in tout: pb.append(ou+' : pas trouve « '+c+' »')
    t=t.replace('« ','«\u00a0').replace(' »','\u00a0»'); return re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',t)
def nom(i): return noms.get(i,i)
ancre=lambda s:re.sub(r'[^\w\- ]','',s.lower()).replace(' ','-')
s=open(R+'/src/Make.cs',encoding='utf-8').read(); i=s.index('var qs=new[]{'); pip={('680' if g=='Q.Rats' else '681' if g=='Q.Leo' else '682' if g=='Q.Gen' else '683' if g=='Q.Vol' else g):t.split('¦')[0] for g,t in re.findall(r'\(area(?:\+\d+)?,([\w.]+),\d+,"((?:[^"\\]|\\.)*)"\)',s[i:s.index('};',i)])}
total=0
for k,p in enumerate(P):
    site.bandeau(W+'/images/bandeau_'+p['cle']+'.png',p['titre'],'%d quêtes'%len(p['q']) if len(p['q'])>1 else '1 quête')
    o=['![%s](images/bandeau_%s.png)'%(p['titre'],p['cle']),'','# '+p['titre'],'','[Accueil du wiki](README.md)','','<!-- Page fabriquee par wiki/outils/wiki.py : modifier wiki/outils/quetes.py -->','',p['intro'],'']
    for x in p['q']: o.append('- [%s](#%s)'%(x['titre'],ancre(x['titre'])))
    for x in p['q']:
        total+=1; vus.add(x['num']); ou=p['cle']+'/'+x['titre']
        if x['num'] not in pip: pb.append(ou+' : pas au Pip-Boy '+x['num'])
        o+=['','## '+x['titre'],'','> *'+pip.get(x['num'],'').replace('\\"','"')+'*','','**Qui la donne :** '+x['qui']+'.','','<table>']
        for n,(t,im) in enumerate(x['etapes'],1):
            cell=''
            for m in im:
                if not os.path.exists(W+'/images/'+m+'.jpg'): pb.append(ou+' : image absente '+m)
                cell+='<img src="images/%s.jpg" width="230" alt="%s"><br><sub>%s</sub><br>'%(m,html.escape(nom(m)),html.escape(nom(m)))
            o.append('<tr><td width="250" valign="top">%s</td><td valign="top"><b>%d.</b> %s</td></tr>'%(cell,n,md(t,ou)))
        o+=['</table>','','| Comment finir | Ce que tu gagnes |','|---|---|']+['| %s | %s |'%(md(a,ou),md(b,ou)) for a,b in x['issues']]
        if x['note']: o+=['','💡 '+md(x['note'],ou)]
        o+=['','[Haut de la page](#%s)'%ancre(p['titre'])]
    open(W+'/'+p['cle']+'.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
site.bandeau(W+'/images/bandeau_accueil.png','Le wiki des quêtes','Dernier Boulon, manuel du résident'); site.page(W,P,pip,nom,ancre,SECRET)
o=['![Le wiki des quêtes](images/bandeau_accueil.png)','','# Le wiki des quêtes de Dernier Boulon','','Les quêtes du mod, étape par étape, avec une image de chaque personne à qui parler et de chaque objet à cliquer (entouré en jaune).','','⚠️ **Tout est dévoilé**, y compris les fins.','','- Les images montrent la ville sans ses toits, pour voir l\'intérieur des maisons.','- « Discours, difficile » : un jet de compétence. S\'il rate, il revient le lendemain.','- Les gains sont ceux du mod. Une compétence ou une réputation peuvent ouvrir d\'autres réponses.','','## Par où commencer','','1. [Les rats de la cave](dernier-boulon.md#%s), puis [la trappe des galeries](dernier-boulon.md#%s) : l\'histoire principale commence là.'%(ancre('Les rats de la cave'),ancre('La trappe des galeries')),'2. [Le programme Bon Voisin](abri-47.md#%s) : comment entrer dans l\'abri, et les huit façons de décider de son sort.'%ancre('Le programme Bon Voisin'),'','## Toutes les quêtes, par lieu']
for p in [p for p in P if p['cle'] not in SECRET]: o+=['','### [%s](%s.md)'%(p['titre'],p['cle']),'','| Quête | Qui la donne |','|---|---|']+['| [%s](%s.md#%s) | %s |'%(x['titre'],p['cle'],ancre(x['titre']),x['qui']) for x in p['q']]
o+=['','---','','*Pages fabriquées par `wiki/outils/wiki.py` depuis `wiki/outils/quetes.py`. Les images viennent des cartes du mod (`wiki/outils/images.py`).*']
open(W+'/README.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print(total,'quetes ;','oubliees :',[(n,t[:50]) for n,t in pip.items() if n not in vus]); print('\n'.join('!!! '+z for z in pb) or 'tout est bon')
