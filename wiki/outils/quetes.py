# -*- coding: utf-8 -*-
"""Le texte du wiki des quetes. Chaque quete : numero (GVAR du Pip-Boy), titre, donneur, etapes (texte, images), issues, remarque.
« ... » : une reponse du joueur ou un mot du jeu, mot pour mot ; wiki.py verifie qu'elle existe encore dans content/ ou src/Content.cs."""
P=[]
def page(cle,titre,intro,partie=1): P.append(dict(cle=cle,titre=titre,intro=intro,partie=partie,q=[]))   # partie 1 : Dernier Boulon, 2 : Dépôtville
def q(num,titre,qui,etapes,issues,note=''): P[-1]['q'].append(dict(num=num,titre=titre,qui=qui,etapes=etapes,issues=issues,note=note))

page('dernier-boulon','Dernier Boulon et les Rivets','Dernier Boulon est au sud de la Fosse, visible dès le début sur la carte du monde. Les Rivets sont le quartier du bas : on y va à pied, par le bas de la carte.')
q('680','Les rats de la cave','Basile, le maire',[
 ('Parle à Basile : « Est-ce que je peux vous aider à quelque chose ? », puis « D\'accord, je m\'occupe de vos rats. »',['BOBASIL']),
 ('Descends par l\'échelle, au milieu de l\'usine. Tue **tous** les rats de la cave, puis ceux des galeries, juste en dessous. Un très gros rat attend au fond : emporte des stimpaks.',['BORAT','BORATG']),
 ('Reviens voir Basile : « J\'ai nettoyé la cave et les galeries. Il n\'y a plus un seul rat vivant. »',['BOBASIL'])],
 [('Rats morts','100 $, 150 XP, karma +10')],'Tu peux aussi tuer les rats d\'abord et réclamer ensuite.')
q('681','Le fils de Firmin','Firmin, le marchand',[
 ('Parle à Firmin : « Tu regardes sans arrêt du côté de la porte. Quelque chose ne va pas ? », puis « Je vais aller te le chercher. »',['BOFIRMI']),
 ('Léo est dans les galeries, sous la cave de l\'usine. S\'il n\'y a plus de rats, dis-lui : « Il n\'y a plus de rats. Tu peux rentrer chez toi. » Avec 7 en Charisme ou 50 % en Discrétion, tu peux le faire passer entre les rats.',['BOLEO']),
 ('Retourne à la boutique : « Alors, est-ce que Léo est bien rentré ? »',['BOFIRMI'])],
 [('Léo rentre','une veste, deux stimpaks, 150 XP, et des prix d\'ami chez Firmin'),('Léo meurt','quête perdue : Firmin te met dehors')])
q('682','La génératrice','Odile, à l\'usine',[
 ('Demande du travail à Odile : « Tu aurais du travail pour moi ? »',['BOODILE']),
 ('La pièce de rechange est dans une caisse en métal, à la cave de l\'usine.',['caisse_piece']),
 ('Monte-la sur la génératrice, au fond de l\'atelier. Avec 40 % en Réparation, tu peux aussi essayer sans la pièce.',['generatrice']),
 ('Reviens voir Odile : « Ca y est, la génératrice tourne de nouveau. »',['BOODILE'])],
 [('Génératrice réparée','150 $, un couteau, 190 XP')])
q('683','Les pièces volées','Odile, à l\'usine',[
 ('Après la génératrice, demande à Odile : « Est-ce qu\'il y a autre chose qui ne va pas, à l\'usine ? »',['BOODILE']),
 ('Fouille la caisse, chez Nino. Elle est fermée par un cadenas : sa grand-mère a la clé, sinon Crochetage ou un pied-de-biche.',['caisse_nino','BOJOSET']),
 ('Parle à Nino : « J\'ai trouvé la caisse chez toi. Il y a le poinçon de l\'usine dessus. » Il vole pour soigner sa grand-mère. Donne-lui un stimpak ou deux poudres médicinales, et il remet tout en place.',['BONINO']),
 ('Va voir Odile : « J\'ai découvert qui se sert dans ton stock. »',['BOODILE'])],
 [('« C\'est Nino, mais il le fait pour soigner sa grand-mère. Donne-lui une chance. » (Discours, facile)','il garde sa place : 100 $, 230 XP, karma +30'),
  ('« C\'étaient les rats. Ils emportent tout ce qui brille. » (Discours, si Nino a tout rendu)','50 $, 190 XP, karma +10'),
  ('« C\'est Nino. Il revend tes pièces à un caravanier. »','il est renvoyé : 100 $, 110 XP')])
q('684','La trappe des galeries','Basile',[
 ('Quand il n\'y a plus de rats, demande à Basile : « Tout va bien, maintenant qu\'il n\'y a plus de rats ? », puis « D\'accord, j\'irai voir. »',['BOBASIL']),
 ('Au fond des galeries, parle dans l\'interphone, à côté de la trappe. Plusieurs façons d\'ouvrir : le mot de passe, « cuivre rouge », que donne Ferdinand ; l\'étiquette prise sur la Grosse, le gros rat ; un baratin (Discours) ; ou « [Dévisser le boîtier et chercher le bon fil.] » (Science).',['trappe_interphone']),
 ('Tu arrives devant l\'Abri 47. Fais-y un tour, puis retourne voir Basile : « J\'ai vu ce qu\'il y a sous la trappe. »',['BOBASIL'])],
 [('« C\'est un abri. Des gens y vivent, et ils vous étudient depuis des générations. »','100 $, 230 XP, karma +15'),
  ('« Rien qu\'un vieux dépôt, complètement vide. [Mentir.] »','50 $, 80 XP, karma -10 ; il faut mentir pour devenir l\'agent de Vasseur')])
q('679','Les remèdes de Ferdinand','Nino, ou Marcel',[
 ('Demande à Nino : « C\'est qui, ce caravanier qui te donne des remèdes ? » (ou écoute les histoires de Marcel, aux Rivets)',['BONINO','BOMARCE']),
 ('Fais avouer Ferdinand. Avec 7 en Perception : « L\'étiquette dit "Abri 47", et la colle est fraîche. » Sinon : Docteur, Discours, ou le bon de livraison que garde Séraphin, à Providence.',['BOFERDI']),
 ('Décide de la suite avec lui.',['BOFERDI'])],
 [('Lui prendre son carnet de comptes (Vol) et le lui mettre sous le nez, lui faire peur (Discours) ou lui donner 100 $','il soigne Josette gratuitement : 190 XP, karma +20'),
  ('Guérir Josette d\'abord, puis « Josette est guérie. Tu peux remballer tes poudres. »','190 XP, karma +10'),
  ('« On partage moitié-moitié, et je n\'ai rien entendu. »','150 $, 110 XP, karma -20'),
  ('Le dénoncer à Vasseur : « Ferdinand revend les remèdes que vous lui donnez. »','110 XP')])
q('691','La toux de Josette','Josette, Ferdinand ou l\'infirmerie',[
 ('Josette tousse à cause d\'un produit de l\'abri. L\'infirmière Solène (abri, niveau 1) peut faire le remède, mais il lui faut une moisissure grise : « Josette tousse à cause d\'un produit de l\'abri. Vous le saviez ? » Le frère Lambert, au bunker, peut aussi le faire.',['BOSOLEN','BOINFIR']),
 ('Va à Bonne-Entente. À deux pas du puits, une trappe en acier descend dans la station 61.',['trappe_bonne_entente']),
 ('Prends la bonne souche, grise et épaisse comme une fourrure, au fond de la galerie. Les autres bacs ne servent à rien. Attention au gaz et aux bêtes.',['souche']),
 ('Rapporte-la à Solène ou à Lambert : tu reçois le remède (450 XP).',['BOSOLEN','BOINFIR']),
 ('Donne-le à Josette : « Buvez ça. C\'est le vrai remède, cette fois. »',['BOJOSET'])],
 [('Josette guérit','260 XP, karma +25')],'Garde une dose si tu veux aussi soigner Lazare ou les malades de Providence.')
q('661','Dire la vérité à Firmin','Iris, quand elle voyage avec toi',[
 ('Iris a écrit les rapports qui ont fait descendre Léo. Quand elle te demande quoi faire : « Je lui dirais la vérité. »',['BOIRIS']),
 ('Amène-la chez Firmin : « Il y a là quelqu\'un qui voudrait te parler. »',['BOFIRMI']),
 ('Reviens le voir plus tard, « Et Iris ? Tu veux bien la revoir ? », puis avec elle : « Iris est là. Elle a apporté les neuf pages. »',['BOFIRMI'])],
 [('Elle avoue','600 XP, karma +20'),('Il lit les neuf pages','750 XP, karma +10'),('« Ne dites rien. Ca vous soulagerait plus que lui. »','230 XP, et la quête s\'arrête là')])
q('654','Les morts d\'Anselme','Anselme, le fossoyeur (Rivets)',[
 ('Anselme perd ses morts : « Je m\'en occupe. Vous avez une piste ? »',['BOANSEL']),
 ('Regarde la brouette, en haut de la rue : il y a une botte et un torchon de cuisine dedans. Retourne le dire à Anselme.',['brouette']),
 ('Les morts finissent en brochettes chez Bertille. Va lui parler, ou dénonce-la.',['BOBERTI','BOANSEL'])],
 [('La dénoncer à Anselme','150 $, 380 XP, karma +10'),
  ('Lui trouver du gecko : demande à Onésime, au Tribut, puis « Le Tribut peut te livrer vingt geckos par mois, contre des clous et une chaise. »','530 XP, karma +25'),
  ('La convaincre de servir du rat (Discours)','450 XP, karma +20'),
  ('« Donne-moi trois cents dollars, et je n\'ai rien vu. »','300 $, 150 XP, karma -30')])
q('653','Blaise, la goule','Simone, sa voisine (Rivets)',[
 ('Simone veut qu\'il parte : « Et vous voulez qu\'il s\'en aille, c\'est ça ? »',['BOSIMON']),
 ('Va parler à Blaise. Si tu connais déjà les goules de Neuf-Cents, tu peux lui dire : « Vos clients sont toujours en vie, à Neuf-Cents. » Il n\'ose pas y aller sans invitation.',['BOBLAIS']),
 ('Demande à Dolorès, la mairesse : « L\'homme qui vous a vendu vos places voudrait venir vivre ici. » Il leur doit soixante sinistres.',['BODOLOR']),
 ('Reviens voir Blaise : « Ils veulent être remboursés. Montrez-moi votre contrat. » Lis le dos.',['BOBLAIS']),
 ('Règle l\'affaire avec Dolorès, puis dis à Blaise : « Neuf-Cents vous attend. Prenez votre valise. »',['BODOLOR','BOBLAIS'])],
 [('« C\'est parce que vous brillez la nuit. », puis à Simone : « A la Fosse, les gens paieraient pour avoir une rue éclairée. »','il devient le lampadaire : 100 $, 380 XP, karma +20'),
  ('« Article 9 : il vous doit sa compagnie, jusqu\'au règlement du dossier. » (si tu as lu son contrat)','300 XP, puis il part : 530 XP, karma +10'),
  ('Payer 300 $, ou « Il a perdu la même porte que vous. Il était le numéro 901. » (Discours)','150 ou 230 XP, puis il part : 530 XP, karma +10'),
  ('« Ils me paient pour vous faire partir. Prenez votre valise. »','100 $, 150 XP, karma -20')])
q('635','Le lit de Clovis','Clovis, sous sa tente (Rivets)',[
 ('Clovis attend qu\'un ouvrier meure pour avoir son lit. Parle-lui.',['BOCLOVI']),
 ('Pour la meilleure place, pose d\'abord un cran de sécurité sur une presse de l\'usine, avec la compétence Réparation.',['presse'])],
 [('« La presse a un cran de sécurité, et Odile embauche. »','230 XP, karma +10'),
  ('« Je pourrais parler de vous à la patronne de l\'usine. » (Discours)','300 XP'),
  ('« J\'ai vu une baraque vide, la dernière à gauche. Installez-vous. »','230 XP'),
  ('« Je connais des lits vides, et là-bas, personne ne crie. » (s\'il faut une recrue au bunker)','450 XP, karma +10 ; règle aussi la recrue de la Confrérie'),
  ('« Attendez. Quelqu\'un finit toujours par crier. »','80 XP')])
q('515','L\'eau de Rosalie','Rosalie, au puits (Rivets)',[
 ('Rosalie vend l\'eau un dollar le seau, parce que la pompe de la rue est en panne.',['BOROSAL']),
 ('Répare la pompe, ou envoie Hubert, de Neuf-Cents : « La pompe des Rivets est en panne, et ils n\'ont plus d\'eau. »',['pompe_rivets','BOHUBER']),
 ('Repasse voir Rosalie le lendemain. La pompe est de nouveau en panne : « C\'est joli, ce que tu as dans les cheveux. »',['BOROSAL']),
 ('Demande-lui d\'où vient sa clé à molette, puis décide.',['BOROSAL','BOBASIL'])],
 [('« Cette clé, ta mère s\'en servait dans l\'autre sens. », puis fais payer le village par Basile (100 $ ou Troc)','elle répare toutes les pompes de la vallée : 600 XP, karma +15'),
  ('Le dire à Gaston, au Dernier Verre','elle tire l\'eau pour tout le monde : 300 XP, karma -5'),
  ('« Une panne par semaine, c\'est crédible. Je veux ma part. »','150 $, 110 XP, karma -15'),
  ('Devenir son associé pour 100 $ avant de réparer, et revenir le lendemain','ta part : 250 $, 150 XP, karma -10'),
  ('« Et l\'usine, elle te laisse vendre l\'eau de la rue ? » (Troc)','Odile prend la moitié : 230 XP')],'Réparer la pompe rapporte déjà 300 XP.')
