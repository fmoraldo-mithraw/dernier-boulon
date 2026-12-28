# -*- coding: utf-8 -*-
"""Le texte du wiki des quetes. Chaque quete : numero (GVAR du Pip-Boy), titre, donneur, etapes (texte, images), issues, remarque.
« ... » : une reponse du joueur ou un mot du jeu, mot pour mot ; wiki.py verifie qu'elle existe encore dans content/ ou src/Content.cs."""
P=[]
def page(cle,titre,intro): P.append(dict(cle=cle,titre=titre,intro=intro,q=[]))
def q(num,titre,qui,etapes,issues,note=''): P[-1]['q'].append(dict(num=num,titre=titre,qui=qui,etapes=etapes,issues=issues,note=note))

page('dernier-boulon','Dernier Boulon et les Rivets','Dernier Boulon est au sud de la Fosse, visible dès le début sur la carte du monde. Les Rivets sont le quartier du bas : on y va à pied, par le bas de la carte.')
q('680','Les rats de la cave','Basile, le maire',[
 ('Parle à Basile : « Est-ce que je peux vous aider à quelque chose ? », puis « D\'accord, je m\'occupe de vos rats. »',['BOBASIL']),
 ('Descends par l\'échelle, au milieu de l\'usine. Tue **tous** les rats de la cave, puis ceux des galeries, juste en dessous. Un très gros rat attend au fond : emporte des stimpaks.',['BORAT','BORATG']),
 ('Reviens voir Basile : « J\'ai nettoyé la cave et les galeries. Il n\'y a plus un seul rat vivant. »',['BOBASIL'])],
 [('Rats morts','100 $, 200 XP, karma +10')],'Tu peux aussi tuer les rats d\'abord et réclamer ensuite.')
q('681','Le fils de Firmin','Firmin, le marchand',[
 ('Parle à Firmin : « Tu regardes sans arrêt du côté de la porte. Quelque chose ne va pas ? », puis « Je vais aller te le chercher. »',['BOFIRMI']),
 ('Léo est dans les galeries, sous la cave de l\'usine. S\'il n\'y a plus de rats, dis-lui : « Il n\'y a plus de rats. Tu peux rentrer chez toi. » Avec 7 en Charisme ou 50 % en Discrétion, tu peux le faire passer entre les rats.',['BOLEO']),
 ('Retourne à la boutique : « Alors, est-ce que Léo est bien rentré ? »',['BOFIRMI'])],
 [('Léo rentre','une veste, deux stimpaks, 200 XP, et des prix d\'ami chez Firmin'),('Léo meurt','quête perdue : Firmin te met dehors')])
q('682','La génératrice','Odile, à l\'usine',[
 ('Demande du travail à Odile : « Tu aurais du travail pour moi ? »',['BOODILE']),
 ('La pièce de rechange est dans une caisse en métal, à la cave de l\'usine.',['caisse_piece']),
 ('Monte-la sur la génératrice, au fond de l\'atelier. Avec 40 % en Réparation, tu peux aussi essayer sans la pièce.',['generatrice']),
 ('Reviens voir Odile : « Ca y est, la génératrice tourne de nouveau. »',['BOODILE'])],
 [('Génératrice réparée','150 $, un couteau, 250 XP')])
q('683','Les pièces volées','Odile, à l\'usine',[
 ('Après la génératrice, demande à Odile : « Est-ce qu\'il y a autre chose qui ne va pas, à l\'usine ? »',['BOODILE']),
 ('Fouille la caisse, chez Nino.',['caisse_nino']),
 ('Parle à Nino : « J\'ai trouvé la caisse chez toi. Il y a le poinçon de l\'usine dessus. » Il vole pour soigner sa grand-mère. Donne-lui un stimpak ou deux poudres médicinales, et il remet tout en place.',['BONINO']),
 ('Va voir Odile : « J\'ai découvert qui se sert dans ton stock. »',['BOODILE'])],
 [('« C\'est Nino, mais il le fait pour soigner sa grand-mère. Donne-lui une chance. » (Discours, facile)','il garde sa place : 100 $, 300 XP, karma +30'),
  ('« C\'étaient les rats. Ils emportent tout ce qui brille. » (Discours, si Nino a tout rendu)','50 $, 250 XP, karma +10'),
  ('« C\'est Nino. Il revend tes pièces à un caravanier. »','il est renvoyé : 100 $, 150 XP')])
q('684','La trappe des galeries','Basile',[
 ('Quand il n\'y a plus de rats, demande à Basile : « Tout va bien, maintenant qu\'il n\'y a plus de rats ? », puis « D\'accord, j\'irai voir. »',['BOBASIL']),
 ('Au fond des galeries, parle dans l\'interphone, à côté de la trappe. Plusieurs façons d\'ouvrir : le mot de passe, « cuivre rouge », que donne Ferdinand ; l\'étiquette prise sur la Grosse, le gros rat ; un baratin (Discours) ; ou « [Dévisser le boîtier et chercher le bon fil.] » (Science).',['trappe_interphone']),
 ('Tu arrives devant l\'Abri 47. Fais-y un tour, puis retourne voir Basile : « J\'ai vu ce qu\'il y a sous la trappe. »',['BOBASIL'])],
 [('« C\'est un abri. Des gens y vivent, et ils vous étudient depuis des générations. »','100 $, 300 XP, karma +15'),
  ('« Rien qu\'un vieux dépôt, complètement vide. [Mentir.] »','50 $, 100 XP, karma -10 ; il faut mentir pour devenir l\'agent de Vasseur')])
q('679','Les remèdes de Ferdinand','Nino, ou Marcel',[
 ('Demande à Nino : « C\'est qui, ce caravanier qui te donne des remèdes ? » (ou écoute les histoires de Marcel, aux Rivets)',['BONINO','BOMARCE']),
 ('Fais avouer Ferdinand. Avec 7 en Perception : « L\'étiquette dit "Abri 47", et la colle est fraîche. » Sinon : Docteur, Discours, ou le bon de livraison que garde Séraphin, à Providence.',['BOFERDI']),
 ('Décide de la suite avec lui.',['BOFERDI'])],
 [('Lui faire peur (Discours, facile) ou lui donner 100 $','il soigne Josette gratuitement : 250 XP, karma +20'),
  ('Guérir Josette d\'abord, puis « Josette est guérie. Tu peux remballer tes poudres. »','250 XP, karma +10'),
  ('« On partage moitié-moitié, et je n\'ai rien entendu. »','150 $, 150 XP, karma -20'),
  ('Le dénoncer à Vasseur : « Ferdinand revend les remèdes que vous lui donnez. »','150 XP')])
q('691','La toux de Josette','Josette, Ferdinand ou l\'infirmerie',[
 ('Josette tousse à cause d\'un produit de l\'abri. L\'infirmière Solène (abri, niveau 1) peut faire le remède, mais il lui faut une moisissure grise : « Josette tousse à cause d\'un produit de l\'abri. Vous le saviez ? » Le frère Lambert, au bunker, peut aussi le faire.',['BOSOLEN','BOINFIR']),
 ('Va à Bonne-Entente. À deux pas du puits, une trappe en acier descend dans la station 61.',['trappe_bonne_entente']),
 ('Prends la bonne souche, grise et épaisse comme une fourrure, au fond de la galerie. Les autres bacs ne servent à rien. Attention au gaz et aux bêtes.',['souche']),
 ('Rapporte-la à Solène ou à Lambert : tu reçois le remède (600 XP).',['BOSOLEN','BOINFIR']),
 ('Donne-le à Josette : « Buvez ça. C\'est le vrai remède, cette fois. »',['BOJOSET'])],
 [('Josette guérit','350 XP, karma +25')],'Garde une dose si tu veux aussi soigner Lazare ou les malades de Providence.')
