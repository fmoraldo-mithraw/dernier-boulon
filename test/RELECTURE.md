# Relire les dialogues, réplique par réplique

But : que chaque réponse proposée au joueur soit à sa place **après la phrase qui vient d'être dite**, et que la phrase suivante lui réponde. Les autres contrôles cherchent des fautes ; celui-ci demande de lire.

## 1. Jouer pour savoir ce qui se suit vraiment
Les parties sont guidées : peu de gens par partie (les histoires vont plus loin), et la réponse la moins essayée est prise plus souvent. Tout ce que le joueur déclenche hors dialogue (objet ramassé, monstre tué, pompe réparée, conséquence à retardement) est joué par `world()` dans `verifie.py`, et `absent()` dit à qui l'on ne peut plus parler : **toute nouvelle carte ou conséquence doit y être ajoutée**, sinon ses répliques restent `JAMAIS VUE`.

`python3 test/enchaine.py 240` joue des milliers de parties (cinq processus, quatre minutes) et écrit une fiche par personnage dans `work/enchaine/`. Une réplique et une réponse peuvent être voisines dans le fichier et ne jamais se rencontrer en jeu : la fiche ne montre que les rencontres réelles.

```
== noeud <effets>
   debut {conditions}           la conversation peut commencer ici
   > réponse du joueur          ce qui mène à ce noeud ([rate] : jet manqué)
  B {conditions} variante       ce que le personnage dit alors
  A  phrase par défaut
   - réponse {conditions}<effets> ->noeud sous B    proposée seulement quand la variante B est affichée
```
`JAMAIS VUE`, `JAMAIS` : aucune partie ne l'a rencontré. Ou bien le texte est mort, ou bien `world()` dans `verifie.py` ne sait pas faire arriver l'événement : l'y ajouter. Dans le jeu, les effets d'un noeud passent **avant** le choix de sa variante et de ses réponses : une condition que l'effet du noeud vient de rendre fausse ne passera jamais.

## 2. Lire chaque fiche avec sept questions
Pour chaque noeud, dans cet ordre :
1. **La réplique répond-elle à chacune des lignes `>` ?** Toutes, pas seulement la première : un noeud partagé par trois réponses doit convenir aux trois tons.
2. **La réponse se dit-elle après chacune des variantes qui la montrent ?** Lire A puis la réponse, B puis la réponse. Un « lui », « ça », « là-bas », « et alors ? » doit avoir de quoi parler dans la phrase juste au-dessus.
3. **Le joueur sait-il ce que la réponse suppose ?** Un nom, un lieu, un objet, mais aussi une maladie, une panne, une querelle, une intention. Une condition ou la réplique affichée doit le garantir.
4. **La réponse a-t-elle encore un sens ?** Quête finie, personne morte ou partie, objet déjà donné, abri vide : elle doit disparaître, ou recevoir une autre réplique.
5. **Le personnage sait-il ce qu'il dit ?** Il ne remercie pas d'une chose qu'on ne lui a pas dite, et ne parle pas au présent d'un mort.
6. **Les effets correspondent-ils aux mots ?** On paie quand on dit qu'on paie, on donne ce qu'on dit donner, on n'a rien promis quand on a seulement demandé.
7. **L'anglais dit-il la même chose, et le tutoiement est-il constant ?**

## 3. Juger les soupçons
`work/enchaine/_soupcons.txt` rassemble ce que la machine sait repérer. Ce ne sont pas des fautes, chacun se juge :
- `MORT DIT`, `MORT REPONSE` : on nomme quelqu'un qui est mort ou parti dans cette partie. Le passé convient, le présent non.
- `REDITE` : une réponse qui avait changé l'histoire est encore proposée. Normal pour une question, une boutique ou un combat ; anormal pour une promesse, un don, une nouvelle qu'on annonce.
- `ANNONCE` : une affirmation déjà dite lors d'une conversation précédente, qui ne change rien, et qu'on propose encore. Une nouvelle ne s'annonce qu'une fois : lui donner sa petite variable (`&GUEDIT=0; &GUEDIT:=1`).
- `SORTIE SEULE` : un noeud d'où l'on ne peut que partir. Normal après un marché conclu, un vol, un mort ; sinon ajouter une réponse qui ramène au menu.
- `ACCORD` : « je suis obligé » sans `<^e>`, donc faux pour une joueuse.
- `MUETTE` : variante jamais affichée. `MASQUEE` : une variante plus générale, placée avant, la cache toujours. `IMPOSSIBLE` : l'effet du noeud rend sa condition fausse.

Puis `savoir.py` et `decouverte.py`, qui cherchent les noms et les choses jamais évoqués.

## 3 bis. Ce que la première passe complète a trouvé (décembre 2026, 1 928 noeuds, 120 personnages)
Environ quatre-vingt-dix défauts réels. Les familles, par fréquence, pour savoir où regarder d'abord :
1. **Un accueil particulier cache le menu** (`fini`, `coupe`, `affaire`, `vend`...) : une quête d'un autre personnage qui passe par ici devient impossible, ou au contraire le menu ordinaire réapparaît par une réponse et contredit l'accueil.
2. **Le monde a changé ailleurs** : on parle au présent d'un mort, d'un parti, d'une file dissoute, d'un bunker vide ; on obéit à une dirigeante morte.
3. **Une variante ajoutée plus tard** ne va plus avec les réponses d'en dessous, écrites pour la première phrase.
4. **Deux répliques mènent au même noeud** et il ne répond qu'à l'une (« Il lit la plaquette » alors qu'on n'a montré aucune plaquette).
5. **Le joueur en sait trop** : il cite trois preuves quand la condition en demande deux, il nomme quelqu'un qu'il n'a jamais vu.
6. **Une contradiction de temps ou de nombre** dans la même phrase (« Hier... pendant deux jours »).
7. **Une quête attend quelqu'un qui n'est plus là** : la fermer à l'entrée des cartes (`Orphans` dans `MapScripts.cs`).

## 4. Corriger, puis recontrôler
Corriger d'abord la **condition** (la réponse n'aurait pas dû être là), ensuite la **variante** (le personnage doit dire autre chose), en dernier la phrase. Une correction vaut pour tous les cas semblables. Ensuite : `./build.sh ssl`, `verifie.py 900`, `savoir.py`, `repete.py --corrige`, puis en jeu les parties qui passent par les dialogues touchés.

## 5. Noter ce qui est relu
`python3 test/enchaine.py --relu [SCRIPT...]` écrit l'empreinte de chaque noeud dans `test/relu.txt` (suivi par git). La fois suivante, `python3 test/enchaine.py 60 --neuf` ne sort que les noeuds dont le texte, les conditions, les effets ou les réponses ont changé depuis : on ne relit que ceux-là. Ne jamais marquer relu ce qu'on n'a pas lu.