page('abri-47','L\'Abri 47','On y entre par la trappe, au fond des galeries de Dernier Boulon. Le badge et l\'ascenseur sont expliqués dans la première quête.')
q('685','Le programme Bon Voisin','l\'abri tout entier',[
 ('**Entrer.** Régis, le garde, t\'envoie voir Brandt. Il faut un certificat de Solène (60 $, un vaccin, ou la compétence Docteur), puis une bonne raison ou de l\'argent pour Brandt : tu as le badge du niveau 2. Pour le niveau 3, demande une audience à Auguste. On peut aussi forcer le lecteur de l\'ascenseur (Crochetage, difficile).',['BOACCUE','BOSOLEN','BOBRAND','BOAUGUS']),
 ('**La console** est l\'armoire noire de la salle de Vasseur, au niveau 3, contre le mur de droite. Bruno donne le mot de passe, « motdepasse2 ». On peut aussi forcer l\'accès (Science).',['console','BOBRUNO']),
 ('**Première validation, technique.** Demande à Bruno : « La console demande votre validation technique. » Tiens la vanne (Réparation), paie 150 $, ou donne-lui le joint de Colas.',['BOBRUNO']),
 ('**Deuxième, le code.** Sur la console, tape 231077 : c\'est la date du dernier message du siège, qu\'on lit dans le courrier.',['console']),
 ('**Troisième, la salle d\'écoute vide.** Demande à Paulin : « Il faudrait que la salle d\'écoute se vide dix minutes. » (Discours ou 100 $), ou débranche les casques depuis la console (Discrétion).',['BOPAULI']),
 ('Choisis la fin dans le menu de la console, ou par une autre voie.',['console'])],
 [('Arrêter le programme (trois validations)','900 XP, karma +40'),
  ('**Diffuser la vérité** : trois validations et le bilan d\'Auguste (quête [Les quatre rapports](#les-quatre-rapports))','1880 XP et karma +50, ou 2250 XP et karma +60 si Iris parle'),
  ('**Pacte avec Vasseur** : dis la vérité à Basile, convaincs-le d\'être payé, puis va voir Vasseur : « Dernier Boulon accepte de continuer, à condition d\'être payé. » Auguste, son dossier, la Science ou le Discours la décident','300 $, 1130 XP, karma +60'),
  ('**Devenir son agent** : mens à Basile, puis « Vous n\'auriez pas besoin de quelqu\'un à l\'extérieur ? »','500 $ puis un salaire, 530 XP, karma -50'),
  ('**Le coup de Brandt** : donne-lui le dossier de Vasseur, puis accepte','800 $, une arme, 750 XP, karma -40'),
  ('**Le Protocole 9** (deux premières validations) : tout l\'abri meurt','600 XP, karma -250'),
  ('**Livrer l\'abri à la Confrérie**, ou l\'attaquer avec elle','voir la page du bunker'),
  ('**Voler le Coeur d\'écoute**, demandé par la Confrérie','voir la page du bunker')],
 'Quelle que soit la fin choisie, l\'histoire continue sept jours plus tard. Voir [Le quatrième bouton](#le-quatrième-bouton), mais joue-le avant de le lire.')
q('686','La fiole du docteur Corbin','Docteur Corbin (niveau 3)',[
 ('« Vous n\'auriez pas du travail pour moi ? » Il te donne une fiole de Sérénité-7 à verser dans le puits de Dernier Boulon.',['BOCORBI']),
 ('Le puits est à l\'ouest de la ville. À toi de voir.',['puits_boulon','BOBASIL'])],
 [('La verser, puis revenir voir Corbin','300 $, 230 XP, karma -30'),
  ('La donner à Basile : « On m\'a payé pour verser ça dans ton puits. Ca rend les gens contents de tout. »','230 XP, karma +15'),
  ('Mentir à Corbin (Discours) ; c\'est plus facile si tu as truqué le capteur du puits','300 $, 260 XP, karma +10'),
  ('Lui montrer que son étude ne vaut rien : « Vos deux groupes, le traité et le témoin, boivent au même puits. »','560 XP, karma +20'),
  ('La verser dans le café de Vis-à-Vis','530 XP, karma -30 ; voir les lettres anonymes')])
q('687','Le dossier de Vasseur','Brandt (niveau 1)',[
 ('Brandt veut le dossier de Vasseur : « Ca doit pouvoir s\'arranger. Vous paieriez combien ? »',['BOBRAND']),
 ('Il est dans un placard fermé, au niveau 3. Auguste a la clé : rends-lui le journal de Bonne-Entente, convaincs-le (Discours), ou prends-la dans son tiroir (Vol).',['armoire_vasseur','BOAUGUS']),
 ('Décide à qui le donner. Célestin, à Vis-à-Vis, peut aussi fabriquer un faux pour 100 $ ou 200 $.',['BOBRAND','BOVASSE','BOCELES'])],
 [('À Brandt, le vrai','400 $, 230 XP'),('À Brandt, le faux','400 $, 340 XP, et tu gardes le vrai'),('À Vasseur, contre 600 $','300 XP'),('À Vasseur, gratuitement','380 XP, karma +5'),('S\'en servir pour obtenir le pacte','voir le programme Bon Voisin')])
q('688','Faire sortir Iris','Iris Delmas (niveau 3)',[
 ('Parle avec Iris jusqu\'à ce qu\'elle se confie, puis demande-lui de partir. Elle refuse d\'abord : voir la quête suivante.',['BOIRIS']),
 ('Quand elle accepte, il faut la rayer du registre : Auguste, Brandt ou Vasseur peuvent le faire.',['BOAUGUS','BOBRAND','BOVASSE']),
 ('Retourne la chercher : « Oui, on y va. »',['BOIRIS'])],
 [('Par Auguste, son grand-père : « Votre petite-fille veut sortir, et il suffirait d\'un tampon. »','300 XP, karma +10'),('Par Brandt ou Vasseur','110 XP'),('Elle te rejoint','300 XP, et une compagne')],
 'Si tu détruis l\'abri avant, elle refuse de te suivre.')
q('662','Pourquoi Iris reste','Iris Delmas',[
 ('« Vous n\'avez jamais eu envie de partir d\'ici, et d\'aller les voir en vrai ? » Elle s\'inquiète de l\'usage de ses rapports.',['BOIRIS']),
 ('Demande à Corbin : « Que faites-vous des rapports d\'Iris Delmas ? » La docteure Edmée a un double. Tu reçois la fiche.',['BOCORBI','BOEDMEE']),
 ('Rapporte-la à Iris : « J\'ai vu à quoi servent vos rapports. »',['BOIRIS'])],
 [('« [Lui donner la fiche.] C\'est grâce à votre rapport qu\'ils ont choisi Léo. »','380 XP, karma +10'),('« [Lui donner la fiche.] On s\'est servi de vos rapports. Vous ne pouviez pas savoir. »','260 XP'),('Lui mentir','150 XP, karma -10')])
q('689','Les brochettes de Paulin','Paulin, le cuisinier (niveau 3)',[
 ('Il veut trois iguanes en brochette : « Trois iguanes en brochette, c\'est entendu. »',['BOPAULI']),
 ('On en trouve chez Bertille, aux Rivets, et ailleurs dans le jeu.',['BOBERTI']),
 ('Rapporte-les-lui.',['BOPAULI'])],
 [('« Voilà trois iguanes en brochette. Ils sont encore tièdes. »','200 $, 190 XP'),
  ('« J\'ai de l\'iguane des profondeurs. [Lui vendre des rats de la cave.] » (Discours), ou « [Recoudre trois rats en un seul iguane.] » (Docteur)','200 $, 260 XP'),
  ('Faire livrer Bertille, si elle ne cuisine plus de morts : « Quarante-trois repas, livrés sous l\'usine. Ca t\'intéresse ? »','250 $, 340 XP'),
  ('« Voilà trois brochettes. [Ne pas lui dire qui il y a dedans.] »','200 $, 300 XP, karma -40')])
q('690','Le journal de Bonne-Entente','Auguste, archiviste (niveau 2)',[
 ('Demande-lui : « Un dossier vous a déjà fait douter ? », puis « Je peux aller voir sur place, si vous voulez. »',['BOAUGUS']),
 ('Le journal est chez Moïse, le dernier habitant de Bonne-Entente. Il le donne contre 300 $, une promesse (vraie, si tu as la clé de sa chambre par Vasseur), un appel à ses morts (Discours), ou la nuit, pendant qu\'il lit ses noms (Discrétion). Narcisse, au cimetière, le vend 60 $.',['BOMOISE','BONARCI']),
 ('Rapporte-le à Auguste : « J\'ai trouvé le journal de l\'observateur de Bonne-Entente. »',['BOAUGUS'])],
 [('À Auguste','530 XP, karma +20, et la clé du placard de Vasseur'),('À Vasseur, pour 700 $','230 XP, karma -30')])
q('663','Les quatre rapports','Auguste, après le journal',[
 ('« Et les autres villages, vous savez ce qu\'on leur a fait ? » Il lui manque deux rapports.',['BOAUGUS']),
 ('Celui de Vis-à-Vis est chez Célestin, le facteur.',['BOCELES']),
 ('Celui de Providence est chez Séraphin : 600 $, un bon mensonge (Discours), ou son coffre. Attention, il est piégé : désamorce-le d\'abord (Pièges), puis ouvre-le (Crochetage).',['BOSERAP','coffre_seraphin']),
 ('Rapporte les deux à Auguste : il te donne le **bilan**.',['BOAUGUS'])],
 [('Le lire à la console, à tous les villages','voir le programme Bon Voisin'),('Le vendre à Vasseur, 1500 $','450 XP, karma -40'),('Le rendre à Auguste après la fin du programme','230 XP')],'Le bilan lui-même rapporte 900 XP.')
q('637','La querelle des docteurs','Edmée et Octave (niveau 3)',[
 ('Edmée et Octave ont écrit le même article. Écoute les deux, puis lis leurs brouillons (Science).',['BOEDMEE','BOOCTAV']),
 ('Corbin a eu l\'idée avant eux : « 2219, la gratitude et les dons. D\'où vous est venue cette idée, docteur ? »',['BOCORBI']),
 ('Au bureau des réclamations : « Je cherche une réclamation sur des cadeaux, et des gens qui ne disent pas merci. »',['BORECLA']),
 ('Rapporte la feuille à Edmée : « J\'ai retrouvé l\'auteur de votre idée. Elle avait huit ans. »',['BOEDMEE'])],
 [('« Alors signez-la en premier. Lucie, huit ans. »','450 XP, karma +10'),
  ('« Personne d\'autre ne l\'a lue. Ce serait dommage pour votre carrière. »','200 $, 230 XP, karma -10'),
  ('« J\'ai coupé les caisses, et toujours pas de merci. » (après avoir détourné la Manne de Providence)','380 XP'),
  ('Donner raison à l\'un, à l\'autre ou à personne','150 XP')])
q('93','L\'inspecteur','Auguste (niveau 2)',[
 ('L\'abri attend un inspecteur depuis 2077. Accepte de jouer le rôle.',['BOAUGUS']),
 ('Inspecte Paulin : « Inspection générale. Servez-moi le plat du jour. » Bonne réponse : goûter sans rien montrer. **Un inspecteur ne remercie jamais.**',['BOPAULI']),
 ('Inspecte Bruno. Bonne réponse : « Quatre centimètres. »',['BOBRUNO']),
 ('Inspecte Corbin. Bonne réponse : « Il n\'y a pas de 12-C. »',['BOCORBI']),
 ('Fais ton rapport à Auguste.',['BOAUGUS'])],
 [('« Conforme. Changez vos ampoules. »','l\'abri continue comme avant'),('« Trois postes sont inutiles. Je coche la case. »','trois habitants sont mis dehors'),('« Ecrivez que l\'inspecteur n\'est jamais venu, et que personne ne viendra. »','l\'abri apprend la vérité'),('Deux erreurs','on te reconnaît, la quête est perdue')])
q('96','L\'homme qui compte','Vasseur (niveau 3)',[
 ('« Quelqu\'un vous inquiète, ici ? A part moi. » Elle voudrait qu\'Odilon s\'éteigne.',['BOVASSE']),
 ('Odilon est au niveau 2. Écoute-le avant de choisir.',['BODILON']),
 ('Pour le sauver, préviens-le, puis demande à Solène : « Il me faut un certificat de décès pour Odilon. Il va très bien. »',['BOSOLEN','BODILON']),
 ('Un mort ne passe pas la grande porte tout seul. Arrange-toi avec Régis : « J\'ai un mort à sortir. Il est dans un sac. » (Docteur, Discours ou 200 $)',['BOACCUE'])],
 [('Le faire partir avec un faux certificat','750 XP, karma +20'),('Lui conseiller de tout déclarer appliqué','980 XP, karma +15'),('Le tuer discrètement (Réparation ou Docteur), puis toucher la prime','800 $, 1050 XP, karma -50'),('Après l\'avoir sauvé, faire croire à sa mort (Discours, très difficile)','800 $, 600 XP')])