q('661','Dire la vérité à Firmin','Iris, quand elle voyage avec toi',[
 ('Iris a écrit les rapports qui ont fait descendre Léo. Quand elle te demande quoi faire : « Je lui dirais la vérité. »',['BOIRIS']),
 ('Amène-la chez Firmin : « Il y a là quelqu\'un qui voudrait te parler. »',['BOFIRMI']),
 ('Reviens le voir plus tard, « Et Iris ? Tu veux bien la revoir ? », puis avec elle : « Iris est là. Elle a apporté les neuf pages. »',['BOFIRMI'])],
 [('Elle avoue','800 XP, karma +20'),('Il lit les neuf pages','1000 XP, karma +10'),('« Ne dites rien. Ca vous soulagerait plus que lui. »','300 XP, et la quête s\'arrête là')])
q('654','Les morts d\'Anselme','Anselme, le fossoyeur (Rivets)',[
 ('Anselme perd ses morts : « Je m\'en occupe. Vous avez une piste ? »',['BOANSEL']),
 ('Regarde la brouette, en haut de la rue : il y a une botte et un torchon de cuisine dedans. Retourne le dire à Anselme.',['brouette']),
 ('Les morts finissent en brochettes chez Bertille. Va lui parler, ou dénonce-la.',['BOBERTI','BOANSEL'])],
 [('La dénoncer à Anselme','150 $, 500 XP, karma +10'),
  ('Lui trouver du gecko : demande à Onésime, au Tribut, puis « Le Tribut peut te livrer vingt geckos par mois, contre des clous et une chaise. »','700 XP, karma +25'),
  ('La convaincre de servir du rat (Discours)','600 XP, karma +20'),
  ('« Donne-moi trois cents dollars, et je n\'ai rien vu. »','300 $, 200 XP, karma -30')])
q('653','Blaise, la goule','Simone, sa voisine (Rivets)',[
 ('Simone veut qu\'il parte : « Et vous voulez qu\'il s\'en aille, c\'est ça ? »',['BOSIMON']),
 ('Va parler à Blaise, puis choisis.',['BOBLAIS'])],
 [('« C\'est parce que vous brillez la nuit. », puis à Simone : « A la Fosse, les gens paieraient pour avoir une rue éclairée. »','il devient le lampadaire : 100 $, 500 XP, karma +20'),
  ('« Vos clients sont toujours en vie, à Neuf-Cents. » (si tu connais les goules de Neuf-Cents)','il va les rejoindre : 500 XP, karma +10'),
  ('« Ils me paient pour vous faire partir. Prenez votre valise. »','100 $, 200 XP, karma -20')])
q('635','Le lit de Clovis','Clovis, sous sa tente (Rivets)',[
 ('Clovis attend qu\'un ouvrier meure pour avoir son lit. Parle-lui.',['BOCLOVI']),
 ('Pour la meilleure place, pose d\'abord un cran de sécurité sur une presse de l\'usine, avec la compétence Réparation.',['presse'])],
 [('« La presse a un cran de sécurité, et Odile embauche. »','300 XP, karma +10'),
  ('« Je pourrais parler de vous à la patronne de l\'usine. » (Discours, facile)','400 XP'),
  ('« J\'ai vu une baraque vide, la dernière à gauche. Installez-vous. »','300 XP'),
  ('« Je connais des lits vides, et là-bas, personne ne crie. » (s\'il faut une recrue au bunker)','600 XP, karma +10 ; règle aussi la recrue de la Confrérie'),
  ('« Attendez. Quelqu\'un finit toujours par crier. »','100 XP')])
q('515','L\'eau de Rosalie','Rosalie, au puits (Rivets)',[
 ('Rosalie vend l\'eau un dollar le seau, parce que la pompe de la rue est en panne.',['BOROSAL']),
 ('Règle le problème à ta façon.',['pompe_rivets'])],
 [('Réparer la pompe toi-même, ou envoyer Hubert, de Neuf-Cents : « La pompe des Rivets est en panne, et ils n\'ont plus d\'eau. »','400 XP, karma +10 avec Hubert'),
  ('Devenir son associé pour 100 $, et revenir le lendemain','ta part : 250 $, 200 XP, karma -10'),
  ('« Et l\'usine, elle te laisse vendre l\'eau de la rue ? » (Troc)','Odile prend la moitié : 300 XP')])

page('abri-47','L\'Abri 47','On y entre par la trappe, au fond des galeries de Dernier Boulon. Le badge et l\'ascenseur sont expliqués dans la première quête.')
q('685','Le programme Bon Voisin','l\'abri tout entier',[
 ('**Entrer.** Régis, le garde, t\'envoie voir Brandt. Il faut un certificat de Solène (60 $, un vaccin, ou la compétence Docteur), puis une bonne raison ou de l\'argent pour Brandt : tu as le badge du niveau 2. Pour le niveau 3, demande une audience à Auguste. On peut aussi forcer le lecteur de l\'ascenseur (Crochetage, difficile).',['BOACCUE','BOSOLEN','BOBRAND','BOAUGUS']),
 ('**La console** est l\'armoire noire de la salle de Vasseur, au niveau 3, contre le mur de droite. Bruno donne le mot de passe, « motdepasse2 ». On peut aussi forcer l\'accès (Science).',['console','BOBRUNO']),
 ('**Première validation, technique.** Demande à Bruno : « La console demande votre validation technique. » Tiens la vanne (Réparation), paie 150 $, ou donne-lui le joint de Colas.',['BOBRUNO']),
 ('**Deuxième, le code.** Sur la console, tape 231077 : c\'est la date du dernier message du siège, qu\'on lit dans le courrier.',['console']),
 ('**Troisième, la salle d\'écoute vide.** Demande à Paulin : « Il faudrait que la salle d\'écoute se vide dix minutes. » (Discours ou 100 $), ou débranche les casques depuis la console (Discrétion).',['BOPAULI']),
 ('Choisis la fin dans le menu de la console, ou par une autre voie.',['console'])],
 [('Arrêter le programme (trois validations)','1200 XP, karma +40'),
  ('**Diffuser la vérité** : trois validations et le bilan d\'Auguste (quête [Les quatre rapports](#les-quatre-rapports))','2500 XP et karma +50, ou 3000 XP et karma +60 si Iris parle'),
  ('**Pacte avec Vasseur** : dis la vérité à Basile, convaincs-le d\'être payé, puis va voir Vasseur : « Dernier Boulon accepte de continuer, à condition d\'être payé. » Auguste, son dossier, la Science ou le Discours la décident','300 $, 1500 XP, karma +60'),
  ('**Devenir son agent** : mens à Basile, puis « Vous n\'auriez pas besoin de quelqu\'un à l\'extérieur ? »','500 $ puis un salaire, 700 XP, karma -50'),
  ('**Le coup de Brandt** : donne-lui le dossier de Vasseur, puis accepte','800 $, une arme, 1000 XP, karma -40'),
  ('**Le Protocole 9** (deux premières validations) : tout l\'abri meurt','800 XP, karma -250'),
  ('**Livrer l\'abri à la Confrérie**, ou l\'attaquer avec elle','voir la page du bunker'),
  ('**Voler le Coeur d\'écoute**, demandé par la Confrérie','voir la page du bunker')],
 'Quelle que soit la fin choisie, l\'histoire continue sept jours plus tard. Joue la suite avant de la lire : [voir la suite, énorme révélation](suite.md).')
