#!/usr/bin/env python3
"""Ezra Pell, l'armurier de Rose Darkwater (Fabien : il fabrique n'importe quelle munition, contre de l'argent) : une reponse par munition et par quantite, deux quand on n'a pas l'argent. Le texte ecrit a la main est ici aussi.
  python3 tools/armurier.py      -> content/77_armurier.txt"""
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
# page : (objet, prix de la boite, francais, anglais) ; le prix est celui du jeu, plus la facon (la moitie), arrondi
P={'poing':[(29,110,"10 mm à charge creuse","10mm hollow point"),(30,150,"10 mm perforant","10mm armor-piercing"),(360,150,"9 mm","9mm"),(31,75,".44 Magnum à charge creuse",".44 Magnum hollow point"),(111,75,".44 Magnum blindé",".44 Magnum jacketed"),(357,110,"Calibre .45",".45 caliber"),(163,30,"Billes de carabine","BBs")],
'fusil':[(34,300,".223 blindé",".223 jacketed"),('%PERFO',900,".223 perforant à pointe noire",".223 black-tip armor-piercing"),(35,150,"5 mm à charge creuse","5mm hollow point"),(36,180,"5 mm perforant","5mm armor-piercing"),(363,230,"7,62 mm","7.62mm"),(359,900,"4,7 mm sans douille","4.7mm caseless"),(33,230,"14 mm perforant","14mm armor-piercing")],
'rare':[(95,330,"Cartouches de calibre 12","12-gauge shells"),(121,150,"9 mm ancien, pour Mauser","Old 9mm, for a Mauser"),(358,600,"2 mm EC, pour fusil Gauss","2mm EC, for a Gauss rifle"),(361,380,"Aiguilles HN","HN needler cartridges"),(362,450,"Aiguilles HN perforantes","HN armor-piercing needler cartridges"),(14,300,"Roquette explosive","Explosive rocket"),(37,600,"Roquette perforante","Armor-piercing rocket")],
'pile':[(38,600,"Petite cellule énergétique","Small energy cell"),(39,1500,"Cellule à microfusion","Microfusion cell"),(32,380,"Combustible pour lance-flammes","Flamethrower fuel"),(382,380,"Combustible Mk II","Mk II fuel")]}
T='''@ BOEZRAP | Ezra Pell, armurier | Ezra Pell, ammunition maker | Baissez-vous, il y a de la poudre ! | Get down, there's powder in here! | depot | Ezra Pell | Ezra Pell
! Un homme maigre, une loupe relevée sur le front, à qui il manque deux doigts. Ceux qui restent sont très propres. | A thin man with a magnifying lens pushed up on his forehead and two fingers missing. The ones he has left are very clean.
* retour {met}
* accueil
= accueil {met; &EZRFAI:=0; &EZRQTE:=1}
Ne fumez pas. *Il tasse une balle dans sa douille, sans lever les yeux, et il pose la presse.* "Ezra Pell. Rose me loue ce bout de mur. Vous me donnez le calibre et l'argent, je vous donne la boîte. A gauche, c'est la poudre et le plomb. A droite, c'est l'électricité. Je ne mélange jamais." | Don't smoke. *He seats a bullet in its casing without looking up, and lets go of the press.* "Ezra Pell. Rose rents me this piece of wall. You give me the caliber and the money, I give you the box. On the left it's powder and lead. On the right it's electricity. I never mix the two."
= retour {&EZRFAI:=0; &EZRQTE=0?1}
Quel calibre ? *Il a déjà la main sur la presse.* | What caliber? *He already has his hand on the press.*
? {&EAUDEP>=1} Quel calibre ? Pour refroidir le plomb, je prends de l'huile, maintenant. L'eau coûte plus cher que la balle. | What caliber? I cool the lead in oil these days. Water costs more than the bullet does.
% Autre chose ? | Anything else?
+ accueil,retour
- poing {&EZRQTE<5} Des munitions d'arme de poing. | Ammunition for handguns.
- poingc {&EZRQTE=5} Des munitions d'arme de poing. | Ammunition for handguns.
- fusil {&EZRQTE<5} Des munitions de fusil et de mitrailleuse. | Ammunition for rifles and machine guns.
- fusilc {&EZRQTE=5} Des munitions de fusil et de mitrailleuse. | Ammunition for rifles and machine guns.
- rare {&EZRQTE<5} Des cartouches, des aiguilles, des roquettes. | Shells, needles, rockets.
- rarec {&EZRQTE=5} Des cartouches, des aiguilles, des roquettes. | Shells, needles, rockets.
- pile {&EZRQTE<5} Des cellules et du combustible. | Cells and fuel.
- pilec {&EZRQTE=5} Des cellules et du combustible. | Cells and fuel.
- cinq {&EZRQTE<5} Je prends par cinq boîtes. | I'll take five boxes at a time.
- une {&EZRQTE=5} Je prends une boîte à la fois. | I'll take one box at a time.
- doigts {} Comment avez-vous appris ? | How did you learn?
- . {} Je n'ai besoin de rien. | I don't need anything.
= cinq {&EZRQTE:=5}
Par cinq. *Il pousse vers toi une caisse vide.* "Le prix de la boîte ne change pas. On me le demande toujours, alors je le dis avant." | By fives. *He pushes an empty crate toward you.* "The price per box is the same. People always ask, so I say it first."
- retour {iq 0} C'est noté. | Understood.
= une {&EZRQTE:=1}
Une par une. C'est comme ça que je les fais. | One at a time. That's how I make them.
- retour {iq 0} Très bien. | Very good.
= doigts
A l'arsenal de la capitale. On nous demandait mille cartouches par jour, et j'en faisais mille deux cents. *Il montre la place des deux doigts.* "Les deux cents de trop, elles sont là. Maintenant je les compte à voix haute, et je m'arrête quand je me trompe." | At the arsenal in the capital. They wanted a thousand rounds a day out of us, and I made twelve hundred. *He shows you where the two fingers used to be.* "That's where the extra two hundred went. Now I count them out loud, and I stop when I lose count."
- rose {} Et Rose, elle ne craint pas pour son magasin ? | Isn't Rose worried about her store?
- retour {iq 0} C'est plus sûr. | It's safer.
= rose
Elle m'a demandé si ça pouvait sauter. J'ai dit oui. Le précédent avait dit non, alors c'est moi qu'elle a pris. | She asked me if it could blow up. I said yes. The one before me had said no, so I'm the one she took.
- retour {iq 0} C'est logique. | That makes sense.
= sous {&EZRFAI:=0}
*Il compte tes billets avec toi, à voix haute, et il s'arrête avant la fin.* "Il en manque. Je ne fais pas crédit : la poudre non plus." | *He counts your money along with you, out loud, and stops before the end.* "You're short. I don't give credit, and neither does the powder."
- retour {iq 0} Une autre fois. | Some other time.
'''
Q={'poing':("Pour la ceinture. Lesquelles ?","For your belt. Which ones?"),'fusil':("Pour l'épaule. Lesquelles ?","For your shoulder. Which ones?"),'rare':("Celles-là, je les fais à la main, une par une. Lesquelles ?","Those I make by hand, one by one. Which ones?"),'pile':("*Il change de côté, il s'essuie les mains, et il allume l'écran.* \"Dites.\"","*He changes sides, wipes his hands, and switches on the screen.* \"Go ahead.\"")}
F={'poing':("Voilà. Je les ai comptées deux fois. Et avec ça ?","There. I counted them twice. Anything else?"),'fusil':("Voilà. Elles sont encore tièdes. Et avec ça ?","There. They're still warm. Anything else?"),'rare':("Voilà. Ne la faites pas tomber dans le magasin. Et avec ça ?","There. Don't drop it inside the store. Anything else?"),'pile':("Voilà. Si ça siffle, posez-la et partez. Et avec ça ?","There. If it whistles, put it down and leave. Anything else?")}
for n,c in ((1,''),(5,'c')):          # une page par quantite : dix-neuf reponses au plus par page
  for k,l in P.items():
    k+=c; T+='= %s\n%s | %s\n? {&EZRFAI=1} %s | %s\n'%(k,*Q[k[:-1] if c else k],*F[k[:-1] if c else k])
    for pid,price,fr,en in l:
        p=price*n; f=fr+(' : %d $'%p if n==1 else ', cinq boîtes : %d $'%p); e=en+(': $%d'%p if n==1 else ', five boxes: $%d'%p)
        T+='- %s {c>=%d; caps -%d; give %s %d; &EZRFAI:=1} %s | %s\n- sous {x(item_caps_total(dude_obj) < %d)} %s | %s\n'%(k,p,p,pid,n,f,e,p,f,e)
    T+='- retour {iq 0} Rien de tout ça. | None of those.\n'
open(os.path.join(R,'content','77_armurier.txt'),'w',encoding='utf-8',newline='\n').write(T); print('77_armurier.txt',sum(map(len,P.values())),'munitions')