q('98','La peinture grise','Bruno (niveau 3)',[
 ('« Il vous manque quelque chose, ici ? » Il n\'a plus de peinture grise.',['BOBRUNO']),
 ('De la poudre grise dort dans les fûts de la station 61, sous Bonne-Entente. Firmin, lui, vend du pigment jaune, 150 $.',['futs','BOFIRMI']),
 ('Rapporte ce que tu as trouvé à Bruno.',['BOBRUNO'])],
 [('La poudre grise','200 $, 680 XP, karma -5'),('Le jaune','100 $, 830 XP, karma +5'),('Refaire le joint pour ne plus jamais repeindre (Réparation, très difficile)','1050 XP, karma +10')])

q('90','Le quatrième bouton','une enveloppe noire, sept jours après la fin du programme',[
 ('**Attention, énorme révélation : joue cette quête avant de lire la suite.** Dans l\'ascenseur de l\'Abri 47 : « [Le quatrième bouton. Il n\'était pas là hier.] », puis « [Appuyer.] »',['ascenseur']),
 ('**Niveau 4.** Le chef de dortoir, la goule qui brille, a la clé. Elle dort dans la chambre du coin, tout au fond à gauche.',['BOCHEFD']),
 ('**Niveau 5.** Au bout du couloir, derrière la vitre brisée, un seul pupitre est allumé. Reprends « Le dernier. Il porte ton nom. » Une mauvaise réponse blesse et bloque jusqu\'au lendemain.',['pupitre']),
 ('**Niveau 6.** Lis le terminal de la salle de pause : il donne le nom de l\'absent. Va ensuite dans la salle vitrée et vote au nom de Paul Vernier : « Contre. » On peut aussi se battre.',['terminal_pause','BOSERVI']),
 ('**Niveau 7.** Le faux Basile a la clé à la ceinture. Parle-lui, et choisis « [Ne pas répondre.] » Si tu réponds, tout l\'étage attaque.',['BOFIGBA']),
 ('**Niveau 8.** Dans la salle de lecture, le Directeur. Arrête d\'abord les trois pompes, sinon il se soigne. Quatre tourelles se lèvent avec lui : le terminal contre le mur, juste avant son bureau, les arrête ou les retourne contre lui (Sciences, ou la signature de l\'archiviste). Il y a une façon de le vaincre avec des mots : pose-lui la question que personne ne lui a jamais posée.',['BODESTI','pompes','terminal_tourelles']),
 ('Assieds-toi devant l\'écran, derrière lui, et choisis le sort des quatre villages. « [Demander à l\'écran quels villages te croiraient.] » t\'aide à décider.',['valves'])],
 [('**Le micro** : chaque village se sauve s\'il t\'aime assez','réputation 15 à Dernier Boulon, 5 à Bonne-Entente, 5 chez les Pairs et chez les Impairs, 10 à Providence ; 3750 XP'),
  ('**T\'asseoir** : les quatre sont sauvés','« Comment allez-vous ? » : karma +30 ; « Continuez. » : 2000 $, karma -40 ; 3000 XP'),
  ('**Appeler celui qui tient l\'abri**','les quatre sont sauvés ; impossible après le Protocole 9 ; 2630 XP'),
  ('**Sacrifier un village**','les trois autres vivent ; karma -20 à -50 ; 2250 XP')],'À chaque refus de la cabine, tu peux forcer son panneau en Réparation ou en Science. C\'est difficile. Chaque village épargné gagne 60 de réputation, sauf avec « Continuez. » : à partir de 50, on t\'y accueille à bras ouverts.')
q('447','Classeur 9','un robot (devient un compagnon)',[
 ('Il est au niveau 5. Sa chenille est coincée dans un tiroir. Dégage-la (Réparation, plus facile avec des outils) ou relance son programme (Science).',['BOCLASS']),
 ('Propose-lui de partir : il attend sa relève. Auguste peut signer l\'ordre : « Sous cet abri, un robot attend qu\'un archiviste signe sa relève. »',['BOAUGUS']),
 ('Donne-lui l\'ordre : « J\'ai votre ordre de relève. Il est signé par un archiviste. »',['BOCLASS'])],
 [('Avec l\'ordre d\'Auguste','680 XP, karma +10'),('Lui dire que le siège ne répondra plus, après avoir vaincu le Directeur','530 XP'),('Imiter un directeur (Discours, très difficile)','680 XP, karma -5'),('Vider sa mémoire (Science)','530 XP, karma -10'),('Il te suit','380 XP')])

page('vis-a-vis','Vis-à-Vis et le Zéro','Deux moitiés de village de chaque côté d\'une route : les Pairs et les Impairs. Le Zéro est le quartier d\'à côté, à droite de la carte.')
q('666','Les lettres anonymes','Hortense ou Célestin',[
 ('Hortense serre un papier dans la main : « C\'est quoi, ce papier que vous serrez dans la main ? »',['BOHORTE']),
 ('Écoute les bruits : Firmin, à Dernier Boulon (« Qui est-ce qui t\'achète de l\'encre, à Vis-à-Vis ? ») ; Achille (« Vous aussi, vous recevez des lettres ? ») ; Perpétue, au puits, à propos des suspects.',['BOFIRMI','BOACHIL','BOPERPE']),
 ('Les bruits ne suffisent pas à Hortense. Un brouillon dort dans la vieille sacoche du facteur, fermée à clé, devant chez lui (Crochetage).',['sacoche']),
 ('Accuse Célestin, le facteur, ou dénonce-le à Hortense. Sans brouillon, Célestin peut encore avouer (Discours ou Science).',['BOCELES','BOHORTE'])],
 [('« Célestin, le facteur. J\'ai de quoi le prouver. »','530 XP'),('Obtenir ses aveux','150 XP, et un faussaire bien utile'),('Réconcilier tout le monde contre Providence, chez Achille','900 XP, karma +10'),('Se taire contre 200 $','190 XP, karma -15'),('Verser la fiole de Corbin dans le café du jeudi','530 XP, karma -30')])
q('652','La séparation de Zoé et Zéphyrin','Zoé (le Zéro)',[
 ('« Je peux passer chez Hortense et chez Achille, si vous voulez. »',['BOZOE']),
 ('Hortense paie 150 $ : « Zoé quitte son Impair, et elle a besoin d\'argent. »',['BOHORTE']),
 ('Achille aussi : « Zéphyrin quitte sa Paire, et il a besoin d\'argent. »',['BOACHIL','BOZEPH']),
 ('Retourne voir Zoé.',['BOZOE'])],
 [('« Voilà la récolte : deux cents pour vous, cent pour moi. »','380 XP, karma +10, et 100 $ pour toi'),('Tout garder','300 $, 150 XP, karma -15')])
q('651','Les deux prisonniers de Malor','Malor, esclavagiste (le Zéro)',[
 ('Malor garde Odette et Denis dans une cage. Parle-lui du prix.',['BOMALOR','BOODETT','BODENIS']),
 ('Hortense et Achille peuvent payer 300 $ et 301 $ si tu leur en parles.',['BOHORTE','BOACHIL']),
 ('Libère-les.',['BOMALOR'])],
 [('« Leurs voisins les rachètent, et ils s\'excusent. [601 $] »','680 XP, karma +35'),('« Je prends les deux. Ouvre la cage. [601 $] » (400 $ si tu es esclavagiste)','530 XP, karma +30'),('Voler la clé, dévisser la charnière (Pièges), monter son associé contre lui ou lui faire peur (Discours)','530 XP, karma +15 à +30'),('Le combattre','possible, mais dangereux')])
q('634','La quatrième botte','Anicet ou Léonie',[
 ('Trois frères, côté impair, ont trois bottes. La veuve Léonie, en face, a la quatrième sur sa table.',['BOANICE','BOLEONI']),
 ('Obtiens la botte : 80 $, Vol (facile), ou arrange-les entre eux.',['BOLEONI']),
 ('Pour contenter tout le monde, demande une cinquième botte à Anselme, aux Rivets.',['BOANSEL']),
 ('Retourne voir Anicet.',['BOANICE'])],
 [('Cinq bottes : « J\'ai la botte de la veuve, et une autre que m\'a donnée le fossoyeur. Ca vous en fait cinq. »','530 XP, karma +15'),('Leur donner la quatrième','300 XP'),('Convaincre la veuve de les accueillir (Discours)','300 XP'),('Leur vendre 60 $','150 XP')])
q('514','On est sept','Gédéon (le Zéro)',[
 ('« Vis-à-Vis » n\'aime pas les chiffres impairs. Aide Gédéon à ne plus être sept : fais compter le chien, ou inscris-toi.',['BOGEDEO']),
 ('**Reviens deux jours plus tard** : Casimir est là, avec une corde et deux hommes.',['BOCASIM'])],
 [('« Votre filleul Zéphyrin vous invite à rester dîner. » (si tu en as parlé à Zéphyrin)','680 XP, karma +25'),('Tirer la corde (Corps à corps)','600 XP, karma +15'),('Le retourner (Discours) ou couper la corde (Vol)','530 XP, karma +15'),('Demander l\'avis du chien','380 XP, karma +10'),('Payer 150 $','300 XP, karma +10'),('Livrer deux habitants','300 $, karma -40')])

page('providence','Providence et les Pas-Encore','Un village riche qui reçoit tout, et, sur la colline, ceux qui attendent d\'y entrer.')
q('669','La Manne','Dame Félicité',[
 ('« Mais qui vous donne toutes ces belles choses ? »',['BOFELIC']),
 ('Séraphin, au magasin, a du cuivre au poinçon de Dernier Boulon.',['BOSERAP']),
 ('La Manne est une grosse armoire, dans la rue. Lis son registre, puis règle l\'aiguille.',['manne'])],
 [('« [Régler l\'aiguille sur Dernier Boulon.] »','600 XP, karma +15'),('« [Régler l\'aiguille sur Vis-à-Vis.] »','600 XP'),('« [Arracher le cadran.] »','380 XP')],'Deux jours plus tard, Providence n\'a plus de caisses : fais ses autres quêtes avant.')
q('668','Les malades','Lazare, au bord de Providence',[
 ('Lazare tousse, et on l\'a chassé.',['BOLAZAR']),
 ('Il faut un remède : voir la toux de Josette. Félicité est malade aussi : « Mais vous toussez, vous aussi. »',['BOSOLEN','BOFELIC'])],
 [('Le donner à Félicité si elle reprend Lazare (Discours ou Docteur)','530 XP, karma +25'),('Trouver une place à Lazare chez Zoé, au Zéro','450 XP, karma +25'),('Soigner Lazare','300 XP, karma +25'),('Vendre le remède à Félicité, 600 $','230 XP, karma -5')])
q('727','Le bouton du maire','Fulgence, le maire',[
 ('Il lui manque un bouton, la veille du vote.',['BOMAIRE']),
 ('Achille, à Vis-à-Vis, a le même sur sa veste. Lazare connaît un secret sur ce costume. Félicité peut faire élire le costume tout seul.',['BOACHIL','BOLAZAR','BOFELIC'])],
 [('« Je vous ai trouvé un bouton en cuivre, d\'avant-guerre. »','530 XP, karma +5'),('« Lazare m\'a parlé de la caisse, et du trou sous la poche. »','400 $, 380 XP, karma -10'),('« Dame Félicité est d\'accord pour élire le costume, sans vous. »','260 XP, karma +5'),('« Dites donc que ce bouton, vous l\'avez donné à un pauvre. » (Discours)','260 XP')])
q('378','Devenir quelqu\'un','Dame Félicité',[
 ('« Comment devient-on quelqu\'un, à Providence ? » Il faut réunir trois offrandes de 60 $ : Séraphin, le maire et Honorine.',['BOFELIC','BOSERAP','BOMAIRE','BOHONOR']),
 ('Rapporte-les : « Voilà les trois offrandes. Le compte y est. »',['BOFELIC']),
 ('Le dimanche, fais la lecture. Règles : ne jamais remercier le Ciel, ne pas parler des pauvres, **finir par « nous »** : « Dimanche, les caisses étaient à l\'heure. Nous aussi. », et à la fin « "Et si tout cela était parfait, c\'est que nous étions là." »',['BOFELIC']),
 ('On t\'offre la chaise d\'Evariste.',['BOFELIC'])],
 [('T\'asseoir','900 XP, trois super stimpaks, karma -20 ; Evariste finit dans la file'),('Refuser','750 XP, karma +20'),('« Et si on ajoutait une treizième chaise ? » (8 en Charisme)','980 XP, karma +15')],
 'Offrandes : 450 XP. Lecture : 900 XP.')
q('94','Des pillards très polis','Fulgence, le maire',[
 ('« Je m\'occupe de la défense. »',['BOMAIRE']),
 ('Prépare-toi : poser des pièges (Pièges), former les policiers (Discours), prendre la cloche (si tu as fait la lecture). Chaque préparation enlève deux attaquants.',['BOMAIRE','BOPOLIC']),
 ('« Providence est prête. On attend qui vous savez. » Sors, et repousse l\'attaque.',['BOMAIRE'])],
 [('Victoire','500 $, 680 XP, karma +10, plus 230 à 300 XP par préparation'),('Leur envoyer 400 $','380 XP')])