q('686','La fiole du docteur Corbin','Docteur Corbin (niveau 3)',[
 ('« Vous n\'auriez pas du travail pour moi ? » Il te donne une fiole de Sérénité-7 à verser dans le puits de Dernier Boulon.',['BOCORBI']),
 ('Le puits est à l\'ouest de la ville. À toi de voir.',['puits_boulon','BOBASIL'])],
 [('La verser, puis revenir voir Corbin','300 $, 300 XP, karma -30'),
  ('La donner à Basile : « On m\'a payé pour verser ça dans ton puits. Ca rend les gens contents de tout. »','300 XP, karma +15'),
  ('Mentir à Corbin (Discours) ; c\'est plus facile si tu as truqué le capteur du puits','300 $, 350 XP, karma +10'),
  ('Lui montrer que son étude ne vaut rien : « Vos deux groupes, le traité et le témoin, boivent au même puits. »','750 XP, karma +20'),
  ('La verser dans le café de Vis-à-Vis','700 XP, karma -30 ; voir les lettres anonymes')])
q('687','Le dossier de Vasseur','Brandt (niveau 1)',[
 ('Brandt veut le dossier de Vasseur : « Ca doit pouvoir s\'arranger. Vous paieriez combien ? »',['BOBRAND']),
 ('Il est dans un placard fermé, au niveau 3. Auguste a la clé : rends-lui le journal de Bonne-Entente, ou convaincs-le (Discours, facile).',['armoire_vasseur','BOAUGUS']),
 ('Décide à qui le donner. Célestin, à Vis-à-Vis, peut aussi fabriquer un faux pour 100 $ ou 200 $.',['BOBRAND','BOVASSE','BOCELES'])],
 [('À Brandt, le vrai','400 $, 300 XP'),('À Brandt, le faux','400 $, 450 XP, et tu gardes le vrai'),('À Vasseur, contre 600 $','400 XP'),('À Vasseur, gratuitement','500 XP, karma +5'),('S\'en servir pour obtenir le pacte','voir le programme Bon Voisin')])
q('688','Faire sortir Iris','Iris Delmas (niveau 3)',[
 ('Parle avec Iris jusqu\'à ce qu\'elle se confie, puis demande-lui de partir. Elle refuse d\'abord : voir la quête suivante.',['BOIRIS']),
 ('Quand elle accepte, il faut la rayer du registre : Auguste, Brandt ou Vasseur peuvent le faire.',['BOAUGUS','BOBRAND','BOVASSE']),
 ('Retourne la chercher : « Oui, on y va. »',['BOIRIS'])],
 [('Par Auguste, son grand-père : « Votre petite-fille veut sortir, et il suffirait d\'un tampon. »','400 XP, karma +10'),('Par Brandt ou Vasseur','150 XP'),('Elle te rejoint','400 XP, et une compagne')],
 'Si tu détruis l\'abri avant, elle refuse de te suivre.')
q('662','Pourquoi Iris reste','Iris Delmas',[
 ('« Vous n\'avez jamais eu envie de partir d\'ici, et d\'aller les voir en vrai ? » Elle s\'inquiète de l\'usage de ses rapports.',['BOIRIS']),
 ('Demande à Corbin : « Que faites-vous des rapports d\'Iris Delmas ? » La docteure Edmée a un double. Tu reçois la fiche.',['BOCORBI','BOEDMEE']),
 ('Rapporte-la à Iris : « J\'ai vu à quoi servent vos rapports. »',['BOIRIS'])],
 [('« [Lui donner la fiche.] C\'est grâce à votre rapport qu\'ils ont choisi Léo. »','500 XP, karma +10'),('« [Lui donner la fiche.] On s\'est servi de vos rapports. Vous ne pouviez pas savoir. »','350 XP'),('Lui mentir','200 XP, karma -10')])
q('689','Les brochettes de Paulin','Paulin, le cuisinier (niveau 3)',[
 ('Il veut trois iguanes en brochette : « Trois iguanes en brochette, c\'est entendu. »',['BOPAULI']),
 ('On en trouve chez Bertille, aux Rivets, et ailleurs dans le jeu.',['BOBERTI']),
 ('Rapporte-les-lui.',['BOPAULI'])],
 [('« Voilà trois iguanes en brochette. Ils sont encore tièdes. »','200 $, 250 XP'),
  ('« J\'ai de l\'iguane des profondeurs. [Lui vendre des rats de la cave.] » (Discours, facile)','200 $, 350 XP'),
  ('Faire livrer Bertille, si elle ne cuisine plus de morts : « Quarante-trois repas, livrés sous l\'usine. Ca t\'intéresse ? »','250 $, 450 XP'),
  ('« Voilà trois brochettes. [Ne pas lui dire qui il y a dedans.] »','200 $, 400 XP, karma -40')])
q('690','Le journal de Bonne-Entente','Auguste, archiviste (niveau 2)',[
 ('Demande-lui : « En délibérant tout seul, vous n\'avez jamais eu un doute sur un dossier ? », puis « Je peux aller voir sur place, si vous voulez. »',['BOAUGUS']),
 ('Le journal est chez Moïse, le dernier habitant de Bonne-Entente. Il le donne contre 300 $, une promesse (vraie, si tu as la clé de sa chambre par Vasseur), ou un appel à ses morts (Discours). Narcisse, au cimetière, le vend 60 $.',['BOMOISE','BONARCI']),
 ('Rapporte-le à Auguste : « J\'ai trouvé le journal de l\'observateur de Bonne-Entente. »',['BOAUGUS'])],
 [('À Auguste','700 XP, karma +20, et la clé du placard de Vasseur'),('À Vasseur, pour 700 $','300 XP, karma -30')])
q('663','Les quatre rapports','Auguste, après le journal',[
 ('« Et les autres villages, vous savez ce qu\'on leur a fait ? » Il lui manque deux rapports.',['BOAUGUS']),
 ('Celui de Vis-à-Vis est chez Célestin, le facteur.',['BOCELES']),
 ('Celui de Providence est chez Séraphin : 300 $, ou plus malin.',['BOSERAP']),
 ('Rapporte les deux à Auguste : il te donne le **bilan**.',['BOAUGUS'])],
 [('Le lire à la console, à tous les villages','voir le programme Bon Voisin'),('Le vendre à Vasseur, 1500 $','600 XP, karma -40'),('Le rendre à Auguste après la fin du programme','300 XP')],'Le bilan lui-même rapporte 1200 XP.')
q('637','La querelle des docteurs','Edmée et Octave (niveau 3)',[
 ('Edmée et Octave ont écrit le même article. Écoute les deux.',['BOEDMEE','BOOCTAV'])],
 [('Lire les deux brouillons (Science)','400 XP : ils découvrent qu\'on les a copiés'),('« J\'ai coupé les caisses, et toujours pas de merci. » (après avoir détourné la Manne de Providence)','500 XP'),('Donner raison à l\'un, à l\'autre ou à personne','200 XP')])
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
 ('Pour le sauver, préviens-le, puis demande à Solène : « Il me faut un certificat de décès pour Odilon. Il va très bien. »',['BOSOLEN','BODILON'])],
 [('Le faire partir avec un faux certificat','1000 XP, karma +20'),('Lui conseiller de tout déclarer appliqué','1300 XP, karma +15'),('Le tuer discrètement (Réparation ou Docteur), puis toucher la prime','800 $, 1400 XP, karma -50'),('Après l\'avoir sauvé, faire croire à sa mort (Discours, très difficile)','800 $, 800 XP')])
q('98','La peinture grise','Bruno (niveau 3)',[
 ('« Il vous manque quelque chose, ici ? » Il n\'a plus de peinture grise.',['BOBRUNO']),
 ('De la poudre grise dort dans les fûts de la station 61, sous Bonne-Entente. Firmin, lui, vend du pigment jaune, 150 $.',['futs','BOFIRMI']),
 ('Rapporte ce que tu as trouvé à Bruno.',['BOBRUNO'])],
 [('La poudre grise','200 $, 900 XP, karma -5'),('Le jaune','100 $, 1100 XP, karma +5'),('Refaire le joint pour ne plus jamais repeindre (Réparation, très difficile)','1400 XP, karma +10')])

page('suite','L\'Abri 47-B','Sept jours après la fin du programme, une enveloppe grise apparaît dans ton inventaire. L\'ascenseur de l\'Abri 47 a alors un quatrième bouton.')
q('90','Le quatrième bouton','le siège de Vault-Tec',[
 ('Dans l\'ascenseur de l\'Abri 47 : « [Le quatrième bouton. Il n\'était pas là hier.] », puis « [Appuyer.] »',['ascenseur']),
 ('**Niveau 4.** Le chef de dortoir, la goule qui brille, a la clé. Elle dort dans la chambre du coin, tout au fond à gauche.',['BOCHEFD']),
 ('**Niveau 5.** Au bout du couloir, derrière la vitre brisée, un seul pupitre est allumé. Reprends « Le dernier. Il porte ton nom. » Une mauvaise réponse blesse et bloque jusqu\'au lendemain.',['pupitre']),
 ('**Niveau 6.** Lis le terminal de la salle de pause : il donne le nom de l\'absent. Va ensuite dans la salle vitrée et vote au nom de Paul Vernier : « Contre. » On peut aussi se battre.',['terminal_pause','BOSERVI']),
 ('**Niveau 7.** Le faux Basile a la clé à la ceinture. Parle-lui, et choisis « [Ne pas répondre.] » Si tu réponds, tout l\'étage attaque.',['BOFIGBA']),
 ('**Niveau 8.** Dans la salle de lecture, le Directeur. Arrête d\'abord les trois pompes, sinon il se soigne. Il y a une façon de le vaincre avec des mots : pose-lui la question que personne ne lui a jamais posée.',['BODESTI','pompes']),
 ('Assieds-toi devant l\'écran, derrière lui, et choisis le sort des quatre villages. « [Demander à l\'écran quels villages te croiraient.] » t\'aide à décider.',['valves'])],
 [('**Le micro** : chaque village se sauve s\'il t\'aime assez','réputation 15 à Dernier Boulon, 5 à Bonne-Entente, 5 chez les Pairs et chez les Impairs, 10 à Providence ; 5000 XP'),
  ('**T\'asseoir** : les quatre sont sauvés','« Comment allez-vous ? » : karma +30 ; « Continuez. » : 2000 $, karma -40 ; 4000 XP'),
  ('**Appeler celui qui tient l\'abri**','les quatre sont sauvés ; impossible après le Protocole 9 ; 3500 XP'),
  ('**Sacrifier un village**','les trois autres vivent ; karma -20 à -50 ; 3000 XP')],'À chaque refus de la cabine, tu peux forcer son panneau en Réparation ou en Science. C\'est difficile.')
q('447','Classeur 9','un robot, au niveau 5 (devient un compagnon)',[
 ('Sa chenille est coincée dans un tiroir. Dégage-la (Réparation, plus facile avec des outils) ou relance son programme (Science).',['BOCLASS']),
 ('Propose-lui de partir : il attend sa relève. Auguste peut signer l\'ordre : « Sous cet abri, un robot attend qu\'un archiviste signe sa relève. »',['BOAUGUS']),
 ('Donne-lui l\'ordre : « J\'ai votre ordre de relève. Il est signé par un archiviste. »',['BOCLASS'])],
 [('Avec l\'ordre d\'Auguste','900 XP, karma +10'),('Lui dire que le siège ne répondra plus, après avoir vaincu le Directeur','700 XP'),('Imiter un directeur (Discours, très difficile)','900 XP, karma -5'),('Vider sa mémoire (Science)','700 XP, karma -10'),('Il te suit','500 XP')])

page('vis-a-vis','Vis-à-Vis et le Zéro','Deux moitiés de village de chaque côté d\'une route : les Pairs et les Impairs. Le Zéro est le quartier d\'à côté, à droite de la carte.')
q('666','Les lettres anonymes','Hortense ou Célestin',[
 ('Hortense serre un papier dans la main : « C\'est quoi, ce papier que vous serrez dans la main ? »',['BOHORTE']),
 ('Rassemble au moins deux preuves : Firmin, à Dernier Boulon (« Qui est-ce qui t\'achète de l\'encre, à Vis-à-Vis ? ») ; Achille (« Vous aussi, vous recevez des lettres ? ») ; Perpétue, au puits, à propos des suspects.',['BOFIRMI','BOACHIL','BOPERPE']),
 ('Accuse Célestin, le facteur, ou dénonce-le à Hortense.',['BOCELES','BOHORTE'])],
 [('« Célestin, le facteur. J\'ai de quoi le prouver. »','700 XP'),('Obtenir ses aveux','200 XP, et un faussaire bien utile'),('Réconcilier tout le monde contre Providence, chez Achille','1200 XP, karma +10'),('Se taire contre 200 $','250 XP, karma -15'),('Verser la fiole de Corbin dans le café du jeudi','700 XP, karma -30')])
q('652','La séparation de Zoé et Zéphyrin','Zoé (le Zéro)',[
 ('« Je peux passer chez Hortense et chez Achille, si vous voulez. »',['BOZOE']),
 ('Hortense paie 150 $ : « Zoé quitte son Impair, et elle a besoin d\'argent. »',['BOHORTE']),
 ('Achille aussi : « Zéphyrin quitte sa Paire, et il a besoin d\'argent. »',['BOACHIL']),
 ('Retourne voir Zoé.',['BOZOE'])],
 [('« Voilà la récolte : deux cents pour vous, cent pour moi. »','500 XP, karma +10, et 100 $ pour toi'),('Tout garder','300 $, 200 XP, karma -15')])