q('95','La caisse de sucre','Honorine',[
 ('Une fois que tu connais la Manne : « Vous surveillez les caisses, vous aussi ? »',['BOHONOR']),
 ('Interroge Barnabé (aux Pas-Encore), Séraphin et le brigadier Hilaire : « Vous avez quelque chose de blanc, sur vos bottes. »',['BOBARNA','BOSERAP','BOHILAI']),
 ('Donne un nom à Honorine.',['BOHONOR'])],
 [('Hilaire, avec deux indices (le vrai coupable)','1050 XP, karma +15'),('Accepter l\'argent d\'Hilaire : « J\'aime beaucoup les fleurs. »','450 $, 380 XP, karma -20'),('Séraphin','80 XP, karma -5'),('Barnabé, qui n\'a rien fait','80 XP, karma -25')])
q('650','La Réserve qui n\'ouvre jamais','Agathe, numéro 4 (Pas-Encore)',[
 ('« Et personne n\'a jamais essayé la poignée ? »',['BOAGATH']),
 ('« [Aller tourner la poignée devant elle.] » La porte n\'est pas fermée.',['BOAGATH']),
 ('Choisis ce que tu en fais, avec Agathe ou Dame Charité.',['BOAGATH','BOCHARI'])],
 [('Charité ouvre elle-même : « Faites-le. Et enlevez aussi l\'autre gant. »','530 XP, karma +25'),('Le crier à toute la file','300 XP, karma +15'),('Se taire contre 60 $','150 XP, karma -5')],'La découverte rapporte déjà 230 XP.')
q('649','Un pauvre trop propre','Dame Charité (Pas-Encore)',[
 ('« Je vais voir ce que je peux salir. »',['BOCHARI']),
 ('Parle à Barnabé.',['BOBARNA'])],
 [('« Faites-les payer. Dix dollars la visite. »','150 $, 380 XP, karma +5'),('« Partez d\'ici. A l\'usine de Dernier Boulon, on se salit, mais on est payé. »','300 XP, karma +15'),('« C\'est ça, ou elles ne donneront plus rien. Voilà de la boue. »','150 $, 150 XP, karma -15')])
q('297','Le numéro 3','Placide, numéro 2 (Pas-Encore)',[
 ('Le numéro 3 de la file est mort debout. Personne ne veut le dire.',['BOPLACI','BODEBOU']),
 ('Anselme, le fossoyeur des Rivets, peut venir le chercher : parle-lui du mort debout.',['BOANSEL']),
 ('Reviens voir Placide.',['BOPLACI'])],
 [('« Quelqu\'un de la famille est venu chercher le numéro 3. »','450 XP, karma +20'),('« [L\'emmener cette nuit, sans que personne le voie.] » (Discrétion)','300 XP'),('« Un mort, ça se déclare. Je vais prévenir Dame Charité. »','150 XP'),('« Laissez-le où il est. Il attend mieux que vous tous. »','80 XP')])

page('peage','Le Péage','Les Imprévus, des pillards sous contrat, tiennent la route et donnent des reçus. La console de l\'abri, ou une rencontre, révèle l\'endroit.')
q('665','Trois mois de salaire','La capitaine Prudence',[
 ('« Et l\'abri, il vous paie bien ? » On leur doit 900 $.',['BOPRUDE']),
 ('Réclame l\'argent à Brandt ou à Vasseur, dans l\'abri. Carmin, au Relais, peut aussi racheter la dette.',['BOBRAND','BOVASSE','BOCARMI']),
 ('Quatre Imprévus t\'attendent sur la route du Péage, et ils veulent tout. Demande-leur un reçu à leurs noms (Troc), rappelle-leur que la capitaine compte les absents (Discours), ou bats-toi.',['BOIMPAT']),
 ('Rapporte-le : « Voilà les neuf cents dollars qu\'on vous devait. »',['BOPRUDE'])],
 [('Leur donner les 900 $','530 XP, karma +10'),('Tout garder : « L\'abri refuse de payer. [Garder l\'argent.] »','900 $, 150 XP, karma -10'),('Laisser Brandt les payer en bouteilles de Sérénité-7','380 XP, karma -10')])
q('648','La première attaque de Colin','Colin, apprenti pillard',[
 ('Colin essaie de te détrousser : « [Lever les mains et lui donner 10 $.] », ou vole-lui son pistolet (Vol, facile).',['BOCOLIN']),
 ('Demande-lui : « Alors, tu es un vrai pillard, maintenant ? » Il lui faut un vrai butin et un reçu signé.',['BOCOLIN']),
 ('Dans la file, Ursule est pressée d\'être pillée : « Il y a un jeune pillard, là-bas, qui n\'a pas de client. Il ne fait pas la pause. »',['BOURSUL']),
 ('Retourne voir Colin. Il a regardé dans le sac.',['BOCOLIN'])],
 [('« Redding, c\'est tout droit. Tu voulais t\'occuper de brahmines : elle en a une. »','il part pour de bon : 380 XP, karma +20'),
  ('« Prends ces deux stimpaks pour la capitaine, et moi, je fais porter le sac. »','300 XP, karma +15'),
  ('« Un pillard ne lit pas le courrier. Donne-le à la capitaine. »','40 $, 150 XP, karma -25'),
  ('Signer toi-même le reçu, pour 50 $','110 XP, karma +5'),
  ('« Tu sais que la Confrérie recrute ? Elle fournit l\'armure. » (si Hautmont cherche une recrue)','300 XP ; règle aussi la recrue')])
q('639','L\'homme au poteau','Fulbert, attaché au poteau',[
 ('Fulbert a eu trois rappels. **Il est exécuté au bout de quelques jours** : ne traîne pas.',['BOPOTEA']),
 ('Négocie avec Prudence, ou coupe la corde.',['BOPRUDE'])],
 [('Lui trouver un patron : demande à Firmin, puis « Il a un patron, maintenant. Voilà son avance. [150 $] »','450 XP, karma +25'),('« [Couper la corde pendant qu\'ils comptent la file.] » (Discrétion, difficile), ou « [Glisser un pétard sous la barrière, et attendre qu\'ils courent.] » (Pièges)','450 XP, karma +15'),('Payer 150 $','300 XP, karma +20'),('Prouver l\'erreur de nom (Discours) : un autre prend sa place','380 XP, karma -10'),('Regarder','110 XP, karma -30')])
q('351','Les trois signatures','Sidonie (devient une compagne)',[
 ('« Donnez-moi ces reçus. Je les ferai signer. »',['BOSIDON']),
 ('**Léonie**, à Vis-à-Vis : rapporte-lui l\'autre botte de son mari, que Sidonie garde, ou convaincs-la.',['BOLEONI']),
 ('**Anselme**, aux Rivets : retrouve le nom de l\'homme à l\'harmonica, Fernand, ou examine le corps (Docteur).',['BOANSEL']),
 ('**Ginette**, à Neuf-Cents : bois le verre de Gustave (7 en Endurance), va chercher Monsieur Pradel, ou convaincs-la.',['BOGINET','BOPRADE']),
 ('Rends les reçus, puis règle son départ avec Prudence : 300 $, du Troc, ou l\'argent des salaires.',['BOSIDON','BOPRUDE'])],
 [('Trois vraies signatures','680 XP, karma +10'),('Trois fausses, par Célestin, 150 $ (puis un mensonge, Discours)','230 XP, karma -10'),('Elle te suit','380 XP')])

page('bunker','Le bunker de la Confrérie et le Tribut','Le Tribut est le village en surface. Le bunker est en dessous. La patrouille en armure, au nord de Dernier Boulon, en indique la place.')
q('376','Entrer dans le bunker','Gontran, devant la porte',[
 ('« Qu\'est-ce qu\'ils vous ont pris, ces pillards ? » Trois lieux apparaissent sur ta carte du monde.',['BOINITI']),
 ('**La station Sans-Plomb** : tue tout le monde, puis prends le calculateur de tir dans le coffre.',['coffre_poste1']),
 ('**La Casse** : le régulateur de froid.',['coffre_poste2']),
 ('**La Ferme morte** : l\'émetteur.',['coffre_poste3']),
 ('Rends les trois à Gontran.',['BOINITI'])],
 [('Les trois objets','300 $, 750 XP et un cadeau pour chacun, puis 1130 XP'),
  ('**L\'autre voie**, l\'ancienne épreuve : le coffre de la dernière maison de Bonne-Entente (code **61**, le nombre de tombes), puis Ginette, à Neuf-Cents, puis les candidats recalés devant la porte','450 + 900 + 600 XP')],
 'Le dernier survivant de chaque poste porte la clé du coffre. Tuer Carmin compte pour un des trois.')
q('672','La Confrérie cherche un abri','Le paladin Durance',[
 ('Durance est avec sa patrouille, puis au bunker. Il ne traite, une fois le Conseil au courant, qu\'avec quelqu\'un d\'accrédité.',['BOPALAD']),
 ('Pour voler le Coeur d\'écoute à la console de l\'abri : Pièges ou Réparation, ou une coupure de courant achetée à Gaspard.',['console','BOGASPA']),
 ('**L\'assaut se prépare.** Une fois l\'adresse donnée, Durance veut trois choses. Un : que les Coupe-Route ne soient plus sur la route du sud (tue Carmin, ou envoie-le au Péage).',['BOCARMI']),
 ('Deux : l\'heure des rondes. Odilon les compte ; Gaspard prend des paris dessus, 100 $.',['BODILON','BOGASPA']),
 ('Trois : la grande porte. Programme-la sur son terminal (Science), ou parle de courant d\'air à Régis.',['terminal_porte','BOACCUE']),
 ('**Ou trahis-le.** Préviens le dirigeant du moment, Vasseur ou Brandt. Il te faut un verrou, avec Bruno, et un ordre absurde, tamponné par Auguste. Puis invite Durance.',['BOVASSE','BOBRUNO','BOAUGUS'])],
 [('Lui donner l\'adresse de l\'abri','1000 $, une arme, 750 XP, karma -30'),('« J\'ai mieux que l\'adresse : voici leur Coeur d\'écoute. »','1200 $, 900 XP, karma -10'),('L\'envoyer creuser à Bonne-Entente (Discours ou Réparation)','530 XP, karma +10'),('« J\'ai mieux : une caisse Vault-Tec, encore sous scellés. »','500 $, 750 XP, karma +20'),('Le livrer à Vasseur ou à Brandt','1000 $, une arme, 900 XP, karma -20, puis 1200 $'),('Apporter le vote du Conseil : on n\'enfonce plus les portes','900 XP, karma +25'),('Prendre l\'abri d\'assaut, une fois tout préparé','1500 $, une armure, karma -100')])
q('375','Les Portes et les Fenêtres','L\'Ancien Hautmont (niveau 2)',[
 ('Durance t\'envoie te faire accréditer. Il faut quatre voix, ou trois dont celle d\'Aldric.',['BOANCIE']),
 ('**Berthe** : règle la brahmine manquante, ou 300 $, ou Troc.',['BOARMUR']),
 ('**Guibert** : bats sa meilleure recrue, ou repousse l\'attaque du Tribut.',['BOINSTR']),
 ('**Mélisande** : rends la relique 213, ou Science.',['BOMELIS']),
 ('**Ysolde** : répare quelque chose devant elle, ou la pompe du village.',['BOYSOLD']),
 ('**Aldric** : rapporte les mots de Josse, un ordre de Durance, ou Discours (très difficile).',['BOPATRO','BOBRULE']),
 ('Retourne voir Hautmont, puis décide de l\'avenir du bunker.',['BOANCIE'])],
 [('Être élu','680 XP'),('Une fausse lettre d\'Auguste','380 XP, karma -10'),('**Les Fenêtres** : ouvrir (avec Ysolde ou Mélisande)','1130 XP, karma +30'),('**Les Portes** : fermer (avec Aldric ou Berthe)','600 $, 900 XP, karma -25')])
q('645','La relique 213','Scribe Mélisande (niveau 2)',[
 ('« J\'ouvrirai l\'oeil. Et le nez. » C\'est un grille-pain.',['BOMELIS']),
 ('Colas, au niveau 1, sent le pain grillé. Hubert, à Neuf-Cents, peut en donner un autre.',['BOCOLAS','BOHUBER'])],
 [('Le rendre à Mélisande','250 $, 380 XP'),('« Gardez-le. Mais pensez à ouvrir une fenêtre. »','380 XP, karma +10')])
q('644','Une recrue','L\'Ancien Hautmont',[
 ('« Vous n\'êtes plus très nombreux, dans ce bunker. »',['BOANCIE']),
 ('Recrute Colin, au Péage, ou Clovis, aux Rivets.',['BOCOLIN','BOCLOVI']),
 ('Reviens voir Hautmont, puis repasse le lendemain : le lit est vide.',['BOANCIE']),
 ('Gontran, à la porte, l\'a entendu sortir : « La nouvelle recrue est sortie, cette nuit. Tu l\'as vue ? »',['BOINITI']),
 ('Chez Léonard, au Tribut : « Il y a un jeune homme du bunker, chez vous. »',['BOLEONA']),
 ('Donne ta réponse à Hautmont : « J\'ai retrouvé votre recrue. »',['BOANCIE'])],
 [('Faire écrire Léonard : « Ecrivez-leur. Demandez-le. », puis « Lisez ceci. C\'est le village qui le demande, et c\'est signé. »','officier de liaison : 380 XP, karma +15'),
  ('« Il n\'est pas parti. Il est en mission auprès du village. » (Discours, difficile)','la même chose, sans la lettre'),
  ('« Il a eu peur. Il rentrera ce soir, si personne ne lui pose de questions. »','230 XP, karma -5')],'Dans tous les cas, le Conseil paie ensuite : 300 $, des munitions, 450 XP.')