q('651','Les deux prisonniers de Malor','Malor, esclavagiste (le Zéro)',[
 ('Malor garde Odette et Denis dans une cage. Parle-lui du prix.',['BOMALOR','BOODETT','BODENIS']),
 ('Hortense et Achille peuvent payer 300 $ et 301 $ si tu leur en parles.',['BOHORTE','BOACHIL']),
 ('Libère-les.',['BOMALOR'])],
 [('« Leurs voisins les rachètent, et ils s\'excusent. [601 $] »','900 XP, karma +35'),('« Je prends les deux. Ouvre la cage. [601 $] » (400 $ si tu es esclavagiste)','700 XP, karma +30'),('Voler la clé, dévisser la charnière (Pièges), monter son associé contre lui ou lui faire peur (Discours)','700 XP, karma +15 à +30'),('Le combattre','possible, mais dangereux')])
q('634','La quatrième botte','Anicet ou Léonie',[
 ('Trois frères, côté impair, ont trois bottes. La veuve Léonie, en face, a la quatrième sur sa table.',['BOANICE','BOLEONI']),
 ('Obtiens la botte : 80 $, Vol (facile), ou arrange-les entre eux.',['BOLEONI']),
 ('Pour contenter tout le monde, demande une cinquième botte à Anselme, aux Rivets.',['BOANSEL']),
 ('Retourne voir Anicet.',['BOANICE'])],
 [('Cinq bottes : « J\'ai la botte de la veuve, et une autre que m\'a donnée le fossoyeur. Ca vous en fait cinq. »','700 XP, karma +15'),('Leur donner la quatrième','400 XP'),('Convaincre la veuve de les accueillir (Discours)','400 XP'),('Leur vendre 60 $','200 XP')])
q('514','On est sept','Gédéon (le Zéro)',[
 ('« Vis-à-Vis » n\'aime pas les chiffres impairs. Aide Gédéon à ne plus être sept : fais compter le chien, ou inscris-toi.',['BOGEDEO']),
 ('**Reviens deux jours plus tard** : Casimir est là, avec une corde et deux hommes.',['BOCASIM'])],
 [('« Votre filleul Zéphyrin vous invite à rester dîner. » (si tu en as parlé à Zéphyrin)','900 XP, karma +25'),('Tirer la corde (Corps à corps)','800 XP, karma +15'),('Le retourner (Discours) ou couper la corde (Vol)','700 XP, karma +15'),('Demander l\'avis du chien','500 XP, karma +10'),('Payer 150 $','400 XP, karma +10'),('Livrer deux habitants','300 $, karma -40')])

page('providence','Providence et les Pas-Encore','Un village riche qui reçoit tout, et, sur la colline, ceux qui attendent d\'y entrer.')
q('669','La Manne','Dame Félicité',[
 ('« Mais qui vous donne toutes ces belles choses ? »',['BOFELIC']),
 ('Séraphin, au magasin, a du cuivre au poinçon de Dernier Boulon.',['BOSERAP']),
 ('La Manne est une grosse armoire, dans la rue. Lis son registre, puis règle l\'aiguille.',['manne'])],
 [('« [Régler l\'aiguille sur Dernier Boulon.] »','800 XP, karma +15'),('« [Régler l\'aiguille sur Vis-à-Vis.] »','800 XP'),('« [Arracher le cadran.] »','500 XP')],'Deux jours plus tard, Providence n\'a plus de caisses : fais ses autres quêtes avant.')
q('668','Les malades','Lazare, au bord de Providence',[
 ('Lazare tousse, et on l\'a chassé.',['BOLAZAR']),
 ('Il faut un remède : voir la toux de Josette. Félicité est malade aussi : « Mais vous toussez, vous aussi. »',['BOSOLEN','BOFELIC'])],
 [('Le donner à Félicité si elle reprend Lazare (Discours ou Docteur)','700 XP, karma +25'),('Trouver une place à Lazare chez Zoé, au Zéro','600 XP, karma +25'),('Soigner Lazare','400 XP, karma +25'),('Vendre le remède à Félicité, 600 $','300 XP, karma -5')])
q('727','Le bouton du maire','Fulgence, le maire',[
 ('Il lui manque un bouton, la veille du vote.',['BOMAIRE']),
 ('Achille, à Vis-à-Vis, a le même sur sa veste. Lazare connaît un secret sur ce costume. Félicité peut faire élire le costume tout seul.',['BOACHIL','BOLAZAR','BOFELIC'])],
 [('« Je vous ai trouvé un bouton en cuivre, d\'avant-guerre. »','700 XP, karma +5'),('« Lazare m\'a parlé de la caisse, et du trou sous la poche. »','400 $, 500 XP, karma -10'),('« Dame Félicité est d\'accord pour élire le costume, sans vous. »','350 XP, karma +5'),('« Dites donc que ce bouton, vous l\'avez donné à un pauvre. » (Discours)','350 XP')])
q('378','Devenir quelqu\'un','Dame Félicité',[
 ('« Comment devient-on quelqu\'un, à Providence ? » Il faut réunir trois offrandes de 60 $ : Séraphin, le maire et Honorine.',['BOFELIC','BOSERAP','BOMAIRE','BOHONOR']),
 ('Rapporte-les : « Voilà les trois offrandes. Le compte y est. »',['BOFELIC']),
 ('Le dimanche, fais la lecture. Règles : ne jamais remercier le Ciel, ne pas parler des pauvres, **finir par « nous »** : « Dimanche, les caisses étaient à l\'heure. Nous aussi. », et à la fin « "Et si tout cela était parfait, c\'est que nous étions là." »',['BOFELIC']),
 ('On t\'offre la chaise d\'Evariste.',['BOFELIC'])],
 [('T\'asseoir','1200 XP, trois super stimpaks, karma -20 ; Evariste finit dans la file'),('Refuser','1000 XP, karma +20'),('« Et si on ajoutait une treizième chaise ? » (8 en Charisme)','1300 XP, karma +15')],
 'Offrandes : 600 XP. Lecture : 1200 XP.')
q('94','Des pillards très polis','Fulgence, le maire',[
 ('« Je m\'occupe de la défense. »',['BOMAIRE']),
 ('Prépare-toi : poser des pièges (Pièges), former les policiers (Discours), prendre la cloche (si tu as fait la lecture). Chaque préparation enlève deux attaquants.',['BOMAIRE','BOPOLIC']),
 ('« Providence est prête. On attend qui vous savez. » Sors, et repousse l\'attaque.',['BOMAIRE'])],
 [('Victoire','500 $, 900 XP, karma +10, plus 300 à 400 XP par préparation'),('Leur envoyer 400 $','500 XP')])
q('95','La caisse de sucre','Honorine',[
 ('Une fois que tu connais la Manne : « Vous surveillez les caisses, vous aussi ? »',['BOHONOR']),
 ('Interroge Barnabé (aux Pas-Encore), Séraphin et le brigadier Hilaire : « Vous avez quelque chose de blanc, sur vos bottes. »',['BOBARNA','BOSERAP','BOHILAI']),
 ('Donne un nom à Honorine.',['BOHONOR'])],
 [('Hilaire, avec deux indices (le vrai coupable)','1400 XP, karma +15'),('Accepter l\'argent d\'Hilaire : « J\'aime beaucoup les fleurs. »','450 $, 500 XP, karma -20'),('Séraphin','100 XP, karma -5'),('Barnabé, qui n\'a rien fait','100 XP, karma -25')])
q('650','La Réserve qui n\'ouvre jamais','Agathe, numéro 4 (Pas-Encore)',[
 ('« Et personne n\'a jamais essayé la poignée ? »',['BOAGATH']),
 ('« [Aller tourner la poignée devant elle.] » La porte n\'est pas fermée.',['BOAGATH']),
 ('Choisis ce que tu en fais, avec Agathe ou Dame Charité.',['BOAGATH','BOCHARI'])],
 [('Charité ouvre elle-même : « Faites-le. Et enlevez aussi l\'autre gant. »','700 XP, karma +25'),('Le crier à toute la file','400 XP, karma +15'),('Se taire contre 60 $','200 XP, karma -5')],'La découverte rapporte déjà 300 XP.')
q('649','Un pauvre trop propre','Dame Charité (Pas-Encore)',[
 ('« Je vais voir ce que je peux salir. »',['BOCHARI']),
 ('Parle à Barnabé.',['BOBARNA'])],
 [('« Faites-les payer. Dix dollars la visite. »','150 $, 500 XP, karma +5'),('« Partez d\'ici. A l\'usine de Dernier Boulon, on se salit, mais on est payé. »','400 XP, karma +15'),('« C\'est ça, ou elles ne donneront plus rien. Voilà de la boue. »','150 $, 200 XP, karma -15')])
q('297','Le numéro 3','Placide, numéro 2 (Pas-Encore)',[
 ('Le numéro 3 de la file est mort debout. Personne ne veut le dire.',['BOPLACI','BODEBOU']),
 ('Anselme, le fossoyeur des Rivets, peut venir le chercher : parle-lui du mort debout.',['BOANSEL']),
 ('Reviens voir Placide.',['BOPLACI'])],
 [('« Quelqu\'un de la famille est venu chercher le numéro 3. »','600 XP, karma +20'),('« [L\'emmener cette nuit, sans que personne le voie.] » (Discrétion)','400 XP'),('« Un mort, ça se déclare. Je vais prévenir Dame Charité. »','200 XP'),('« Laissez-le où il est. Il attend mieux que vous tous. »','100 XP')])

page('peage','Le Péage','Les Imprévus, des pillards sous contrat, tiennent la route et donnent des reçus. La console de l\'abri, ou une rencontre, révèle l\'endroit.')
q('665','Trois mois de salaire','La capitaine Prudence',[
 ('« Et l\'abri, il vous paie bien ? » On leur doit 900 $.',['BOPRUDE']),
 ('Réclame l\'argent à Brandt ou à Vasseur, dans l\'abri. Carmin, au Relais, peut aussi racheter la dette.',['BOBRAND','BOVASSE','BOCARMI']),
 ('Rapporte-le : « Voilà les neuf cents dollars qu\'on vous devait. »',['BOPRUDE'])],
 [('Leur donner les 900 $','700 XP, karma +10'),('Tout garder : « L\'abri refuse de payer. [Garder l\'argent.] »','900 $, 200 XP, karma -10'),('Laisser Brandt les payer en bouteilles de Sérénité-7','500 XP, karma -10')])
q('648','La première attaque de Colin','Colin, apprenti pillard',[('Colin essaie de te détrousser. Aide-le.',['BOCOLIN'])],
 [('« [Lever les mains et lui donner 10 $.] »','250 XP, karma +5'),('« Tu sais que la Confrérie recrute ? Elle fournit l\'armure. » (si Hautmont cherche une recrue)','400 XP ; règle aussi la recrue'),('Lui voler son pistolet (Vol, facile)','300 XP, karma -5')])
q('639','L\'homme au poteau','Fulbert, attaché au poteau',[
 ('Fulbert a eu trois rappels. **Il est exécuté au bout de quelques jours** : ne traîne pas.',['BOPOTEA']),
 ('Négocie avec Prudence, ou coupe la corde.',['BOPRUDE'])],
 [('Lui trouver un patron : demande à Firmin, puis « Il a un patron, maintenant. Voilà son avance. [150 $] »','600 XP, karma +25'),('« [Couper la corde pendant qu\'ils comptent la file.] » (Discrétion, difficile)','600 XP, karma +15'),('Payer 150 $','400 XP, karma +20'),('Prouver l\'erreur de nom (Discours) : un autre prend sa place','500 XP, karma -10'),('Regarder','150 XP, karma -30')])
q('351','Les trois signatures','Sidonie (devient une compagne)',[
 ('« Donnez-moi ces reçus. Je les ferai signer. »',['BOSIDON']),
 ('**Léonie**, à Vis-à-Vis : rapporte-lui l\'autre botte de son mari, que Sidonie garde, ou convaincs-la.',['BOLEONI']),
 ('**Anselme**, aux Rivets : retrouve le nom de l\'homme à l\'harmonica, Fernand, ou examine le corps (Docteur).',['BOANSEL']),
 ('**Ginette**, à Neuf-Cents : bois le verre de Gustave (7 en Endurance), va chercher Monsieur Pradel, ou convaincs-la.',['BOGINET','BOPRADE']),
 ('Rends les reçus, puis règle son départ avec Prudence : 300 $, du Troc, ou l\'argent des salaires.',['BOSIDON','BOPRUDE'])],
 [('Trois vraies signatures','900 XP, karma +10'),('Trois fausses, par Célestin, 150 $ (puis un mensonge, Discours)','300 XP, karma -10'),('Elle te suit','500 XP')])

page('bunker','Le bunker de la Confrérie et le Tribut','Le Tribut est le village en surface. Le bunker est en dessous. La patrouille en armure, au nord de Dernier Boulon, en indique la place.')
q('376','Entrer dans le bunker','Gontran, devant la porte',[
 ('« Qu\'est-ce qu\'ils vous ont pris, ces pillards ? » Trois lieux apparaissent sur ta carte du monde.',['BOINITI']),
 ('**La station Sans-Plomb** : tue tout le monde, puis prends le calculateur de tir dans le coffre.',['coffre_poste1']),
 ('**La Casse** : le régulateur de froid.',['coffre_poste2']),
 ('**La Ferme morte** : l\'émetteur.',['coffre_poste3']),
 ('Rends les trois à Gontran.',['BOINITI'])],
 [('Les trois objets','300 $, 1000 XP et un cadeau pour chacun, puis 1500 XP'),
  ('**L\'autre voie**, l\'ancienne épreuve : le coffre de la dernière maison de Bonne-Entente (code **61**, le nombre de tombes), puis Ginette, à Neuf-Cents, puis les candidats recalés devant la porte','600 + 1200 + 800 XP')],
 'Le dernier survivant de chaque poste porte la clé du coffre. Tuer Carmin compte pour un des trois.')
q('672','La Confrérie cherche un abri','Le paladin Durance',[
 ('Durance est avec sa patrouille, puis au bunker. Il ne traite, une fois le Conseil au courant, qu\'avec quelqu\'un d\'accrédité.',['BOPALAD']),
 ('Pour voler le Coeur d\'écoute à la console de l\'abri : Pièges ou Réparation, ou une coupure de courant achetée à Gaspard.',['console','BOGASPA'])],
 [('Lui donner l\'adresse de l\'abri','1000 $, une arme, 1000 XP, karma -30'),('« J\'ai mieux que l\'adresse : voici leur Coeur d\'écoute. »','1200 $, 1200 XP, karma -10'),('L\'envoyer creuser à Bonne-Entente (Discours ou Réparation)','700 XP, karma +10'),('« J\'ai mieux : une caisse Vault-Tec, encore sous scellés. »','500 $, 1000 XP, karma +20'),('Le trahir, d\'accord avec Vasseur','1000 $, une arme, 1200 XP, karma -20'),('Apporter le vote du Conseil : on n\'enfonce plus les portes','1200 XP, karma +25'),('Prendre l\'abri d\'assaut','karma -100')])