q('638','Le coup de soleil','Frère Lambert (niveau 1)',[
 ('Josse a le dos brûlé. « Qui vous a brûlé comme ça ? »',['BOINFIR','BOBRULE'])],
 [('Le soigner (60 % en Docteur)','530 XP, karma +15'),('Le baume de Solène, à l\'infirmerie de l\'abri','530 XP, karma +15'),('Donner un super stimpak','380 XP, karma +15'),('Faire revoter le Conseil : « [Te glisser derrière le fauteuil de Taillefer et parler à sa place.] » (Discrétion)','600 XP, karma +15'),('Vendre l\'histoire à Vasseur','600 $, 300 XP, karma -10')])
q('171','La patrouille disparue','L\'Ancien Hautmont, ou le frère Anselin lui-même',[
 ('« Tout le monde est rentré, chez vous ? » Trois frères sont descendus sous Bonne-Entente.',['BOANCIE']),
 ('Descends dans la station 61, par la trappe de Bonne-Entente. Anselin, le dernier, est au fond de la galerie.',['trappe_bonne_entente','BOFREAN']),
 ('Examine son col (Docteur) : il est contaminé. Un remède le soigne. Conduis-le ensuite **jusqu\'à l\'échelle**.',['BOFREAN','echelle_station']),
 ('Annonce la nouvelle à Hautmont.',['BOANCIE'])],
 [('Le ramener','500 $, deux super stimpaks, 680 XP, karma +10 ; +530 XP si tu l\'as soigné'),('Le laisser là','380 XP, karma -5, puis 200 $ et 380 XP')],'Le ramener sans le soigner a des suites, quelques jours plus tard.')
q('239','La relique 214','Scribe Mélisande',[
 ('« Il y a une voix qui vient de vos étagères. »',['BOMELIS']),
 ('Réponds à la machine : « Le savoir. », puis « Douze. », puis « Oui. Tous les vingt-huit. Le 23 octobre. »',['relique']),
 ('Parle de son sort à Mélisande.',['BOMELIS'])],
 [('L\'envoyer faire l\'école à Vis-à-Vis (Discours, Crochetage la nuit, ou si le bunker est ouvert)','900 XP, karma +10'),('« Et si les élèves venaient ici, la nuit ? »','680 XP')],'Une mauvaise réponse et tu vas au coin jusqu\'au lendemain. Le bon examen rapporte 750 XP.')
q('495','La brahmine manquante','Onésime, doyen du Tribut',[
 ('« Vous avez l\'air soucieux. C\'est le prochain tribut qui vous inquiète ? »',['BOONESI']),
 ('Ramène une brahmine du Péage, ou trouve dix peaux de gecko.',['BOONESI'])],
 [('Ramener la brahmine','680 XP, karma +10'),('Dix peaux de gecko','380 XP, karma +10'),('Convaincre Berthe d\'en inscrire une fausse (Troc)','230 XP')])

page('relais','Le Relais des Coupe-Route','Loin au sud-est. Onésime, au Tribut, l\'indique.')
q('694','Les caravanes bloquées','Onésime, puis Carmin',[
 ('« Et la Confrérie, elle n\'a pas de quoi se nourrir toute seule ? » Onésime parle des Coupe-Route.',['BOONESI']),
 ('Va au Relais et parle à Carmin.',['BOCARMI']),
 ('**Pour faire tomber le bunker**, vois la fiche suivante.',['BOCARMI']),
 ('Reviens voir Onésime. **Si tu as tué Carmin, ses hommes attaquent le Tribut** : reste te battre.',['BOONESI'])],
 [('Tuer Carmin et repousser la vengeance','300 $, 450 XP, karma +15'),('L\'envoyer piller le Péage : « Au nord, des pillards tiennent un péage, et donnent des reçus. » (Troc)','380 + 380 XP, 150 $')])
q('chute','La chute du bunker','Carmin, au Relais',[
 ('Carmin veut une preuve : deux super-armures, ou le poste avancé vidé. Puis un poison sans odeur : Corbin le fabrique en une nuit, avec trois queues de radscorpion (un très bon Docteur s\'en passe).',['BOCARMI','BOCORBI']),
 ('Onésime accepte la bête : 200 $, un service rendu, ou un jet (Discours, Docteur).',['BOONESI']),
 ('**Lambert goûte la viande avant les autres.** Convaincs-le (Docteur ou Discours, difficiles), ou fais écrire un certificat par Célestin (200 $, ou Discours). C\'est aussi le moment de tout avouer.',['BOINFIR','BOCELES']),
 ('Trois jours plus tard, la moitié du bunker est morte. **Guibert** cherche le coupable : Discours, Docteur, le certificat de Lambert, ou une fausse accusation.',['BOINSTR']),
 ('Trois sabotages, au choix, avant de revenir voir Carmin. **Les tourelles**, avec Gontran (Pièges, ou Discours). **L\'armurerie** : bouche ses serrures (Crochetage, Pièges ou Réparation sur la porte). **La radio**, au dernier niveau (Réparation ou Sciences). Un jet raté se retente le lendemain.',['BOINITI']),
 ('« C\'est le moment. » Six hommes de Carmin t\'attendent devant le bunker. Nettoie les trois niveaux.',['BOCARMI']),
 ('Décide du sort de Hautmont.',['BOANCIE']),
 ('Carmin veut tout garder : Troc, les trois sabotages, ou Hautmont livré te rendent ta part.',['BOCARMI'])],
 [('Pour toi','environ 4500 XP, 700 $ et une arme ; karma -40 au moins'),('Pour l\'Abri 47','la même chose, et 600 $ de Brandt'),('Ne rien demander à Carmin','1130 XP, karma +10'),('**Tout dire à Lambert**','900 XP, karma +60 ; la Confrérie te remercie, Carmin beaucoup moins')],
 'Sans la radio coupée, quatre paladins des Collines Perdues arrivent dans ton dos. Sans l\'armurerie bouchée, les survivants gardent leurs grosses armes.')
q('97','La troisième colonne','Carmin',[
 ('« Vos deux colonnes, elles tombent toujours juste ? » Il veut l\'itinéraire de Théobald.',['BOCARMI']),
 ('Théobald est au Tribut. Vole-lui la feuille (Vol, difficile), ou préviens-le : « Carmin m\'a envoyé vous la prendre. »',['BOTHEOB']),
 ('Rapporte une feuille à Carmin.',['BOCARMI'])],
 [('La fausse feuille : un piège pour les pillards','600 $, 1050 XP, karma +15'),('La vraie : Théobald meurt','600 $, 530 XP, karma -25')])
q('91','Rémi, page neuf','Théobald (Tribut)',[
 ('« Pourquoi deux assiettes ? » Son fils est prisonnier au Relais. Tu as quatre jours.',['BOTHEOB']),
 ('Rémi est dans le camp des Coupe-Route.',['BOREMIL']),
 ('Paie Carmin, ou fais évader Rémi la nuit, entre 21 h et 5 h.',['BOCARMI','BOREMIL'])],
 [('« Ton père m\'envoie. Suis-moi, et ne chante pas. » (Discrétion, la nuit)','980 XP, karma +15'),('Payer 600 $, ou 300 $ si tu tombes juste dans ses comptes (528)','680 XP, karma +15'),('Garder l\'argent du père','karma -15')])

page('neuf-cents','Neuf-Cents','La ville des goules. La pétition de Basile l\'indique, entre autres.')
q('643','La pétition','Basile',[
 ('« C\'est quoi, cette feuille couverte de croix ? », puis « Donne, je vais la leur porter. »',['BOBASIL']),
 ('Lis-la à Dolorès, la mairesse.',['BODOLOR']),
 ('Un « comité de soutien » t\'a suivi, avec des outils. Dis-leur qui répare leur pompe, si tu le sais, ou essaie le Docteur, le Discours, ou le combat. Si tu les laisses passer, des goules meurent.',['BOCOMIT']),
 ('Reviens voir Basile.',['BOBASIL'])],
 [('Pousser Hubert à la grève des pompes : « Toute la vallée est en train de signer pour vous chasser. »','230 + 680 XP, karma +20'),('Rapporter la réponse des goules','150 + 450 XP, karma +15'),('Prendre 200 $ et mentir à Basile','230 XP, karma -20')])
q('642','Qui répare la pompe ?','Hubert, réparateur',[
 ('« Et si quelqu\'un leur disait la vérité ? »',['BOHUBER']),
 ('Dis-le à Firmin : « Ce n\'est pas un cousin. C\'est une goule : Hubert, de Neuf-Cents. »',['BOFIRMI']),
 ('Reviens voir Hubert.',['BOHUBER'])],[('La vérité est dite','100 $, une boîte à outils, 530 XP, karma +10')])
q('641','La dame au chapeau vert','Monsieur Quarante-Quatre',[
 ('Il voudrait savoir si la dame du numéro 43 s\'est souvenue de lui.',['BOTICKE']),
 ('Demande à Vasseur, dans l\'abri : « En 2077, une Vasseur est entrée ici avec un chapeau vert. », ou à Blaise, aux Rivets.',['BOVASSE','BOBLAIS']),
 ('Rapporte la réponse.',['BOTICKE'])],
 [('La lettre, le chapeau gardé, ou un mensonge doux','300 XP, karma +15'),('La vérité de Vasseur','300 XP')])
q('640','Quarante-trois lits','Dolorès, la mairesse',[
 ('« Et si de la place se libérait, dans cet abri ? »',['BODOLOR']),
 ('**Moïse**, à Bonne-Entente, a soixante et un lits vides. **Vasseur** peut aussi reconnaître les reçus.',['BOMOISE','BOVASSE']),
 ('Des radscorpions se sont installés dans les dernières maisons. Tue-les, ou enfume-les avec Moïse (Nature).',['BOMOISE']),
 ('Reviens voir Dolorès.',['BODOLOR'])],
 [('« Je vous ai trouvé soixante et un lits, à Bonne-Entente. »','830 + 230 XP, karma +35 ; les goules déménagent vraiment'),('Par Vasseur','680 XP, karma +15'),('L\'abri est ouvert : les laisser entrer','680 XP, karma +25'),('Leur vendre l\'abri une deuxième fois','600 $, 380 XP, karma -30')])
q('636','Le divorce','Hector et Hermine',[
 ('Mariés depuis 2077, ils veulent un tampon.',['BOHECTO','BOHERMI']),
 ('Auguste, dans l\'abri : « Deux goules de Neuf-Cents veulent divorcer. » Ou le maire de Providence, qui coupe des rubans.',['BOAUGUS','BOMAIRE']),
 ('Rapporte-leur le papier ou le ruban.',['BOHECTO'])],
 [('Le ruban du maire','450 + 150 XP, karma +10'),('Le tampon d\'Auguste','380 XP'),('Les convaincre de rester (Discours)','230 XP'),('« Officiellement, vous êtes morts tous les deux en 2077. Votre mariage est donc terminé. »','230 XP')])

page('church-city','Church-City','À l\'est. Rosalie, aux Rivets, en parle. Une église, dix fidèles, et une cabine de police bleue.')
q('695','La Cabine','Frère Horace et Soeur Clémence',[
 ('Horace attend le Docteur. Clémence voudrait mesurer le dedans.',['BOHORAC','BOCLEME']),
 ('Ouvre la Cabine. Tibère, le bedeau, a toujours eu la clé.',['BOTIBER']),
 ('Décide avec Clémence ce qu\'on raconte.',['BOCLEME'])],
 [('« Vas-y, dis-leur la vérité. »','380 XP, et le village se divise'),('« Attends. Et si on leur disait plutôt que c\'est immense ? » (Discours)','100 $, 380 XP, karma -5'),('« Je n\'ouvrirai pas cette Cabine. Ils ont l\'air heureux comme ça. »','150 XP'),('Devenir le Docteur : compétence Docteur, ou mensonge (Discours)','230 XP')],'Tu peux aussi leur envoyer Octave, le sociologue de l\'abri.')
q('374','Le site 7','Vasseur (Abri 47)',[
 ('Vasseur veut une voix dans la Cabine. Prends le haut-parleur.',['BOVASSE']),
 ('Pose-le dans la Cabine, chez Horace (Réparation).',['BOHORAC']),
 ('Choisis : retourne voir Vasseur, ou montre le fil à Clémence.',['BOVASSE','BOCLEME'])],
 [('Clémence branche le fil à l\'envers','680 XP, karma +20, et la salle d\'écoute de l\'abri se vide'),('« Le haut-parleur est en place, à Church-City. »','800 $, 450 XP, karma -25')])
q('372','Le Docteur de Blandine','Blandine (devient une compagne)',[
 ('Elle attend le Docteur, les chaussures aux pieds.',['BOBLAND']),
 ('Il faut **plus de 120 % en Docteur ou en Science**. Examine-la, ou réponds à ses questions.',['BOBLAND'])],[('Elle te reconnaît','600 XP, karma +5'),('Elle part avec toi','380 XP')],'Elle est forte en science et en armes à énergie, et elle a un pistolet à plasma.')