q('375','Les Portes et les Fenêtres','L\'Ancien Hautmont (niveau 2)',[
 ('Durance t\'envoie te faire accréditer. Il faut quatre voix, ou trois dont celle d\'Aldric.',['BOANCIE']),
 ('**Berthe** : règle la brahmine manquante, ou 300 $, ou Troc.',['BOARMUR']),
 ('**Guibert** : bats sa meilleure recrue, ou repousse l\'attaque du Tribut.',['BOINSTR']),
 ('**Mélisande** : rends la relique 213, ou Science.',['BOMELIS']),
 ('**Ysolde** : répare quelque chose devant elle, ou la pompe du village.',['BOYSOLD']),
 ('**Aldric** : rapporte les mots de Josse, un ordre de Durance, ou Discours (très difficile).',['BOPATRO','BOBRULE']),
 ('Retourne voir Hautmont, puis décide de l\'avenir du bunker.',['BOANCIE'])],
 [('Être élu','900 XP'),('Une fausse lettre d\'Auguste','500 XP, karma -10'),('**Les Fenêtres** : ouvrir (avec Ysolde ou Mélisande)','1500 XP, karma +30'),('**Les Portes** : fermer (avec Aldric ou Berthe)','600 $, 1200 XP, karma -25')])
q('645','La relique 213','Scribe Mélisande (niveau 2)',[
 ('« J\'ouvrirai l\'oeil. Et le nez. » C\'est un grille-pain.',['BOMELIS']),
 ('Colas, au niveau 1, sent le pain grillé. Hubert, à Neuf-Cents, peut en donner un autre.',['BOCOLAS','BOHUBER'])],
 [('Le rendre à Mélisande','250 $, 500 XP'),('« Gardez-le. Mais pensez à ouvrir une fenêtre. »','500 XP, karma +10')])
q('644','Une recrue','L\'Ancien Hautmont',[
 ('« Vous n\'êtes plus très nombreux, dans ce bunker. »',['BOANCIE']),
 ('Recrute Colin, au Péage, ou Clovis, aux Rivets.',['BOCOLIN','BOCLOVI']),
 ('Reviens voir Hautmont.',['BOANCIE'])],[('Une recrue','300 $, des munitions, 600 XP')])
q('638','Le coup de soleil','Frère Lambert (niveau 1)',[
 ('Josse a le dos brûlé. « Qui vous a brûlé comme ça ? »',['BOINFIR','BOBRULE'])],
 [('Le soigner (60 % en Docteur)','700 XP, karma +15'),('Le baume de Solène, à l\'infirmerie de l\'abri','700 XP, karma +15'),('Donner un super stimpak','500 XP, karma +15'),('Faire revoter le Conseil : « [Te glisser derrière le fauteuil de Taillefer et parler à sa place.] » (Discrétion)','800 XP, karma +15'),('Vendre l\'histoire à Vasseur','600 $, 400 XP, karma -10')])
q('171','La patrouille disparue','L\'Ancien Hautmont, ou le frère Anselin lui-même',[
 ('« Tout le monde est rentré, chez vous ? » Trois frères sont descendus sous Bonne-Entente.',['BOANCIE']),
 ('Descends dans la station 61, par la trappe de Bonne-Entente. Anselin, le dernier, est au fond de la galerie.',['trappe_bonne_entente','BOFREAN']),
 ('Examine son col (Docteur) : il est contaminé. Un remède le soigne. Conduis-le ensuite **jusqu\'à l\'échelle**.',['BOFREAN','echelle_station']),
 ('Annonce la nouvelle à Hautmont.',['BOANCIE'])],
 [('Le ramener','500 $, deux super stimpaks, 900 XP, karma +10 ; +700 XP si tu l\'as soigné'),('Le laisser là','500 XP, karma -5, puis 200 $ et 500 XP')],'Le ramener sans le soigner a des suites, quelques jours plus tard.')
q('239','La relique 214','Scribe Mélisande',[
 ('« Il y a une voix qui vient de vos étagères. »',['BOMELIS']),
 ('Réponds à la machine : « Le savoir. », puis « Douze. », puis « Oui. Tous les vingt-huit. Le 23 octobre. »',['relique']),
 ('Parle de son sort à Mélisande.',['BOMELIS'])],
 [('L\'envoyer faire l\'école à Vis-à-Vis (Discours, ou si le bunker est ouvert)','1200 XP, karma +10'),('« Et si les élèves venaient ici, la nuit ? »','900 XP')],'Une mauvaise réponse et tu vas au coin jusqu\'au lendemain. Le bon examen rapporte 1000 XP.')
q('495','La brahmine manquante','Onésime, doyen du Tribut',[
 ('« Vous avez l\'air soucieux. C\'est le prochain tribut qui vous inquiète ? »',['BOONESI']),
 ('Ramène une brahmine du Péage, ou trouve dix peaux de gecko.',['BOONESI'])],
 [('Ramener la brahmine','900 XP, karma +10'),('Dix peaux de gecko','500 XP, karma +10'),('Convaincre Berthe d\'en inscrire une fausse (Troc)','300 XP')])

page('relais','Le Relais des Coupe-Route','Loin au sud-est. Onésime, au Tribut, l\'indique.')
q('694','Les caravanes bloquées','Onésime, puis Carmin',[
 ('« Et la Confrérie, elle n\'a pas de quoi se nourrir toute seule ? » Onésime parle des Coupe-Route.',['BOONESI']),
 ('Va au Relais et parle à Carmin.',['BOCARMI']),
 ('Reviens voir Onésime. **Si tu as tué Carmin, ses hommes attaquent le Tribut** : reste te battre.',['BOONESI'])],
 [('Tuer Carmin et repousser la vengeance','300 $, 600 XP, karma +15'),('L\'envoyer piller le Péage : « Au nord, des pillards tiennent un péage, et donnent des reçus. » (Troc)','500 + 500 XP, 150 $'),('Faire tomber le bunker avec une brahmine malade. Carmin demande une preuve : deux super-armures, ou le poste avancé vidé','800 XP, puis 700 $ et une arme, ou 600 $ de Brandt ; karma -40')])
q('97','La troisième colonne','Carmin',[
 ('« Vos deux colonnes, elles tombent toujours juste ? » Il veut l\'itinéraire de Théobald.',['BOCARMI']),
 ('Théobald est au Tribut. Vole-lui la feuille (Vol, difficile), ou préviens-le : « Carmin m\'a envoyé vous la prendre. »',['BOTHEOB']),
 ('Rapporte une feuille à Carmin.',['BOCARMI'])],
 [('La fausse feuille : un piège pour les pillards','600 $, 1400 XP, karma +15'),('La vraie : Théobald meurt','600 $, 700 XP, karma -25')])