q('docteur','Six questions','Un homme en noeud papillon',[
 ('Va à Church-City, attends une semaine, puis voyage : c\'est une **rencontre spéciale de la carte du monde**, et elle vient toute seule. Elle n\'arrive qu\'une fois, mais l\'endroit reste marqué sur ta carte, sous le nom de Croisement, tant que tu n\'as pas accepté. Il a faim, et il a ses goûts : « J\'ai aussi du gecko pané, en bâtonnets. », puis « Posez la première question. »',['BODOCTE','lieu_rencdoc_0']),
 ('**Les Colonnes, la nuit.** Prends la clé sur l\'autel et ramène-la. Les anges avancent dès que tu leur tournes le dos : fais-leur face, recule, ou place-toi pour que deux d\'entre eux se regardent. Le jour, il ne se passe rien.',['BODOCTE','lieu_colonne_0']),
 ('**La Balançoire.** Cinq questions. Réponds la vérité, même quand elle est laide. S\'il referme son carnet, reviens le lendemain.',['BODOCTE','lieu_balanco_0']),
 ('**La Station météo.** Quelqu\'un est là, et tu l\'oublies dès que tu te retournes. Lis tes propres notes, prends le magnétophone dans le casier, et fais-le parler : « Que vous partiez. » Puis passe la bande au pupitre, et « [Se retourner.] »',['BOSILEN','BOANTEN','lieu_meteo9_0']),
 ('**Deux-Puits.** Personne ne doit mourir, et tu as dix heures. L\'eau est la même des deux côtés : regarde les deux puits, soigne les deux enfants, puis parle à Hank et à Ida. Si tu te sers d\'une arme une seule fois, c\'est perdu, et il ne revient que dans un mois.',['BOMARSH','BOIDAPE','lieu_deuxpui_0']),
 ('**L\'arrêt de bus.** Garde sa boîte deux semaines. Un monsieur très poli voudra te l\'acheter, de plus en plus cher. Ne la vends pas, ne l\'ouvre pas.',['BOACHET','lieu_arretbu_0']),
 ('**La Fosse aux Paris.** Il te donne un ordre. Va d\'abord lui parler, à elle : paye Rudge, ou entre autrement, et lis ses journaux. Puis désobéis : « Elle a désobéi, en 2077. Elle a refusé de tirer. »',['BORUDGE','BOMACHI','lieu_fossepa_0']),
 ('Retrouve-le à Church-City, devant la cabine : « Alors, cette clé ? »',['BODOCTE','lieu_eglise_0'])],
 [('Les six questions sans faute','la clé de la cabine et le tournevis sonique, 4000 XP, karma +50'),('Avec une faute (un mort, la boîte vendue ou ouverte, l\'ordre obéi)','la clé seulement, 2000 XP')],
 'La cabine remplace alors la voiture : touche-la, la carte du monde s\'ouvre, et chaque clic t\'y emmène aussitôt, sans rencontre ni jour perdu. Le tournevis ajoute 40 % en Crochetage, en Réparation et en Sciences quand tu l\'as en main. Prends-en soin : il a dit qu\'il reviendrait. Cette quête n\'a pas de ligne au Pip-Boy.')

page('kermesse','La Kermesse','Une fête foraine qui tue pour rire. On ne la trouve qu\'en réunissant les quatre morceaux de son affiche.')
q('446','Les quatre quarts de l\'affiche','Suzon, à Dernier Boulon',[
 ('Suzon s\'est échappée. Écoute-la, ou promets-lui la sécurité : elle donne le premier quart. « Où sont les trois autres morceaux de l\'affiche ? »',['BOSUZON']),
 ('**Pipo** se cache à Neuf-Cents. Débarrasse-le de ses poursuivants, ou convaincs-le (Discours).',['BOPIPOO']),
 ('**Le stand**, sur la route de Vis-à-Vis, est piégé : Pièges, ou un caillou lancé de loin.',['BOTABLO']),
 ('**La Trompette** est à Church-City : bluffe (Discours).',['BOTROMP']),
 ('Le camp apparaît alors sur ta carte. Monsieur Loyal propose des jeux.',['BOLOYAL'])],
 [('**Gagner deux jeux**, puis demander « Les prisonniers. »','1500 XP, karma +40'),('**Le combat** contre toute la troupe','karma pour chaque pillard tué ; libère ensuite chaque prisonnier en lui parlant'),('**Faire sauter le tonneau de poudre**, au bord du camp','1880 XP'),('Prendre la tête de la troupe','karma -300')],
 'Le couteau : vise la corde. Le barillet se joue à la chance. L\'arène est un vrai combat.')
q('201','La liste de Monsieur Loyal','Monsieur Loyal, une fois dans la troupe',[
 ('Prends la tête de la troupe (deux jeux gagnés), puis demande : « Vous avez du travail pour moi ? » Les quatre noms viennent dans l\'ordre, et chacun peut être trahi.',['BOLOYAL']),
 ('**Pipo**, à Neuf-Cents : tue-le, ou rapporte une preuve qu\'il te donne lui-même.',['BOPIPOO']),
 ('**Blaise**, aux Rivets : enlève-le (Discours, 100 $ ou Discrétion), ou préviens-le et rapporte son bocal (Discours ou Sciences).',['BOBLAIS']),
 ('**Suzon**, à Dernier Boulon : emmène-la, ou fais-la partir et montre sa pièce à Monsieur Loyal.',['BOSUZON']),
 ('**Malor**, au Zéro : tue-le, ou fais-le fuir (Discours ou Troc).',['BOMALOR'])],
 [('**Obéir**','4500 $ et 1950 XP ; karma d\'environ -400'),('**Tricher**','de 1700 à 3400 $, davantage d\'XP ; chacun s\'en sort'),('Finir la liste','1000 $, une armure de combat, 1130 XP')],
 'Si tu arrêtes ensuite la troupe, parle à ceux que tu as fait emmener : ils repartent.')
page('compagnons','Les compagnons','Iris, Sidonie, Blandine et Classeur 9 ont chacun quelque chose à régler. On commence en leur parlant pendant qu\'ils te suivent. La romance ne vient qu\'après l\'amitié, au moins un jour plus tard, et avec une seule personne.')
q('87','L\'escalier','Iris, quand elle te suit',[
 ('Demande-lui : « Vous êtes ailleurs, depuis ce matin. Qu\'est-ce qu\'il y a ? »',['BOIRIS']),
 ('**Auguste**, aux archives de l\'abri, tient le registre et le tampon. Il commence par nier : insiste (Discours), vole-lui la fiche (Vol), ou viens avec Iris et 7 en Charisme. S\'il n\'est plus là, la console de l\'abri garde la même fiche.',['BOAUGUS']),
 ('**Moïse**, à Bonne-Entente, se souvient de la dernière arrivée.',['BOMOISE']),
 ('Descends dans la station sous Bonne-Entente : le micro de l\'arbre a tout gardé.',['sous_station']),
 ('**À la sortie, quatre agents de l\'abri** veulent récupérer la bande. Bats-toi, donne-leur une bande vierge (Vol), prouve que la bande n\'existe plus (Discours, difficile), ou laisse Iris parler à Rolande.',['BORELEV']),
 ('Dehors, donne la bande à Iris, et choisis ce que tu lui dis de son grand-père.',['BOIRIS']),
 ('**Le lendemain**, « Vous avez réécouté la bande, cette nuit. » Il manque quatre minutes à la fin, et elle connaît la voix de celui qui les a coupées.',['BOIRIS']),
 ('**À Providence, l\'affrontement.** Va avec elle au sud, derrière la dernière maison : un jardinier chante faux. Ses trois anciens collègues ne veulent pas qu\'il parle. Demande-lui d\'abord si c\'est sa voix, puis prends la bande dans sa poche (Vol), fais-leur honte (Discours), paie 600 $, dis-leur que l\'abri ne paiera plus de pension si c\'est vrai, ou bats-toi.',['BOBASSE']),
 ('Reparle à Iris des quatre minutes.',['BOIRIS'])],
 [('Lui dire la vérité','750 XP, karma +5 ; elle écrit à Auguste'),('Protéger Auguste','750 XP'),('Les quatre minutes retrouvées','de 830 à 1200 XP'),('**Romance**, homme ou femme : le lendemain, puis dehors, le soir après neuf heures','450 XP')])
q('351b','Le premier reçu','Sidonie, quand elle te suit',[
 ('« Cette casserole qui sonne quand vous courez, elle vient d\'où ? » Une marque est gravée dessous.',['BOSIDON']),
 ('**Marcel**, au Dernier Verre, reconnaît son ouvrage. S\'il est mort, demande à Gaston.',['BOMARCE','BOGASTO']),
 ('Au Péage, avec elle, il faut creuser sous le parking : de nuit et sans bruit (Discrétion), en rusant (Discours), pour 200 $, ou quand il n\'y a plus personne.',['BOSIDON']),
 ('**Au moindre bruit, ou si tu as payé**, quatre contrôleurs arrivent. Bats-toi, paie 300 $, ou laisse Sidonie leur opposer le règlement (Troc).',['BOINSPE']),
 ('**Anselme**, aux Rivets, donne une tombe au marchand (50 $), ou creusez-la vous-mêmes.',['BOANSEL']),
 ('Emmène Sidonie parler à Marcel. Si tu te tais, il lève la bouteille : calme-le (Discours), mets-toi entre eux, ou laisse-la répondre.',['BOMARCE','BOSIDON']),
 ('« Vous n\'avez rien écrit depuis les Rivets. » Puis, **le lendemain** : « Vous avez rouvert le carnet. » Un pèlerin a vu Lucien vivant, il y a des années.',['BOSIDON']),
 ('**À Church-City, l\'affrontement.** Au sud de l\'église, un homme vend des casseroles sous ce nom-là. Avec 7 en Perception, retourne une de ses casseroles : la suite se règle sans dispute. Sinon, parle-lui de l\'associé, puis demande la moitié pour Marcel (Troc), ou convaincs-le d\'avouer (Discours), ou bats-toi.',['BOFAUXL']),
 ('Reparle à Sidonie du marchand de Church-City.',['BOSIDON'])],
 [('Sans le carnet, ou avec un reçu bien rempli','1500 XP en tout, karma +15 ; elle ne te prélève plus ses 15 $ par jour'),('Il garde le nom, et il paie les dettes','1200 XP, karma +10 ; Marcel reçoit une enveloppe'),('Il dit qui il est','1200 XP, karma +5'),('**Romance**, avec un homme : le lendemain, puis dehors, le soir après neuf heures','450 XP')])
q('372b','Tac, tac, tac','Blandine, quand elle te suit',[
 ('« Vous vous êtes encore arrêtée, dans la montée. » Il faut d\'abord la convaincre.',['BOBLAND']),
 ('**Solène**, dans l\'abri, ou **Lambert**, au bunker, disent ce qu\'il lui faut. Avec 75 en Docteur, tu peux l\'écouter toi-même.',['BOSOLEN','BOINFIR']),
 ('Il faut une montre qui ne se trompe jamais. À Neuf-Cents, quelqu\'un est très ponctuel ; sinon, Hubert en a une à 500 $.',['BOTICKE','BOHUBER']),
 ('**Hubert** la branche avec une petite cellule à énergie, et il lui faut une nuit. Avec de la Réparation, fais-le toi-même.',['BOHUBER']),
 ('**Chez Hubert, la montre est volée pendant la nuit.** Aristide et ses hommes sont au bout de la rue : bats-toi, paie 600 $, vole-la, ou parle-lui du temps qui reste. Pendant ce combat, le coeur de Blandine s\'arrête : protège-la.',['BOVOLEU']),
 ('Fais-la opérer par Solène ou Lambert (trois stimpaks, ou un jet de Docteur), ou opère-la toi-même (Docteur, difficile). Son coeur s\'arrête en pleine opération : garde une petite cellule à énergie ou un super stimpak.',['BOSOLEN','BOINFIR']),
 ('« Comment ça va, là-dedans ? » Puis, **le lendemain** : « Vous vous retournez chaque fois que quelqu\'un tousse. »',['BOBLAND']),
 ('**Aux Rivets, l\'affrontement.** Près du cimetière, un docteur se fait payer d\'avance et promet de revenir. Demande-lui s\'il est allé chercher la pièce, puis obtiens la vérité (Discours, ou Docteur en lui prenant le pouls), ou ouvre sa sacoche (Vol). Tu peux aussi te battre contre ses porteurs, mais Blandine n\'aura pas sa réponse.',['BOGUERI']),
 ('Reparle à Blandine.',['BOBLAND'])],
 [('Son coeur ne s\'arrête plus','de 1050 à 1200 XP ; elle gagne 25 points de vie'),('Le docteur rend l\'argent','1650 XP, karma +15, réputation +10 aux Rivets'),('Le docteur revient voir ses malades','1650 XP, karma +5, réputation +5 aux Rivets'),('**Romance**, avec un homme qui lui a dit qu\'il n\'est pas le Docteur : le lendemain, puis dehors, le soir après neuf heures','450 XP')])
q('447b','En retard','Classeur 9, quand il te suit',[
 ('« Vous n\'avez vraiment aucun nom ? A part Neuf ? » Retiens bien ce dont il se souvient.',['BOCLASS']),
 ('L\'écran scellé dans le mur, à l\'étage des dortoirs où on l\'a trouvé, garde la liste du courrier.',['registre4']),
 ('Trois noms : un seul va avec ses souvenirs. Une erreur coûte un jour.',['BOCLASS']),
 ('Il lui faut une preuve : son badge est resté à l\'étage où tu l\'as trouvé. **L\'Unité 8** le porte, et elle croit être Raymond. Dis-lui son vrai nom (Discours), débranche-la (Réparation), ou bats-toi.',['BOUNITE']),
 ('Emmène-le à **Neuf-Cents**, au Bicentenaire, puis reparle-lui.',['BOGINET','BOCLASS']),
 ('« Ce tiroir vide ferme mal, Raymond. » Il y a une lettre recommandée coincée derrière, et il tient à la distribuer.',['BOCLASS']),
 ('**À Vis-à-Vis, l\'affrontement.** Quatre hommes, deux de chaque côté de la route, la réclament. Lis-la à travers l\'enveloppe (Sciences), décolle-la (Vol) ou persuade Raymond de l\'ouvrir (Discours) : tu décides ensuite de la lire tout haut ou de la vendre. Tu peux aussi la vendre fermée, ou te battre.',['BOCYPRI']),
 ('Reparle à Classeur 9.',['BOCLASS'])],
 [('Il retrouve son nom, et mieux','1800 XP en tout, karma +15'),('La lettre lue tout haut','1430 XP, karma +10'),('La lettre vendue','400 $, de 830 à 1280 XP')],
 'S\'il a perdu ses souvenirs pendant la réparation, la quête se fait quand même.')

# ---- deuxieme partie : Depotville. Les titres et les donneurs se voient sur l'accueil : ils ne disent pas ce qu'on trouve au bout.
page('depotville','Dépôtville','Dépôtville est au sud, entre l\'Abri 13 et l\'Abri 15. Cette partie commence à la capitale de la RNC et s\'adresse à un personnage de niveau 10 au moins. On peut la jouer avant, pendant ou après Dernier Boulon.',2)
q('200','Le camp dans les collines','Ruth Maddox, qui commande la garnison',[
 ('À la capitale de la RNC, dans le bureau de la présidente Tandi, parle au sénateur Howard Tibbets : « Je cherche du travail. » Il marque Dépôtville sur ta carte.',['BOTIBBE']),
 ('À Dépôtville, dans le quartier du palais, parle au commandant Maddox : « Quel genre de travail ? », puis « D\'accord. J\'y vais. » Trois soldats et le Ranger Danvers t\'attendront au camp.',['BOMADDO']),
 ('Au camp, un homme garde six tentes vides de trop. Regarde bien les tentes et la poussière : il manque quelque chose.',['BOTOLUI','lieu_campkh2_0']),
 ('Reviens faire ton rapport. En chemin, ou devant la porte de la ville, on a déjà besoin de toi ailleurs.',['BOMADDO'])],
 [('Se battre, avec les soldats','700 XP'),
  ('« Vous avez de quoi coucher cinquante personnes, et je compte six hommes. » (6 en Perception), puis le convaincre de partir (Discours, ou Survie : les traces des mules)','1000 XP, karma +10 ; les Khans rencontrés plus tard s\'en souviennent'),
  ('Brûler les réserves du camp, entre 20 h et 6 h (Discrétion)','1000 XP, karma +5'),
  ('Le rapport à Maddox','500 $, 500 XP')],
 'Un camp vidé sans tuer personne ouvre des réponses à la Station, sous la Station, et à la fin.')
q('252','L\'eau brune','Walt Briggs, à la porte de la ville',[
 ('Au retour du camp, Briggs vient à ta rencontre : la Station de pompage ne répond plus. Dis oui, et le chariot t\'y emmène aussitôt.',['BOBRIGG']),
 ('À la Station, des Khans masqués versent un fût. Bats-toi, ou fais-les fuir : « Il y a vingt soldats derrière moi. Courez. » (Discours). Dans les deux cas, c\'est trop tard.',['BOVERSK']),
 ('Un homme pâle en combinaison bleue lève les mains. Laisse-le raconter d\'où il vient : « Un abri. Il y a de l\'eau, dans votre abri. » Puis décide de son sort : « Il y a une docteure à Dépôtville, et elle ne sait pas quoi donner aux malades. Allez-y. »',['BOKELLE']),
 ('En ville, une foule en colère assiège Samuel Ott, au Bureau des eaux. Demande-lui : « Vous avez de quoi le prouver ? », puis montre le registre à Harlan Pike. Les Sciences marchent aussi, et Sidonie sait calmer une foule avec son carnet.',['BOOTTSA','BOMENEU']),
 ('Descends par la trappe, au fond de la Station. Sur le corps d\'Ivo, prends la carte de service, et glisse-la dans le pupitre de maintenance : les robots s\'arrêtent.',['BOCORIV','BOPUPIC']),
 ('Tourne les vannes dans l\'ordre de la consigne au mur : **bleue, jaune, rouge**. Une erreur brûle, et il faut recommencer. L\'étage du dessous se vide.',['BOVANNP','BOVANNF','BOVANNR']),
 ('Tessa est cachée dans un coin sec : « La voie est libre. Remontez. »',['BOTESSA']),
 ('Tout en bas, Orhan et quatre Khans attendent. Bats-toi, ou soigne celui qui tousse : « Il lui faut du charbon et de l\'eau propre. Il lui reste une heure. » (80 en Docteur, ou les conseils de la docteure Abbott).',['BOORHAN']),
 ('Lis les fûts : « [Essuyer l\'étiquette.] », et goûte le filet d\'eau claire : « [Goûter.] » Ouvre aussi la caisse des Khans : la lettre servira.',['BOFUTSV','BOFILCL','BOCOFSA']),
 ('Va dire à la maire ce que tu as lu : « J\'ai trouvé les fûts. J\'ai lu ce qui est écrit dessus. », puis « Si. Tout au fond, il y a un filet d\'eau claire. Il ne vient pas de votre réservoir. »',['BOHELEN'])],
 [('La foule : « [Montrer le registre.] Rue haute, fermée à midi quatre. Allez les compter. »','450 XP, karma +10'),
  ('La foule : « Dehors. Maddox les avait tous envoyés prendre un camp vide. J\'y étais aussi. »','600 XP, karma +10 ; la ville en veut à Maddox'),
  ('Faire sortir Ott : « Mettez une veste de garde, et sortez par-derrière. »','350 XP'),
  ('Ne rien faire : « [S\'écarter.] »','Ott est pendu, karma -60'),
  ('Le verdict, chez la maire','1200 XP, karma +10')],
 'Dans la Station, tu peux aussi couper la pompe (Réparation, ou 7 en Force) : la fontaine s\'arrête, et moins de gens boivent. 400 XP, karma +10.')
q('sherif','Les affaires du shérif','Le shérif Amos Lars, au tribunal de Dépôtville',[
 ('Son bureau est dans l\'aile de brique du tribunal, sur la place. « Vous auriez du travail pour quelqu\'un comme moi ? » Il a trois affaires, dans l\'ordre que tu veux.',['BOSHERI']),
 ('**Le fusil de Killian.** Parle au vagabond, dans la cellule d\'à côté, puis à Rose Darkwater. « [Regarder le mur.] » t\'aide à comprendre qui ment. Ensuite, dis la vérité au shérif, ou rachète le fusil à Elias Corrigan (six cents dollars, moins en Troc, rien en Vol) et rends-le à Rose. On peut encore rapporter le fusil à Rose après avoir dit la vérité.',['BOPRISO','BOROSED','BOCORRI']),
 ('**Ce qui creuse sous l\'enceinte.** Le terrier est à l\'intérieur du mur, derrière l\'hôpital, entre deux épaves. Bouche-le (Réparation), fais sortir les bêtes et bats-toi, ou « [S\'allonger et écouter.] » (Perception 6) pour trouver une autre idée.',['BOTERRI']),
 ('**Onze dollars.** Josef Adler est barricadé chez lui, au bout du quartier de Killian. Demande-lui d\'abord ce que sont ces onze dollars, puis parle à la docteure Abbott et à Samuel Ott. Payer à sa place ne l\'arrange pas du tout.',['BOADLER','BOABBOT','BOOTTSA'])],
 [('Le fusil est rendu, ou la vérité est dite','100 $, 700 à 900 XP, karma +10 ou +15'),('Accuser le vagabond','50 $, karma -25'),('Le mur est sauvé','150 $ ; les bêtes laissées en vie valent un karma de +10'),('Adler pose son fusil','100 $, jusqu\'à 900 XP, karma +20')],
 'Ces affaires n\'ont pas de ligne au Pip-Boy : le shérif garde tout dans son registre. « Où en sont mes affaires ? »')

q('341','La peau d\'Erdem','Erdem, au camp khan (devient un compagnon)',[
 ('Au camp khan de la première mission, un homme en cuir rouge est attaché à un piquet. Il ne parle qu\'une fois la bande partie ou battue. « Je peux m\'occuper de cette chaîne. » : Crochetage, Réparation, 8 en Force, ou 90 % en Armes légères. Puis « Venez avec moi. »',['BOERDEM','lieu_campkh2_0']),
 ('Quand il te suit, parle-lui de ses doigts ou des peaux qu\'il peignait, puis demande : « On ne peint que ce qu\'on a vu. Vous avez toujours suivi la règle ? »',['BOERDEM']),
 ('La peau est avec Temur, dans la grotte sous la Source. Une fois Temur réglé : « [Chercher la peau avec lui.] »',['BOTEMUR']),
 ('Demande à la docteure Abbott : « Il me faudrait les noms de ceux qui ont bu. » Discours, trois stimpaks, ou un mensonge.',['BOHOLMP','BOABBOT']),
 ('Anton Holm attend devant l\'hôpital : parle-lui quand Erdem te suit. Ce que tu fais à ce moment-là se voit sur la peinture. Laisse-lui un jour, puis demande : « Elle est sèche ? », et « Et maintenant, où est-ce qu\'on l\'accroche ? »',['BOERDEM']),
 ('**Au camp khan, l\'affrontement.** « [Accrocher la peau avec lui.] » Son vieux maître arrive avec trois Khans, et il veut qu\'on la retourne. Erdem sait lui répondre tout seul, sauf si tu l\'as protégé devant Holm. Sinon : du Discours, rendre la peau, ou se battre.',['BOERDEM'])],
 [('Il te suit','500 XP, karma +10 ; un tireur d\'élite, qui chasse une fois par jour'),('Le maître resserre la corde','900 XP, karma +10'),('La peau est accrochée','900 XP, karma +10, une armure khan')],
 'Une romance est possible ensuite, si tu joues un homme.')
q('178','Le registre de Gizmo','Gil Moretti, sur la place de Dépôtville (devient un compagnon)',[
 ('Il signe tous les matins chez le shérif : « Vous signez quoi, le matin ? », puis « Pourquoi ne partez-vous pas ? »',['BOGILMO']),
 ('Va voir le shérif : « Gil Moretti signe votre registre tous les matins. » Une de ses affaires réglée suffit. Sinon, 400 $ de caution, du Discours, ou la page arrachée (Vol).',['BOSHERI']),
 ('Quand il te suit : « Vous regardiez ce palais comme si vous y aviez perdu quelque chose. » Puis, au collecteur, sous la Station : « [Chercher le mur avec lui.] » Le coffret est piégé : Pièges, Crochetage, ou 8 en Perception.',['BOGILMO','lieu_pompe2_0']),
 ('Choisis quoi faire du registre : « On le brûle. », ou montre-le, avec Gil, à Rose Darkwater, au shérif ou à la maire.',['BOSHERI','BOHELEN','BOROSED']),
 ('Un jour plus tard : « Vous ne dites plus rien, depuis le registre. », puis « Vous n\'avez pas tout lu à voix haute, ce jour-là. » Il restait un contrat.',['BOGILMO']),
 ('**Au Gué, l\'affrontement.** Vas-y avec lui. Kenji et fils attendent leur argent depuis quatre-vingts ans, et ils comptent faire le travail. Si Rose a payé, ou si le shérif a recopié le registre, dis-le-leur. Sinon : 4000 $, du Troc, du Discours, ou les armes. Demande d\'abord combien, et ce qui se passe après.',['BOGILMO','lieu_gue2_0'])],
 [('Il te suit','un Magnum .44, et quelques dollars gagnés aux dés chaque jour'),('Rose paie','500 $, 500 XP, karma +5'),('Le shérif le recopie','600 XP, karma +10'),('La maire l\'achète','1000 $, 300 XP, karma -5'),('La maison Kenji s\'en va','900 à 1200 XP'),('La fin','900 XP, karma +10')],
 'Une romance est possible ensuite, si tu joues une femme.')
q('345b','La couleur des yeux','Danvers, à la caserne de Dépôtville, une fois que tout est fini',[
 ('Il rend son armure samedi, et il lui reste une visite à faire : « Je vous y conduis. » Demande-lui d\'abord : « Qu\'est-ce que vous leur direz ? »',['BODANVE']),
 ('**La grotte, sous la Source.** Il manque des noms. La photo est encore dans le coffre de Temur : « [Prendre la photo, pour Danvers.] »',['BOCOFTE']),
 ('**A la Source, l\'affrontement.** Dis à Sarnaï : « J\'amène quelqu\'un. Il était là, le matin des sept. » Une mère s\'avance, avec son fusil.',['BOSARNA','lieu_source2_0'])],
 [('« [Donner la photo à Danvers.] »','1500 XP, karma +20, et il reste à la Source'),('Un seau, comme Temur, si Temur porte de l\'eau','1000 XP, karma +10'),('Discours','900 XP, karma +5'),('T\'écarter','600 XP')],
 'Seulement si Sarnaï et les siens sont toujours à la Source.')