q('91','Rémi, page neuf','Théobald (Tribut)',[
 ('« Pourquoi deux assiettes ? » Son fils est prisonnier au Relais. Tu as quatre jours.',['BOTHEOB']),
 ('Rémi est dans le camp des Coupe-Route.',['BOREMIL']),
 ('Paie Carmin, ou fais évader Rémi la nuit, entre 21 h et 5 h.',['BOCARMI','BOREMIL'])],
 [('« Ton père m\'envoie. Suis-moi, et ne chante pas. » (Discrétion, la nuit)','1300 XP, karma +15'),('Payer 600 $, ou 300 $ si tu tombes juste dans ses comptes (528)','900 XP, karma +15'),('Garder l\'argent du père','karma -15')])

page('neuf-cents','Neuf-Cents','La ville des goules. La pétition de Basile l\'indique, entre autres.')
q('643','La pétition','Basile',[
 ('« C\'est quoi, cette feuille couverte de croix ? », puis « Donne, je vais la leur porter. »',['BOBASIL']),
 ('Lis-la à Dolorès, la mairesse.',['BODOLOR']),
 ('Reviens voir Basile.',['BOBASIL'])],
 [('Pousser Hubert à la grève des pompes : « Toute la vallée est en train de signer pour vous chasser. »','300 + 900 XP, karma +20'),('Rapporter la réponse des goules','200 + 600 XP, karma +15'),('Prendre 200 $ et mentir à Basile','300 XP, karma -20')])
q('642','Qui répare la pompe ?','Hubert, réparateur',[
 ('« Et si quelqu\'un leur disait la vérité ? »',['BOHUBER']),
 ('Dis-le à Firmin : « Ce n\'est pas un cousin. C\'est une goule : Hubert, de Neuf-Cents. »',['BOFIRMI']),
 ('Reviens voir Hubert.',['BOHUBER'])],[('La vérité est dite','100 $, une boîte à outils, 700 XP, karma +10')])
q('641','La dame au chapeau vert','Monsieur Quarante-Quatre',[
 ('Il voudrait savoir si la dame du numéro 43 s\'est souvenue de lui.',['BOTICKE']),
 ('Demande à Vasseur, dans l\'abri : « En 2077, une Vasseur est entrée ici avec un chapeau vert. », ou à Blaise, aux Rivets.',['BOVASSE','BOBLAIS']),
 ('Rapporte la réponse.',['BOTICKE'])],
 [('La lettre, le chapeau gardé, ou un mensonge doux','400 XP, karma +15'),('La vérité de Vasseur','400 XP')])
q('640','Quarante-trois lits','Dolorès, la mairesse',[
 ('« Et si de la place se libérait, dans cet abri ? »',['BODOLOR']),
 ('**Moïse**, à Bonne-Entente, a soixante et un lits vides. **Vasseur** peut aussi reconnaître les reçus.',['BOMOISE','BOVASSE']),
 ('Reviens voir Dolorès.',['BODOLOR'])],
 [('« Je vous ai trouvé soixante et un lits, à Bonne-Entente. »','1100 + 300 XP, karma +35 ; les goules déménagent vraiment'),('Par Vasseur','900 XP, karma +15'),('L\'abri est ouvert : les laisser entrer','900 XP, karma +25'),('Leur vendre l\'abri une deuxième fois','600 $, 500 XP, karma -30')])
q('636','Le divorce','Hector et Hermine',[
 ('Mariés depuis 2077, ils veulent un tampon.',['BOHECTO','BOHERMI']),
 ('Auguste, dans l\'abri : « Deux goules de Neuf-Cents veulent divorcer. » Ou le maire de Providence, qui coupe des rubans.',['BOAUGUS','BOMAIRE']),
 ('Rapporte-leur le papier ou le ruban.',['BOHECTO'])],
 [('Le ruban du maire','600 + 200 XP, karma +10'),('Le tampon d\'Auguste','500 XP'),('Les convaincre de rester (Discours)','300 XP'),('« Officiellement, vous êtes morts tous les deux en 2077. Votre mariage est donc terminé. »','300 XP')])

page('church-city','Church-City','À l\'est. Rosalie, aux Rivets, en parle. Une église, dix fidèles, et une cabine de police bleue.')
q('695','La Cabine','Frère Horace et Soeur Clémence',[
 ('Horace attend le Docteur. Clémence voudrait mesurer le dedans.',['BOHORAC','BOCLEME']),
 ('Ouvre la Cabine. Tibère, le bedeau, a toujours eu la clé.',['BOTIBER']),
 ('Décide avec Clémence ce qu\'on raconte.',['BOCLEME'])],
 [('« Vas-y, dis-leur la vérité. »','500 XP, et le village se divise'),('« Attends. Et si on leur disait plutôt que c\'est immense ? » (Discours)','100 $, 500 XP, karma -5'),('« Je n\'ouvrirai pas cette Cabine. Ils ont l\'air heureux comme ça. »','200 XP'),('Devenir le Docteur : compétence Docteur, ou mensonge (Discours)','300 XP')],'Tu peux aussi leur envoyer Octave, le sociologue de l\'abri.')
q('374','Le site 7','Vasseur (Abri 47)',[
 ('Vasseur veut une voix dans la Cabine. Prends le haut-parleur.',['BOVASSE']),
 ('Pose-le dans la Cabine, chez Horace (Réparation).',['BOHORAC']),
 ('Choisis : retourne voir Vasseur, ou montre le fil à Clémence.',['BOVASSE','BOCLEME'])],
 [('Clémence branche le fil à l\'envers','900 XP, karma +20, et la salle d\'écoute de l\'abri se vide'),('« Le haut-parleur est en place, à Church-City. »','800 $, 600 XP, karma -25')])
q('372','Le Docteur de Blandine','Blandine (devient une compagne)',[
 ('Elle attend le Docteur, les chaussures aux pieds.',['BOBLAND']),
 ('Il faut **plus de 120 % en Docteur ou en Science**. Examine-la, ou réponds à ses questions.',['BOBLAND'])],[('Elle te reconnaît','800 XP, karma +5'),('Elle part avec toi','500 XP')],'Elle est forte en science et en armes à énergie, et elle a un pistolet à plasma.')

page('kermesse','La Kermesse','Une fête foraine qui tue pour rire. On ne la trouve qu\'en réunissant les quatre morceaux de son affiche.')
q('446','Les quatre quarts de l\'affiche','Suzon, à Dernier Boulon',[
 ('Suzon s\'est échappée. Écoute-la, ou promets-lui la sécurité : elle donne le premier quart. « Où sont les trois autres morceaux de l\'affiche ? »',['BOSUZON']),
 ('**Pipo** se cache à Neuf-Cents. Débarrasse-le de ses poursuivants, ou convaincs-le (Discours).',['BOPIPOO']),
 ('**Le stand**, sur la route de Vis-à-Vis, est piégé : Pièges, ou un caillou lancé de loin.',['BOTABLO']),
 ('**La Trompette** est à Church-City : bluffe (Discours).',['BOTROMP']),
 ('Le camp apparaît alors sur ta carte. Monsieur Loyal propose des jeux.',['BOLOYAL'])],
 [('**Gagner deux jeux**, puis demander « Les prisonniers. »','2000 XP, karma +40'),('**Le combat** contre toute la troupe','karma pour chaque pillard tué ; libère ensuite chaque prisonnier en lui parlant'),('**Faire sauter le tonneau de poudre**, au bord du camp','2500 XP'),('Prendre la tête de la troupe','karma -300')],
 'Le couteau : vise la corde. Le barillet se joue à la chance. L\'arène est un vrai combat.')