q('ezra','Toutes les munitions','Ezra Pell, dans le magasin de Rose Darkwater',[
 ('A son établi, il fabrique vingt-cinq sortes de munitions, de la bille de carabine à la cellule à microfusion. « Je prends par cinq boîtes. » pour aller plus vite.',['BOEZRAP','BOROSED'])],
 [('Une boîte','la moitié plus cher que son prix normal')])

page('eau-claire','Une autre eau','Le réservoir est perdu pour deux cents ans, et la ville tient sur les tonneaux des convois. Le filet d\'eau claire vient de quelque part.',2)
q('253','La ligne du géomètre','Samuel Ott, au Bureau des eaux',[
 ('Dis à Ott : « De l\'eau claire. Elle sort de la roche, sous votre réservoir. » Il cherche où la même eau ressort ailleurs. Il lui faut **deux points**, dans l\'ordre que tu veux ; les étapes suivantes sont au choix.',['BOOTTSA']),
 ('**La carrière de Crane.** Le mur qui pleure est sous terre : « [Comparer avec le verre du collecteur.] » Crane te laisse passer pour 1000 $, ou 400 $ avec du Troc. Sinon, soulève les prisonniers avec Nell : un bâton de dynamite, la clé de la remise (elle est avec le registre de Crane), ou un discours.',['BOCRANE','BONELLH','BOREGCA','BOMURHU','lieu_carrie3_0']),
 ('**La Source.** Sarnaï ne te laisse descendre dans sa grotte qu\'avec une preuve contre Temur : la lettre trouvée sous la Station, la page du registre de Crane, ou « Regardez les mains d\'Orhan. » si tu l\'as épargné.',['BOSARNA']),
 ('L\'entrée est une bouche noire dans la falaise, à gauche de la mare. Au fond de la grotte, règle le compte de Temur (duel, combat, ou le convaincre de remonter devant les siens), puis compare l\'eau de la rivière. Son coffre contient un morceau de carte : à lui seul, il suffit.',['BOTEMUR','BOCOFTE','BOEAUGR','lieu_source2_0']),
 ('**Le Gué.** Jonas Hask a le carnet d\'un géomètre mort. Reste défendre le convoi une nuit, répare sa roue : « [Refaire le moyeu.] », paie 700 $, ou vole-le.',['BOHASKJ','lieu_gue2_0']),
 ('**L\'homme en bleu**, s\'il t\'a parlé de son voyage, compte aussi pour un point : « L\'homme en bleu vient d\'un endroit plein d\'eau. Il a marché deux jours, le soleil du matin sur l\'épaule gauche. »',['BOKELLE']),
 ('Reviens voir Ott : « [Lui montrer ce que tu as trouvé.] » Il trace la ligne, et un ravin apparaît sur ta carte.',['BOOTTSA']),
 ('Dans le ravin, gratte la mousse de la grille : « [Gratter la mousse.] », puis va le dire à la maire : « Ce n\'est pas une source. C\'est un abri. »',['BOGRILL','BOHELEN','lieu_dehors_0'])],
 [('Deux points','1800 XP'),('La carte de Temur : « [Lui donner le morceau de carte de Temur.] »','1500 XP'),('La grille, puis la maire','3000 XP, karma +5'),
  ('Envoyer les soldats prendre la Source aux Khans','karma -90 ; trente personnes meurent, et cela ne suffit pas')],
 'Au Gué comme à la carrière, ceux que tu aides reviennent à la fin de l\'histoire.')
q('254','Ce qu\'il y a derrière la grille','Hélène Darkwater, la maire',[
 ('Ouvre la grille du ravin : « [Dévisser la grille.] » (Réparation), 8 en Force, ou appelle. Le conduit d\'eau mène à l\'Abri 48.',['BOGRILL']),
 ('Le Dirigeant, Nathan Oakes, est au premier niveau, au bout du couloir de droite : « De l\'eau. Une ville entière a été empoisonnée. » Il accepte, si personne ne touche à la grande porte.',['BOOAKES']),
 ('Quelque chose cloche. Au mur des lettres : « [En comparer deux, de deux personnes différentes.] » Puis à Ada, aux pompes : « Toutes les lettres ont la même écriture. » Elle te donne une clé.',['BOLETTR','BOADAVT']),
 ('La porte « maintenance » descend au niveau 4 (la clé d\'Ada, ou Crochetage). Vance et deux gardes la surveillent : « Il n\'y aura pas de vingtième croix. Laissez-moi passer. » (Discours), le boîtier du mur (Crochetage), le nom d\'Ada, ou la force.',['BOMAINT','BOVANCE']),
 ('Dans le sas : « [Chercher une valise verte.] » C\'est le secret de l\'abri.',['BOSASMO']),
 ('Décide de ce que les habitants doivent savoir : le micro de l\'accueil dit tout, Oakes peut l\'avouer lui-même (Discours, ou vole-lui la lettre commencée), ou tu gardes le silence. Iris sait parler dans un micro. Si l\'eau ne coule pas encore, demande-la à Oakes, ou à Ada quand tout le monde sait.',['BOMICRO','BOOAKES']),
 ('Dehors, Jochi veut faire sauter la porte. Bats-toi avec tes alliés, parle-lui, ou coupe sa mèche (Pièges) ; Sarnaï peut l\'arrêter, si tu l\'as aidée et si tu es allé lui dire où est l\'abri.',['BOJOCHI']),
 ('Maddox attend ensuite devant la falaise : à qui revient l\'abri ? La réponse décide de la fin. Va voir la maire pour finir.',['BOMADDO','BOHELEN'])],
 [('**La République** : « A la République. Il est à vous. »','2500 XP, 2000 $ ; l\'eau coule, et elle se paie'),
  ('**Un abri libre** : « A ceux qui l\'habitent. Ils ont écrit leurs conditions, et ils m\'ont demandé de vous les apporter. » (la feuille d\'Ada, aux pompes : « Et si quelqu\'un veut entrer chez vous ? »), ou, sans la feuille, « A ceux qui l\'habitent. Je vous propose un traité : ils donnent leur eau à la ville, et la République reste dehors. » Il faut que les habitants sachent, et une bonne raison (Sarnaï, le sas montré à Maddox, la Source épargnée, la même eau relevée à la carrière et dans la grotte, ou Discours, très difficile)','5000 XP, 1000 $, karma +40'),
  ('**Le silence** : « A personne. L\'eau coule déjà. Laissez cette roche où elle est. », puis « Non. Buvez. » à la maire','2500 XP, karma -50'),
  ('**La porte saute** : « Faites-la sauter. Je ne vous en empêcherai pas. », puis « Je n\'habite nulle part. Allumez. »','1500 XP, karma -100 ; la ville n\'a plus d\'eau')],
 'Parle à June avant la fin : elle est la prochaine à partir. Si tu lui dis la vérité, Oakes cède plus facilement.')
page('khans','La chasse aux Khans','Une fois l\'eau revenue, les derniers Khans se montrent. Trois camps, puis leur repaire. Chacun peut se régler sans combat, et Togoril en tient compte.',2)
q('352','Trois casques','Walt Briggs, puis Ruth Maddox ou la maire',[
 ('Briggs te montre trois casques cloués au panneau. Va voir Maddox (ou la maire) : « On a cloué trois casques sur votre panneau. », puis « J\'irai jusqu\'au dernier. »',['BOBRIGG','BOMADDO']),
 ('**Le camp des os.** Bayan et six Khans. Si Sarnaï a posé les armes, dis-le-lui : « Les Khans de la Source ont posé leurs armes. » (puis Discours), ou décroche les plaques de sa ceinture (Vol). Ensuite, lis la **peau peinte** : c\'est la route du camp suivant.',['BOBAYAN','BOPISTE','lieu_campos2_0']),
 ('**Trois-Citernes.** Sept otages sont dans la grange. Ouvre d\'abord sa barre sans bruit (Crochetage), puis va voir Checheg : « La grange est vide. Va voir. » Si tu tires d\'abord, les otages meurent, sauf si tu cours très vite (8 en Agilité). La **clé du motel** est sous l\'assiette, sur sa table.',['BOGRANG','BOCHECH','BOCLESE','lieu_hameau2_0']),
 ('**Le Dino Motel.** Dorj nourrit les bêtes. Achète-lui son sifflet (1500 $), ou vole-le : il changera le dernier combat. Descends dans la piscine affronter le griffemort rayé, seul : si tu gagnes, les autres te laissent passer. L\'entrée est le **trou au fond du grand bain**.',['BODORJG','trou_motel','lieu_motel_0']),
 ('**Le repaire, niveau 1.** Odval garde le grillage. Montre le sifflet, soigne la main du garçon (Docteur), parle, ou passe en Discrétion. Attention aux fils tendus (Pièges).',['BOGUETK','fil_repaire']),
 ('**Le repaire, niveau 2.** La grille du fond demande l\'accord des trois capitaines, ou leur mort. **Bataar** : boire avec lui (8 en Endurance). **Narantsetseg** : « [Tirer dans la pièce.] » (130 % en Armes légères), ou Discours. **Kuchlug** : ses dés sont plombés (8 en Perception), ou gagne au Jeu.',['BOBATAR','BONARAN','BOKUCHL']),
 ('**Togoril** t\'attend en bas avec quatre griffemorts. « [Souffler deux coups longs dans le sifflet.] » les fait coucher, et il ne reste que lui et trois gardes.',['BOTOGOR']),
 ('Annonce-le à Maddox ou à la maire : « Togoril est mort. »',['BOMADDO','BOLIEUM'])],
 [('Chaque camp réglé sans combat','de 1500 à 2000 XP'),('Togoril','6000 XP, et son coffre : 6000 $'),('La récompense','6000 $, 4000 XP, karma +25')],
 'Les autres Khans du repaire regardent, sans s\'en mêler, tant que tu ne les attaques pas.')
page('veilleur','Le Veilleur','Une quête à part, à Dépôtville, possible dès ton arrivée. C\'est là, et nulle part ailleurs, qu\'on trouve l\'armure des Rangers et leur fusil de sniper.',2)
q('53','Un, le puits','Caleb Stroud, menuisier à Dépôtville : l\'armure des Rangers de la RNC et le fusil de sniper',[
 ('Caleb a son atelier en face du Crash House : « Vous n\'auriez pas du travail pour moi ? » Fais-toi montrer les douilles, puis écoute la comptine jusqu\'au bout : elle sert quatre fois. « Je vais le chercher. Vivant ou mort. »',['BOCALEB']),
 ('Mets les huit douilles dans l\'ordre de leurs encoches : les lettres donnent **Saltfork**. Demande l\'endroit à **Ott** : « Je cherche un endroit sur vos cartes. Un nom de huit lettres. » Ne le demande pas à Wade Hollis : il te suivrait.',['BOOTTSA','BOHOLLI']),
 ('À Saltfork, il y a trois puits. Celui qui « ne boit plus » est **celui qui a un couvercle** ; un autre est piégé. Ouvre-le : 7 en Force, un pied-de-biche, ou Réparation. Lis la lettre en entier.',['BOPUITC','lieu_saltfr2_0']),
 ('Aux deux mines, répare le téléphone (Réparation ou Sciences) et sonne. Dans l\'autre galerie, écoute **derrière quel éboulis** ça sonne, et creuse là.',['BOTELEA','lieu_freres2_0']),
 ('Trois lampes tiennent une corde. Décroche-les de la plus vieille à la plus neuve : **laiton, cuivre, grise**. La plus vieille est la plus brillante, parce qu\'on l\'a frottée longtemps. Ou défais le noeud (Pièges, très difficile).',['BOLAMPS']),
 ('Sur la table de Josiah : « [Prendre la page.] » Elle prouve qui a vendu les maisons. Le cahier donne le dernier endroit.',['BOCACHE']),
 ('Si Hollis t\'a suivi, la guilde attend dehors. Bats-toi, ou envoie-la ailleurs : un faux chemin (Discours), ou « [Refaire le dessin, avec la crête du mauvais côté.] [Sciences 90 %] ».',['BOCORSO']),
 ('À l\'entrée de la gorge, Eli demande « Combien ? » Finis la comptine : « Quatre, et je veille encore. »',['BOELIMA','lieu_gorge2_0']),
 ('Des griffemorts dorment au pied de la corde. Les caisses de vivres peuvent les éloigner (Discrétion ou Survie). Monte sur la crête.',['BONOURR','BONORAB']),
 ('Josiah est à son poste. Prends l\'armure et le fusil, lis son carnet jusqu\'à la dernière page, et rapporte la neuvième douille. Si la guilde arrive, une mèche est prête en bas.',['BOCARNE','BOMECHE']),
 ('Retourne voir Caleb, et choisis ce qu\'on fait de la vérité.',['BOCALEB'])],
 [('Reprendre la garde : « La crête est vide, maintenant. Ils attendent un coup de fusil, le soir. »','3000 XP, 700 $, karma +20'),
  ('Laver son nom : « Les Rangers doivent savoir. Son nom doit être lavé. »','3000 XP, 1500 $, karma +10'),
  ('Se taire : « Personne ne doit savoir où ils sont. Pas même vous. »','3000 XP, 500 $, karma +15'),
  ('Vendre l\'endroit à la guilde','jusqu\'à 5500 $, karma -100 et davantage ; il faudra le dire à Caleb')],
 'La page de comptes, posée devant Hollis à Dépôtville, permet de l\'arrêter : 1500 XP, karma +10.')
