using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using System.Text.RegularExpressions; using OFFalloutEditor;
/// Crowds and scripts that came after the first valley. They are registered in this order, and a saved game keeps their numbers: add at the END of Late(), never in the middle.
public static partial class Make {
  /// What came after the first valley, at the end of the list of scripts.
 /// A locked container. The engine gives the Lockpick skill nothing to do by itself: without these two procedures nobody could ever open it.
 /// Locked once, the first time the map is entered: what the player picks stays picked. A critical failure jams the lock, and the engine frees it the next day.
 static string Locked(int malus,string crowbar="")=>"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure use_skill_on_p_proc;\nprocedure use_obj_on_p_proc;\nprocedure pick_it(variable bonus);\n"+(crowbar.Length==0?"":"procedure description_p_proc;\n")+"\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if (local_var(0) == 0) then begin\n      set_local_var(0, 1);\n      obj_lock(self_obj);\n   end\nend\n\nprocedure pick_it(variable bonus) begin\n   variable roll;\n   roll := roll_vs_skill(dude_obj, 9, "+malus+" + bonus);\n   if (is_success(roll)) then begin\n      obj_unlock(self_obj);\n      give_exp_points(50);\n      display_msg(message_str(NAME, 100));\n   end else if (is_critical(roll)) then begin\n      jam_lock(self_obj);\n      display_msg(message_str(NAME, 102));\n   end else display_msg(message_str(NAME, 101));\nend\n\nprocedure use_skill_on_p_proc begin\n   if ((action_being_used == 9) and obj_is_locked(self_obj)) then begin\n      script_overrides;\n      call pick_it(0);\n   end\nend\n\nprocedure use_obj_on_p_proc begin\n   variable tool;\n   tool := obj_pid(obj_being_used_with);\n   if (obj_is_locked(self_obj)) then begin\n      if (tool == 84) then begin\n         script_overrides;\n         call pick_it(20);\n      end else if (tool == 410) then begin\n         script_overrides;\n         call pick_it(40);\n      end"+(crowbar.Length==0?"":" else if (tool == 20) then begin\n         script_overrides;\n"+crowbar+"      end")+"\n   end\nend\n";
 static readonly string[] LockTexts={"Tu entends un déclic : la serrure est ouverte.¦You hear a click: the lock is open.","La serrure résiste.¦The lock holds.","Ton outil s'est coincé dans la serrure. Elle est bloquée, et il faudra revenir demain.¦Your tool is stuck in the lock. It's jammed, and you'll have to come back tomorrow."};
 static void Late(){ foreach(var who in later) Voice(who); later.Clear();
  Crowd("BOFILE","File du Peage","Dans la file¦In line","Quelqu'un qui attend son tour pour se faire piller, avec la monnaie toute prête.¦Somebody waiting their turn to be robbed. They've got the exact change ready.","Mais je vais perdre ma place dans la file !¦What about my place in line?",6,Acts(6,null,null,fights:false),
   (""+Dsl.Sg("ECCORD")+" == 1 and random(1, 2) == 1",L("Il était juste devant moi, celui du poteau. C'est lui qui avait crié que l'autre n'avait pas de ticket. Du coup, je suis premier. Je ne crie plus.¦He was right in front of me, the one at the post. He's the one who yelled that the other fellow didn't have a ticket. So now I'm first in line. I don't yell anymore.")),
   ("global_var(664) == 5",L("Avant, c'était du vol. Maintenant, c'est un péage. C'est le même prix, mais j'ai le droit de me plaindre.¦It used to be robbery. Now it's a tax. Same price, but I'm allowed to complain.")),
   ("global_var(665) == 6",L("Je leur ai tendu ma bourse, et ils m'en ont donné une deuxième ! Je ne sais plus quoi penser des gens.¦I held out my wallet. They gave me a second one. I don't know what to think of people anymore.")),
   ("global_var(665) == 2 and random(1, 2) == 1",L("J'ai marché trois jours pour venir me faire piller, et quand j'arrive, ils sont en grève.¦They're on strike. I walked three days to get robbed, and they're on strike.")),
   ("global_var(639) == 4 and random(1, 2) == 1",L("Quand ils ont tiré, on a tous regardé nos chaussures. Et après, la file a avancé d'une place.¦We all looked at our feet. Afterwards, the line moved up by one.")),
   ("global_var(639) == 1 and random(1, 3) == 1",L("Le monsieur du poteau avait reçu trois rappels. Moi, je paie toujours au premier.¦The post? Three reminders. I pay on the first one. Leaves room for the others.")),
   (null,L("Je suis venu me faire piller. J'ai pris ma journée exprès.¦I've come to get robbed. I took the day off.","Mon frère a voulu passer sans ticket. Il est là-bas, sous les pneus, et comme ça il me garde ma place.¦My brother tried to get through without a number. He's over there, under the tires. He's holding my place.","Je descends des peaux de Klamath. Entre les cinquante dollars d'ici et les cinquante de la Fosse, à l'arrivée, c'est moi qui leur en dois.¦I'm bringing hides down from Klamath. Fifty dollars here, fifty in the Den. By the time I arrive, I'm the one who owes money.","La dernière fois, ils avaient été très bien, rapides et polis. On sent tout de suite les gens qui aiment leur métier.¦Last time they were very good. Quick, polite. You can always tell people who love their work.")));
  const string OVER="(global_var(685) == 12 or global_var(685) == 15 or global_var(685) == 16)";
  Crowd("BOHABIT","Hommes de Dernier Boulon","Habitant¦Townsman","Un habitant du village. Il attend que quelqu'un d'autre s'en occupe.¦A townsman. He's waiting for somebody else to take care of it.","Appelez Gus ! ... Non, tout compte fait, appelez quelqu'un d'autre !¦Get Gus! ... No, get somebody!",6,Stroll(true),
   ("("+Dsl.Sg("KERMES")+" >= 1 and "+Dsl.Sg("KERMES")+" < 4 and random(1, 4) == 1)",L("On a entendu un tambour, cette nuit, derrière la colline. Depuis, on dort à quatre par chambre, et personne ne rit fort.¦We heard a drum last night, behind the hill. Since then we've been sleeping four to a room, and nobody laughs out loud.")),
   ("("+Dsl.Sg("KERMES")+" >= 5 and random(1, 4) == 1)",L("Il paraît que la Kermesse est morte. J'ai resifflé en travaillant. Ca m'a fait drôle.¦I hear the Funfair is dead. I whistled at work again. It felt strange.")),
   ("global_var(677) == 1 and random(1, 2) == 1",L("Pendant la nuit, quelqu'un m'a volé mon toit. Il faut reconnaître que la vue est magnifique.¦Somebody stole my roof. What a view!","J'étais fâché avec un de mes voisins, mais avec toutes ces histoires, je ne sais plus lequel.¦I was mad at my neighbor. I forget which one.")),
   (OVER+" and random(1, 2) == 1",L("J'ai prêté ma pelle à un réfugié de l'abri. Il m'a demandé où était le bouton pour l'allumer.¦I lent my shovel to a refugee. He asked me where the button was.","Les gens de l'abri connaissent la date de mon anniversaire. Ce sont bien les seuls.¦The Vault people know my birthday. Nobody else does.")),
   ("global_var(685) == 17 and random(1, 2) == 1",L("Ils m'ont écouté parler pendant vingt ans. Ma femme voudrait savoir comment ils ont tenu.¦They listened to me for twenty years. My wife wants to know how they stood it.")),
   ("map_var(2) == 1 and random(1, 4) == 1",L("Depuis que l'usine tourne, on ne s'entend plus parler. Du coup, on s'entend beaucoup mieux.¦The factory's running. We can't hear each other. We get along much better.")),
   ("global_var(649) == 4 and random(1, 3) == 1",L("Odile attend un nouveau, qui vient de Providence. Il a demandé si on perdait vraiment des doigts, et il avait l'air pressé.¦Odile's expecting a new man, from Providence. He asked if you really lose fingers here. He seemed eager.")),
   ("global_var(691) != 3 and random(1, 6) == 1",L("Le chien de Josette va très bien, alors qu'elle tousse toute la journée. C'est bien ça qui m'inquiète.¦Josette's dog is doing just fine. That's what worries me.")),
   (null,L("C'est Basile qui répare le puits, la nuit. Et il arrive à ronfler en même temps, quel homme !¦Basile fixes the well at night. He snores while he does it. What a man.","Odile embauche, en ce moment. Elle cherche surtout des gens entiers.¦Odile's hiring. She needs people who are all there.","On n'a qu'une seule route, et elle mène chez les voisins. On ferait mieux de l'enlever.¦We've only got one road, and it goes to the neighbors. We should take it out.","Firmin m'a vendu une lampe. Je lui ai demandé si elle marchait, et il m'a répondu : surtout la nuit.¦Firmin sold me a lamp. I asked if it worked. He said: at night.","T'es d'Arroyo, toi ? C'est vrai que vous parlez aux plantes ? Tu pourrais demander aux miennes ce qu'elles ont ?¦You're from Arroyo, aren't you? Is it true you talk to plants? Ask mine what's wrong with them.")));
  Crowd("BOPROVH","Hommes de Providence","Bienheureux¦Blessed one","Un habitant de Providence. Il a les mains très blanches, et il les tient devant lui pour qu'on les voie bien.¦A resident of Providence. He has very white hands, and holds them out in front of him so people will notice.","Je vous pardonne ! ... Frappez-le, vous autres !¦I forgive you! Somebody hit him!",6,Stroll(true),
   ("(global_var(669) >= 3 and ((game_time / 864000) - global_var(657)) >= 2) or global_var(685) == 14 or global_var(685) == 19 or "+OVER,L("J'ai planté un chou, et ensuite j'ai attendu dimanche. Rien n'est tombé dessus.¦I planted a cabbage. I waited for Sunday. Nothing fell on it.","On a voté pour savoir qui aurait le droit de manger. J'ai voté pour moi, et tout le monde a fait pareil.¦We took a vote on who gets to eat. I voted for myself. So did everybody.")),
   ("("+Dsl.Sg("MAIRE")+" == 2 and random(1, 3) == 1)",L("J'ai fait don d'un bouton, comme le maire. Depuis, je dois tenir mon pantalon, mais je me sens tellement généreux.¦I gave a button. I don't know who to. I'm holding up my trousers, and I feel light.")),
   ("("+Dsl.Sg("MAIRE")+" == 3 and random(1, 3) == 1)",L("Le nouveau maire a fait un excellent discours. Il n'a pas dit un mot.¦The new mayor spoke beautifully. He didn't say a word.")),
   ("("+Dsl.Sg("MAIRE")+" == 5 and random(1, 3) == 1)",L("Le maire porte un bouton de cuivre avec un 1 dessus. Toute la ville cherche qui a le 2.¦The mayor has a brass button. Marked 1. We're all looking for number 2.")),
   (null,L("Je n'ai pas besoin de travailler, moi. J'ai été choisi.¦I don't work. I was chosen.","Ma femme a reçu quatre savons et moi seulement trois. Alors je prie pour elle. Enfin, contre elle.¦My wife got four bars of soap, and I got three. I'm praying for her. Well, against her.","On n'a jamais dit merci à personne, et regardez comme ça nous réussit.¦We've never said thank you, and look: it works.","C'est moi qui ai servi de modèle pour la statue. Sauf pour la tête.¦I was the model for the statue. Not the head.","Vous ne toussez pas, au moins ? Moi non plus, bien sûr. Personne ne tousse, ici. Parlons d'autre chose.¦You're not coughing, are you? Neither am I. Nobody's coughing. Let's change the subject.")));
  string At(string map)=>"cur_map_index == "+Dsl.Numbers[map];
  Crowd("BOENFAN","Enfants de la vallee","Enfant¦Kid","Un enfant, qui a l'air d'avoir fait une bêtise.¦A kid, looking like something's been done.","Je vais le dire à maman !¦I'm telling!",6,Stroll(false),
   (At("M_DB"),L("On joue à la goule. Mais c'est toujours moi qui dois faire la goule.¦We're playing ghoul. I always have to be the ghoul.","Léo, il a un jouet tout neuf. Moi, j'ai un boulon. Papa dit que c'est le plus beau des deux.¦Léo's got a new toy. I've got a bolt. Dad says it's the nicest one.","Maman m'a dit de pas parler aux gens des tribus. Tu connais des sorts ?¦Mom says not to talk to tribals. Do you know any spells?")),
   (At("M_RI"),L("J'ai encore trouvé un bouton dans ma brochette. C'est le troisième, j'ai presque de quoi faire une chemise.¦I found a button in my skewer. That's three now. I've almost got a shirt.","On joue au cimetière. On creuse un trou, et celui qui va dedans, il a plus le droit de parler.¦We're playing graveyard. You dig, and then you're gone.")),
   (At("M_VV"),L("Papa écrit des lettres toute la nuit. Il dit que c'est pour qu'on puisse manger.¦Dad writes letters at night. He says it's so we can eat.","On joue aux Pairs et aux Impairs. On fait comme les grands, sauf qu'après, on goûte tous ensemble.¦We're playing Evens and Odds. It's like the grown-ups, only afterwards we have a snack together.","Le chien va manger des deux côtés. Les grands disent que c'est un traître, mais lui, au moins, il est gros.¦The dog eats on both sides. The grown-ups call him a traitor. He's fat.")),
   (At("M_ZE"),L("Moi, je sais compter jusqu'à zéro. C'est vite fait.¦I can count all the way to zero. It doesn't take long.","Le monsieur aux dents en or m'a demandé mon âge. J'ai dit un nombre au hasard, et il a dit que c'était dommage.¦The man with the teeth asked how old I was. I made up a number. He said: pity.")),
   (At("M_PR"),L("J'ai vingt-neuf jouets. Il devait y en avoir trente, mais il paraît que le dernier est tombé près d'une échelle.¦I've got twenty-nine toys. There used to be thirty. They say the last one got dropped by a ladder.","Je connais un gros mot ! Il commence par M, et il paraît qu'ailleurs on le dit quand on reçoit un cadeau.¦I know a bad word. It starts with a T, and you say it when somebody gives you something.")),
   (null,L("Je garde la place de grand-père dans la file. Lui, il garde celle de son grand-père.¦I'm holding Grandpa's place. He's holding his grandpa's.")));
  Crowd("BORIVF","Femmes des Rivets","Habitante¦Townswoman","Une habitante des Rivets. Elle regarde d'abord tes mains, et elle compte tes doigts.¦A woman from the Rivets. She looks at your hands first, and counts.","Lâchez ça tout de suite, c'est à mon mari !¦Put that down! It's my husband's!",6,Stroll(true),
   ("("+Dsl.Sg("KERMES")+" >= 1 and "+Dsl.Sg("KERMES")+" < 4 and random(1, 4) == 1)",L("La petite a trouvé un ballon rouge accroché au puits. On a brûlé le ballon, et on a compté les enfants. Deux fois.¦My little girl found a red balloon tied to the well. We burned the balloon, and we counted the children. Twice.")),
   ("("+Dsl.Sg("KERMES")+" >= 5 and random(1, 4) == 1)",L("La petite a redemandé un ballon. J'ai dit oui, et j'ai pleuré comme une idiote.¦My little girl asked for a balloon again. I said yes, and I cried like a fool.")),
   ("global_var(654) == 3 and random(1, 2) == 1",L("Tout compte fait, ma belle-mère était plutôt tendre.¦My mother-in-law was tender, in the end.")),
   ("global_var(653) == 4 and random(1, 2) == 1",L("Depuis qu'on a une lampe dans la rue, mon mari rentre plus tôt. Tout le monde voyait d'où il venait.¦Since we got the lamp, my husband comes home earlier. People could see where he was coming from.")),
   ("global_var(677) == 1 and random(1, 2) == 1",L("La presse a pris la main de mon mari. Il est poli, il lui a dit de la garder.¦The press took his hand. He told it to keep it.")),
   (null,L("Mon mari a encore neuf doigts. Toutes les voisines sont jalouses.¦My husband's still got nine fingers. The neighbors are jealous.","On fait toujours la queue, chez Bertille. Mon oncle y était mercredi, dans la file. Jeudi, il était sur le comptoir.¦There's a line at Bertille's. My uncle was there Wednesday. He was still there Thursday.","Odile paie les ouvriers le samedi, et Marcel boit sa paye le samedi. Comme ça, le dimanche, on ne parle plus d'argent.¦Odile pays on Saturday. Marcel drinks on Saturday. By Sunday nobody mentions money.","Je ne vole rien du tout. J'emprunte la nuit, comme tout le monde.¦I don't steal. I borrow at night, like everybody else.")));
  Raw("BOPORT47","Porte de l'Abri 47",0,"Porte d'abri¦Vault door","\nprocedure start;\nprocedure description_p_proc;\nprocedure look_at_p_proc;\nprocedure map_enter_p_proc;\nprocedure use_p_proc;\n\nprocedure start begin\nend\n\nprocedure look_at_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 101));\nend\n\n// Variable 5 de la carte : le terminal a ouvert. La porte reste verrouillee tant que l'abri garde quelque chose.\nprocedure map_enter_p_proc begin\n   if ((map_var(5) == 0) and (global_var(658) != 2) and (global_var(672) != 3) and (global_var(672) != 8) and (global_var(685) != 12) and (global_var(685) != 14) and (global_var(685) != 15) and (global_var(685) != 16) and (global_var(685) != 19)) then obj_lock(self_obj);\n   else obj_unlock(self_obj);\nend\n\nprocedure use_p_proc begin\n   if (obj_is_locked(self_obj)) then begin\n      script_overrides;\n      display_msg(message_str(NAME, 102));\n   end\nend\n"+Looks(100),"Une porte d'abri, comme au premier jour. Le numéro a été meulé, puis on a repeint par-dessus. Vault-Tec numérotait tout, sauf ce qui n'était pas censé exister.¦A Vault door, good as new. The number has been ground off, then painted over. Vault-Tec numbered everything, except what didn't exist.","Tu vois une porte d'abri. Il n'y a pas de numéro dessus.¦You see a Vault door. It has no number.","La grande roue ne bouge pas. Juste à côté, un terminal attend qu'on lui parle.¦The great cog doesn't move. Beside it, a terminal is waiting to be spoken to.");
  // The signs at the gates of the valley: one script, and the text of the map one stands on.
  { var maps=new[]{"M_DB","M_BE","M_VV","M_PR","M_PE","M_RI","M_ZE","M_PA","M_BK","M_NC","M_RL","M_AV","M_EG"}; var ssl=new StringBuilder("\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n"); for(int i=0;i<maps.Length;i++) ssl.Append("   "+(i>0?"else ":"")+"if (cur_map_index == "+Dsl.Numbers[maps[i]]+") then display_msg(message_str(NAME, "+(100+i)+"));\n"); ssl.Append("end\n");
   Raw("BOPANNO","Panneaux d'entree",0,null,ssl.ToString(),
    "\"DERNIER BOULON vous souhaite la bienvenue.\" En dessous, quelqu'un a ajouté à la main : \"On embauche. Apportez vos doigts.\"¦\"LAST BOLT. Welcome.\" Underneath, by hand: \"Now hiring. Bring your own fingers.\"",
    "\"BONNE-ENTENTE, village fleuri.\" Les fleurs ont très bien poussé, et pourtant personne ne les arrose.¦\"HARMONY. A village in bloom.\" The flowers are doing very well. Nobody waters them.",
    "\"VIS-A-VIS. Entrez par le côté pair.\" Quelqu'un a barré \"pair\" pour écrire \"impair\", quelqu'un d'autre a barré \"impair\", et ainsi de suite. A force, le panneau est devenu très épais.¦\"LOGGERHEADS. Enter on the Even side.\" Somebody crossed out \"Even\" and wrote \"Odd\". Somebody crossed out \"Odd\". The sign has grown very thick.",
    "\"PROVIDENCE. Vous êtes attendus.\" Et plus bas, en tout petit : \"Pas vous.\"¦\"PROVIDENCE. You are expected.\" Below, in small letters: \"Not you.\"",
    "\"PARKING. 10 $. Surveillé.\" En dessous, quelqu'un a gravé au couteau : \"par ceux qui le pillent\".¦\"PARKING. $10. Guarded.\" Underneath, somebody has carved with a knife: \"by the people who rob it\".",
    "\"LES RIVETS. Ralentir : enfants, ivrognes, trous.\" Les trois mots ont été ajoutés à trois dates différentes.¦\"THE RIVETS. Slow down: children, drunks, holes.\" The three words were added on different dates.",
    "\"ICI FINIT LA ROUTE.\" Il y a des impacts de pierres des deux côtés du panneau. Il y en a exactement autant de chaque côté, et on y veille.¦\"ROAD ENDS HERE.\" Chips from thrown stones on both sides of the sign. The score is even. They see to that.",
    "\"LES PAS-ENCORE. La file commence ici.\" Le panneau a été déplacé plusieurs fois, et toujours vers l'arrière.¦\"THE NOT-YETS. Line starts here.\" The sign has been moved several times. Always further back.",
    "\"PROPRIETE DE PERSONNE. Il n'y a rien ici. Tir à vue.\" Pour un panneau qui n'annonce rien, il est repeint bien régulièrement.¦\"PROPERTY OF NOBODY. There is nothing here. Trespassers will be shot.\" The sign is new. It gets a fresh coat every year.",
    "\"NEUF-CENTS, quartier calme.\" En dessous, quelqu'un a peint \"DEHORS\", et quelqu'un d'autre a ajouté : \"s'il vous plaît\".¦\"NINE HUNDRED. A quiet neighborhood.\" Below, in paint: \"GET OUT\". And, in another hand: \"please\".",
    "\"STATION. Dernier plein avant longtemps.\" Quelqu'un a barré la fin au couteau, pour qu'on lise seulement : \"Dernier\".¦\"STATION. Last gas for miles.\" Somebody has scratched out the end with a knife, so that it just reads: \"Last\".",
    "\"CONFRERIE DE L'ACIER. Route fermée pour votre sécurité.\" La route est ouverte, mais le panneau est parfaitement d'aplomb.¦\"BROTHERHOOD OF STEEL. Road closed for your safety.\" The road is wide open, but the sign is perfectly level.",
    "\"CHURCH-CITY. Le Docteur revient bientôt.\" Sous le mot \"bientôt\", on a tracé un bâton par jour d'attente. Il a fallu clouer une deuxième planche.¦\"CHURCH-CITY. The Doctor will be back soon.\" Under the word \"soon\", there's a notch for every day of waiting. They've had to nail on a second board."); }
  Crowd("BOPARK","Gardien du parking","Gardien du parking¦Parking attendant","Un pillard debout contre une pile de pneus. Il garde les voitures, et il a déjà ajouté la tienne au compte.¦A raider standing by a stack of tires. He watches the cars. He counts them, yours included.","Touche pas aux voitures !¦Hands off the cars!",6,Acts(6,null,null),
   ("global_var(639) <= 1 and random(1, 3) == 1",L("Le propriétaire de la dernière voiture ? Il est attaché au poteau. Mais sa voiture va très bien.¦The last car? Its owner's at the post. The car's doing fine.")),
   (null,L("C'est dix dollars la place, ou onze si vous voulez retrouver la voiture en revenant.¦Ten dollars a spot. Eleven if you want to find it again.","On surveille votre voiture. On ne la quitte pas des yeux, on n'a que ça à faire.¦We keep an eye on your car. It's all we do.","Vous êtes à pied ? Alors c'est cinq dollars, pour la place que vous n'occupez pas.¦On foot? Then it's five dollars. For the spot you're not taking.","Celle-là, elle est là depuis deux ans. Le monsieur est parti chercher de la monnaie.¦That one? Been here two years. The gentleman went to get change.")));
  // Dogs and chickens: they come and go around the spot where they were put.
  // Dogs bark when spoken to, brahmin low, geckos hiss: 100 to 103, 104 to 106, 107 to 109.
  Raw("BOBETE","Chiens",1,null,"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure timed_event_p_proc;\nprocedure talk_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   script_overrides;\n   if (obj_pid(self_obj) == "+(1<<24|9)+") then begin\n      play_sfx(\"dogbark2\");\n      float_msg(self_obj, message_str(NAME, random(100, 103)), 0);\n   end else if (obj_pid(self_obj) == "+(1<<24|10)+") then float_msg(self_obj, message_str(NAME, random(104, 106)), 0);\n   else float_msg(self_obj, message_str(NAME, random(107, 109)), 0);\nend\n\n"+Wander,
   "Ouaf ! Ouaf !¦Woof! Woof!","Ouaf ouaf ouaf !¦Arf arf arf!","Wouf ?¦Woof?","[Il remue la queue.]¦[It wags its tail.]","Meuh.¦Moo.","Meeeuh. [En stéréo.]¦Mooo. [In stereo.]","[Une tête te regarde. L'autre continue de mâcher.]¦[One head looks at you. The other keeps chewing.]","Ssssss.¦Hssssss.","Grrrrk.¦Grrrrk.","[Il te montre ses dents.]¦[It shows you its teeth.]");
  // The turrets of the bunker. Their prototype brings the script of another map, which looks for texts that are not there: ours says nothing, and fires when the Brotherhood does.
  Raw("BOTOUR","Tourelles du bunker",0,"Tourelle¦Gun turret","\nprocedure start;\nprocedure talk_p_proc;\nprocedure critter_p_proc;\nprocedure damage_p_proc;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 101));\nend\n\nprocedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(7, 1);\nend\n\nprocedure critter_p_proc begin\n   if "+Fall+" then begin\n      if ((critter_state(self_obj) bwand 1) == 0) then kill_critter(self_obj, 48);\n   end\n   if ((map_var(7) == 1) and ("+Dsl.Sg("SABTOU")+" != 1)) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n"+Looks(100),
   "Une tourelle de la Confrérie. Elle te suit du canon sans se presser, comme si elle avait tout son temps.¦A Brotherhood turret. It follows you with its barrels, in no hurry. It has all the time in the world, and you don't.",
   "La tourelle ne répond pas. Elle a pourtant l'air d'avoir un avis sur toi.¦The turret doesn't answer. It does look as if it has an opinion of you.");
  Raw("BOCADRE","Cadre de la grande porte",0,"Porte d'abri¦Vault door","\nprocedure start;\nprocedure description_p_proc;\nprocedure look_at_p_proc;\n\nprocedure start begin\nend\n\nprocedure look_at_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 101));\nend\n"+Looks(100),"C'est le cadre de la porte. Quelqu'un a meulé le numéro de l'abri jusque dans les coins.¦The frame of a Vault door. Somebody ground the number off, right into the corners.","Tu vois une porte d'abri. Il n'y a pas de numéro dessus.¦You see a Vault door. It has no number.");
  foreach(var who in last) Voice(who); last.Clear();
  // ---- After everything above, and in this order for good: the Relay, the crowds of Tribute and of the Roadcutters, then the talkers of Newest2.
  MapScript("RELAIS","Carte du Relais",0,"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure map_update_p_proc;\nprocedure day_light;\n\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if (map_first_run) then display_msg(mstr(100));\n   Check_Create_Car("+Gates.Car("RELAIS")+", 0)\n   call day_light;\nend\n\nprocedure map_update_p_proc begin\n   call day_light;\nend\n\nprocedure day_light begin\n   if (dude_elevation == 0) then begin\n      Lighting;\n   end else set_light_level(100);\nend\n","Le Relais, une vieille station sur la route des Collines Perdues. Il y a des tentes et des caisses éventrées. Sur chaque caisse, une étiquette dit \"Ne pas utiliser\", et visiblement tout a été utilisé.¦The Relay. An old station on the road from Lost Hills, tents, opened crates. Every crate bears a label: \"Do not use.\" They've all been used.",NoVoice);
  MapScript("AVANT","Carte du poste avance",0,"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure map_update_p_proc;\nprocedure day_light;\nvariable bo_foe;\nvariable bo_it;\n\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if (map_first_run) then display_msg(mstr(100));\n"+Survivors()+"   Check_Create_Car("+Gates.Car("AVANT")+", 0)\n   call day_light;\nend\n\nprocedure map_update_p_proc begin\n   call day_light;\nend\n\nprocedure day_light begin\n   if (dude_elevation == 0) then begin\n      Lighting;\n   end else set_light_level(100);\nend\n","Un poste avancé de la Confrérie : deux tentes bien alignées, des caisses au carré, un drapeau repassé. Il garde la route des caravanes, sur laquelle il ne passe plus rien.¦A Brotherhood forward post: two tents squared off, crates in a row, a pressed flag. The road runs past it. Nothing runs on the road anymore.",NoVoice);
  Crowd("BOAVANT","Poste avance de la Confrerie","Paladin du poste avancé¦Forward post paladin","Un soldat de la Confrérie, armé pour trois. Il garde avec beaucoup de sérieux une route où plus personne ne passe.¦A Brotherhood soldier, armed for three. He guards a road nobody uses anymore, and guards it well.","Contact ! Enfin !¦Contact! At last!",6,Acts(6,null,null,"   set_sfall_global(\""+Dsl.Key("AVANT")+"\", "+Dsl.Sg("AVANT")+" + 1);\n"),
   (null,L("Ici, c'est le poste avancé numéro 3. Nous gardons la route des caravanes. Elles ne passent plus depuis longtemps, mais personne ne nous a dit d'arrêter.¦Forward Post Three. We guard the caravan road. The caravans have stopped. We guard it anyway.","Circulez, civil. Mais circulez lentement, que j'aie le temps de vous surveiller.¦Move along, civilian. Slowly. Where I can see you moving.","La relève devait arriver en 2236. Nous avons déjà rempli deux fois le formulaire de retard.¦Relief was due in 2236. We filed the late form. Twice.",
    "Nous nous sommes installés ici pour trois semaines, en 2236. Je n'ai toujours pas défait mon sac, pour ne pas donner de mauvaises habitudes aux autres.¦We set up here for three weeks, back in 2236. I still haven't unpacked my bag. It would set a bad example.",
    "Ces caisses sont prêtes à partir. Le jour où l'ordre d'avancer arrivera, tout sera chargé en une heure. Nous nous entraînons chaque mardi, et ensuite nous remettons tout en place.¦Those crates are ready to go. The day the order to advance comes, we'll be loaded within the hour. We drill every Tuesday, and then we put it all back.")));
  Crowd("BOTRIBU","Gens du Tribut","Tributaire¦Tributary","Quelqu'un du Tribut, qui sourit en direction du bunker, au cas où on le regarderait.¦Somebody from Tribute, smiling toward the bunker, just in case.","Au secours ! La Confrérie, à l'aide ! ... Non, laissez, ils doivent dormir.¦Help! Brotherhood! ... No, never mind, they're asleep.",6,Acts(6,null,null,destroy:"   if (("+Dsl.Sg("EMBUS")+" >= 1) and (source_obj != dude_obj)) then set_sfall_global(\""+Dsl.Key("MORTS")+"\", "+Dsl.Sg("MORTS")+" + 1);\n",more:"   if (("+Dsl.Sg("EMBUS")+" >= 1) and ("+Dsl.Sg("EMBUS")+" < 4) and (local_var(0) == 0) and (combat_is_initialized == 0)) then begin\n      set_local_var(0, 1);\n      float_msg(self_obj, message_str(NAME, 100), 2);\n      animate_move_obj_to_tile(self_obj, tile_num_in_direction(tile_num(self_obj), random(0, 5), 6), 1);\n   end\n"),
   ("("+Dsl.Sg("KERMES")+" >= 1 and "+Dsl.Sg("KERMES")+" < 4 and random(1, 4) == 1)",L("La Confrérie dit que la Kermesse n'est pas une menace technologique. On a demandé ce que c'était, alors. Ils vont voter.¦The Brotherhood says the Funfair isn't a technological threat. We asked what it was, then. They're going to vote on it.")),
   ("("+Dsl.Sg("KERMES")+" >= 5 and random(1, 4) == 1)",L("La Kermesse est morte, et la Confrérie a voté que c'était grâce à elle.¦The Funfair is dead, and the Brotherhood voted that it was their doing.")),
   (""+Dsl.Sg("ECCARA")+" == 1 and random(1, 2) == 1",L("Les chariots sont partis mardi. Théobald avait mis son chapeau, pour une fois.¦The wagons left on Tuesday. Théobald was wearing his hat, for once.")),
   (""+Dsl.Sg("ECNAVE")+" == 1 and random(1, 2) == 1",L("Ils en ont pris deux. Un pour la brahmine, et un pour les navets.¦They took two. One for the brahmin, and one for the turnips.")),
   (Fall,L("Les nouveaux nous prennent la même brahmine que les anciens. Mais eux, ils la mangent devant nous. C'est moins hypocrite.¦The new lot take the same brahmin. But they eat it in front of us. Less hypocritical.","Ils ont laissé les tourelles en marche, et maintenant elles tirent sur les caravanes. Du coup, les marchandises arrivent toutes seules.¦They left the turrets running. They shoot at the caravans now. Handy: self-delivering.")),
   (Dsl.Sg("RELAIS")+" == 8 and random(1, 3) == 1",L("Les caravanes repassent enfin. Le tribut, lui, n'a pas baissé. Il paraît que c'est ça, la paix.¦The caravans are back. They left the tribute at the same price. That's peace for you.")),
   (Dsl.Sg("PUITS")+" >= 2 and random(1, 3) == 1",L("On a de l'eau ! Les frères du bunker sont montés voir la pompe. Ils ont dit que c'était \"intéressant\", et ils sont redescendus.¦We've got water. The brothers came up to look. They said: \"Interesting.\" And went back down.")),
   (null,L("On leur donne une brahmine et dix geckos tous les mois. En trente ans, leurs tourelles ont tiré une seule fois, et c'était sur notre âne.¦One brahmin a month. Ten geckos. In thirty years they've fired once. At the donkey.","Mon fils veut entrer dans la Confrérie. Je lui ai répondu qu'il y était déjà : il est au menu.¦My boy wants to join the Brotherhood. I told him: you're already in it, you're on the menu.","Souriez, s'il vous plaît. Les tourelles nous regardent.¦Smile. The turrets are watching.","La Confrérie nous protège des pillards. Seulement les pillards, eux, ils ne se servaient qu'une fois par an.¦They protect us from raiders. Raiders only take once a year.")));
  Crowd("BOCOUPE","Les Coupe-Route","Coupe-Route¦Roadcutter","Quelqu'un qui pille les caravanes, bien armé. Un morceau de super-armure est rivé sur son épaule, pour faire peur.¦Somebody who robs caravans, and well armed. A piece of power armor has been riveted to one shoulder, to scare people.","Coupez-le !¦Cut him!",6,Acts(6,null,null),
   ("("+Dsl.Sg("KERMES")+" >= 1 and "+Dsl.Sg("KERMES")+" < 4 and random(1, 4) == 1)",L("La Kermesse ? On les a croisés une fois. Carmin a rangé son crayon, et il nous a fait faire demi-tour. C'est la seule fois.¦The Funfair? We crossed paths with them once. Carmin put his pencil away and made us turn around. It's the only time he ever did.")),
   (""+Dsl.Sg("ECROUT")+" == 1 and random(1, 2) == 1",L("Trois des nôtres sont partis attendre une caravane. Le chef dit que c'est de la malchance. Il le dit en regardant tout le monde, un par un.¦Three of ours went off to wait for a caravan. The boss says it was bad luck. He says it while looking at everybody, one at a time.")),
   (Dsl.Sg("RELAIS")+" == 3",L("On va tenir un péage, avec des reçus ! Le chef dit que ça sera l'occasion d'apprendre à écrire.¦A tollhouse. With receipts. Boss says we're going to learn to write.")),
   ("("+Dsl.Sg("RELAIS")+" == 2) or ("+Dsl.Sg("RELAIS")+" == 8)",L("Carmin est mort, et personne n'ose ouvrir son carnet. On a trop peur de voir dans quelle colonne il nous avait mis.¦Carmin's dead, and nobody dares open his notebook. We're too scared of seeing which column he had us in.","On est encore là, oui. Personne ne nous a dit où aller. D'habitude, c'était écrit.¦Yes, we're still here. Nobody told us where to go. It used to be written down.")),
   (null,L("Sur toutes les caisses, c'est marqué \"Ne pas utiliser\". On n'aime pas qu'on nous donne des ordres.¦The crates say \"Do not use\". We're against labels.","Les gars du bunker ne sortent jamais voir ce qui arrive à leurs caravanes. C'est aussi facile que de piller un facteur.¦The bunker boys never come out. Like robbing a mailman.","Carmin note tout dans son carnet, même ce qu'on mange. Surtout ce qu'on mange, d'ailleurs.¦Carmin writes everything down. Even what we eat. Mostly what we eat.")));
  Crowd("BOCOUP2","Coupe-Route au bunker","Coupe-Route¦Roadcutter","Un pillard, le coude sur une tourelle. Elle tourne encore un peu, par habitude.¦A raider with his elbow on a turret. It still turns a little, out of habit.","Coupez-le !¦Cut him!",6,Acts(6,"not "+Fall,null,onlyEnter:true),
   (null,L("En bas, on a trouvé quatre cents joints. Personne ne sait ce que c'est, alors on en a goûté un.¦Downstairs there's four hundred gaskets. No idea what they are. We ate one.","Ils avaient un grille-pain, et ils l'avaient mis sous scellés ! Ces gens étaient des sauvages.¦They had a toaster under seal. Under seal! Savages.","Mardi, on est entrés dans le bunker en marchant. Il n'y avait déjà plus personne pour courir.¦Tuesday we walked in. Nobody ran. Them neither.")));
  foreach(var who in last2) Voice(who); last2.Clear();
  // The door of the bunker's armoury: locked, and the brothers do not like it touched. One warning, then the whole bunker.
  Raw("BOARMDR","Porte de l'armurerie du bunker",1,"Porte de l'armurerie¦Armory door","\nprocedure start;\nprocedure description_p_proc;\nprocedure map_enter_p_proc;\nprocedure use_p_proc;\nprocedure use_skill_on_p_proc;\n\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if "+Fall+" then obj_unlock(self_obj);\n   else if (local_var(0) < 3) then obj_lock(self_obj);\nend\n\nprocedure use_p_proc begin\n   if (obj_is_locked(self_obj)) then begin\n      script_overrides;\n      if (local_var(0) == 0) then begin\n         set_local_var(0, 1);\n         display_msg(message_str(NAME, 101));\n      end else begin\n         set_local_var(0, 2);\n         set_map_var(7, 1);\n         display_msg(message_str(NAME, 102));\n      end\n   end\nend\n\nprocedure use_skill_on_p_proc begin\n   if (obj_is_locked(self_obj)) then begin\n      script_overrides;\n      if (("+Dsl.Sg("CHUTE")+" == 4) and ((action_being_used == 9) or (action_being_used == 11) or (action_being_used == 13))) then begin   // the locks are jammed for good: nobody gets the big guns out (Siege.cs)\n         if ("+Dsl.Sg("SABARM")+" == 1) then display_msg(message_str(NAME, 105));\n         else if (get_sfall_global_int(\"bochuesa\") == ((game_time / 864000) + 1)) then display_msg(message_str(NAME, 106));\n         else if (is_success(roll_vs_skill(dude_obj, action_being_used, -20))) then begin\n            set_sfall_global(\""+Dsl.Key("SABARM")+"\", 1);\n            give_exp_points(380);\n            display_msg(message_str(NAME, 104));\n         end else begin\n            set_sfall_global(\"bochuesa\", (game_time / 864000) + 1);\n            display_msg(message_str(NAME, 106));\n         end\n         return;\n      end\n      set_map_var(7, 1);\n      if ((action_being_used == 9) and is_success(roll_vs_skill(dude_obj, 9, -40))) then begin\n         set_local_var(0, 3);\n         obj_unlock(self_obj);\n         display_msg(message_str(NAME, 103));\n      end else display_msg(message_str(NAME, 102));\n   end\nend\n"+Looks(100),"La porte de l'armurerie. Elle a trois serrures, deux gardes, et un écriteau : \"Les armes sont comptées. Les visiteurs aussi.\"¦The armory door. Three locks, two guards, one sign: \"The weapons are counted. So are the visitors.\"","C'est verrouillé. Les deux gardes lèvent leurs armes d'un même geste. \"Reculez, civil. C'est le seul avertissement que prévoit le règlement.\"¦Locked. Both guards raise their weapons as one. \"Step back, civilian. That is the only warning the regulations provide.\"","\"Contact sur la porte !\" Les gardes t'avaient prévenu<^e> : le règlement ne prévoyait qu'un seul avertissement.¦\"Contact on the door!\" The regulations only provided for one warning.","La troisième serrure cède. Devant toi, il y a trente ans d'armes bien graissées qui n'ont jamais servi. Derrière toi, il y a tout le bunker.¦The third lock gives. Behind it, thirty years of greased weapons that have never been fired. Behind you, the whole bunker.","Tu casses une vieille clé dans chacune des trois serrures. La porte est fermée, et elle le restera. Ce qui est derrière ne servira à personne ce soir.¦You snap an old key off in each of the three locks. The door is closed, and it's going to stay that way. Whatever's behind it won't be any use to anybody tonight.","Les trois serrures sont bouchées. Tu as fait ça proprement.¦All three locks are jammed. It's a clean job.","Des pas, dans le couloir. Tu retires ta main juste à temps. Il faudra revenir demain.¦Footsteps in the corridor. You pull your hand away just in time. You'll have to come back tomorrow.");
  Raw("BOCOFFR","Casier verrouille de l'armurerie",1,null,Locked(-30),LockTexts);
  Crowd("BOCARAV","Caravaniers du Tribut","Caravanier¦Caravaneer","Un caravanier. Il compte ses caisses, il te regarde, et il recompte ses caisses.¦A caravaneer. He counts his crates, then you, then his crates again.","Aux wagons !¦To the wagons!",6,Acts(6,null,null,destroy:"   if (("+Dsl.Sg("EMBUS")+" >= 1) and (source_obj != dude_obj)) then set_sfall_global(\""+Dsl.Key("MORTS")+"\", "+Dsl.Sg("MORTS")+" + 1);\n"),
   (Fall,L("Toute la Confrérie est morte ? On livre quand même. Les clients changent, mais la route reste la même.¦Brotherhood's dead? We still deliver. The customer changes, the road stays.")),
   ("("+Dsl.Sg("EMBUS")+" >= 1 and "+Dsl.Sg("RELAIS")+" != 8)",L("Ils nous ont tiré dessus pour vous atteindre, vous ! La prochaine fois, allez vous fâcher avec des gens plus loin !¦They came through us to get to you! Next time, make enemies somewhere else!")),
   ("("+Dsl.Sg("TOMBE")+" == 3 and random(1, 2) == 1)",L("J'ai des combinaisons bleues à quarante dollars, avec un numéro dans le dos. Celle du 14 est presque neuve, il y a juste un peu de terre.¦Blue jumpsuits, forty dollars. Numbered. Number 14's nearly new. Just a little dirt on it.")),
   (null,L("On livre à la Confrérie, et elle nous paie en protection. La protection, on ne l'a jamais vue. Les frais, si.¦We deliver to the Brotherhood. They pay in protection. Never seen the protection. Seen the price.","On est partis avec trois wagons, et les Coupe-Route en ont gardé un. Ils appellent ça un péage.¦Three wagons when we left. The Roadcutters kept one. They call it a toll.","La brahmine de gauche boite, et celle de droite aussi. Finalement, ça s'équilibre.¦The left brahmin limps. So does the right one. It evens out.","Touche pas aux caisses. Le dernier qui a essayé voyage avec nous, il est dans la troisième.¦Hands off the crates. The last one who touched is in the third.")));
  // Church-City: a stone church, tents, a well, and ten people who pray to a blue police box.
  MapScript("EGLISE","Carte de Church-City",0,"\nprocedure start;\nprocedure bo_theb;\nprocedure bo_himin;\nprocedure map_enter_p_proc;\nprocedure map_update_p_proc;\nprocedure day_light;\n\nprocedure start begin\nend\n\n"+Doctor.BoxProc()+"procedure map_enter_p_proc begin\n"+Doctor.Church()+"   if (map_first_run) then display_msg(mstr(100));\n   Check_Create_Car("+Gates.Car("EGLISE")+", 0)\n   call day_light;\nend\n\nprocedure map_update_p_proc begin\n   call day_light;\nend\n\nprocedure day_light begin\n   if (dude_elevation == 0) then begin\n      Lighting;\n   end else set_light_level(100);\nend\n","Church-City : une vieille abbaye noire, un puits, et des tentes tout autour. A travers un vitrail cassé, on aperçoit quelque chose de bleu.¦Church-City. An old black abbey, tents all around it, a well. Through a broken window, something blue.",NoVoice);
  Crowd("BOZELOT","Fideles de Church-City","Fidèle de la Cabine¦Faithful of the Box","Quelqu'un qui attend depuis très longtemps, et qui a l'air d'en être heureux.¦Somebody waiting. For a long time, and with a smile.","Il reviendra ! Et quand il reviendra, il te trouvera !¦He'll be back! He'll find you!",6,Acts(6,null,null),
   ("("+Dsl.Sg("BLANDI")+" == 4 and "+Dsl.Sg("AMIBLA")+" >= 6 and random(1, 2) == 1)",L("Blandine est revenue nous voir, et elle fait tic-tac ! C'est donc vrai : il lui a donné du temps.¦Blandine came back to see us, and she's ticking! So it's true: he gave her time.")),
   (""+Dsl.Sg("ECCABI")+" == 1 and random(1, 2) == 1",L("Ils sont dedans depuis des jours, et ils ne répondent plus. Ca doit être vraiment immense.¦They've been in there for days, and they don't answer anymore. It must really be immense.")),
   (""+Dsl.Sg("SIDLUO")+" == 2 and random(1, 3) == 1",L("Le marchand de casseroles dit qu'il n'est pas Lucien. Nous aussi, on a eu un Docteur qui disait ça. On lui en a pris deux de plus.¦The pan seller says he isn't Lucien. We had a Doctor who used to say that too. We bought two more from him.")),
   ("("+Dsl.Sg("CABINE")+" == 3)",L("Il paraît qu'il y a une piscine, à l'intérieur ! Je ne sais pas nager, mais j'y crois.¦There's a swimming pool. Inside. I can't swim, but I believe.")),
   ("("+Dsl.Sg("CABINE")+" == 2 and random(1, 2) == 1)",L("C'est plus petit dedans que dehors. Vous comprenez ? Il s'est fait tout petit, exprès pour nous.¦Smaller inside. He made himself small, for us.")),
   ("("+Dsl.Sg("BLANDI")+" == 7 and random(1, 2) == 1)",L("On a rapporté les chaussures de Blandine. Elles sont usées. Elle a dû en voir, des choses.¦They brought back Blandine's shoes. They're worn through. She must have seen so many things.")),
   ("("+Dsl.Sg("BLANDI")+" == 4 and random(1, 2) == 1)",L("Blandine est partie avec le Docteur ! On garde sa place, devant la Cabine. Elle est encore chaude.¦Blandine has left with the Doctor! We're keeping her spot in front of the Box. It's still warm.")),
   ("("+Dsl.Sg("DOCTEU")+" == 2 and random(1, 2) == 1)",L("Bonjour, Docteur ! ... Pardonnez-nous si on vous regarde. On n'a pas l'habitude de vous voir dehors.¦Doctor! ... Sorry. You're still outside. Takes some getting used to.")),
   ("("+Dsl.Sg("SEPT")+" == 3)",L("La Cabine a parlé ! Elle a dit \"bonjour\". On ne sait pas encore ce que ça veut dire, mais on l'étudie.¦It spoke! The Box! It said: hello. We don't know what it means. We're studying it.","La voix de la Cabine est celle d'une dame. On ne s'y attendait pas du tout, il a fallu changer les prières.¦It's a lady. We weren't expecting that. We've changed the prayers.")),
   ("("+Dsl.Sg("SEPT")+" == 4 and random(1, 2) == 1)",L("Quelqu'un nous écoute, dans la Cabine, pour de vrai ! Hier, on l'a entendu renifler.¦Somebody's listening to us. For real. Yesterday we heard a sniffle.")),
   ("("+Dsl.Sg("CABPAR")+" == 1)",L("La Cabine est partie ! Ce matin, avec un bruit ! On ne sait plus dans quel sens se mettre à genoux.¦The Box is gone! This morning, with a noise! We don't know which way to kneel anymore.","Il est revenu, donc. Et personne ne l'a vu. On avait tellement répété.¦So he came back. And nobody saw him. We'd rehearsed so much.")),
   (null,L("Vous savez, c'est beaucoup plus grand dedans que dehors.¦It's bigger on the inside.","Le Docteur a dit qu'il allait revenir, mais il n'a pas dit quand. C'est pour ça qu'il faut avoir la foi.¦He said: I'll be right back. He didn't say when. That's faith.","Mon grand-père a entendu le bruit de la Cabine. Ca faisait \"vworp\". Mon oncle dit \"vwooorp\", et la famille est fâchée depuis.¦My grandfather heard the noise. Vworp. No: vwooorp. We still argue about it.","On ne frappe pas à la porte de la Cabine. Le dernier qui l'a fait a attendu qu'on lui ouvre jusqu'à sa mort. Il est enterré devant.¦We don't knock. The last one who knocked is still waiting for an answer. He's buried out front.")));
  foreach(var who in last3) Voice(who); last3.Clear();
  // Providence's guard, in the one uniform the crates ever brought. Registered last: script numbers must not move.
  Crowd("BOPOLIC","Garde de Providence","Garde du Mérite¦Merit guard","Il porte un uniforme bleu d'avant-guerre, avec une casquette et des boutons dorés. Il surveille la rue, au cas où quelqu'un y serait pauvre.¦A blue pre-War uniform, cap and brass buttons included. It watches the street, in case somebody's being poor in it.","Au voleur ! Ou pire, au pauvre !¦Stop, thief! Or worse: stop, pauper!",6,Acts(6,null,null),
   ("("+OVER+")",L("Depuis qu'il n'y a plus de caisses, on ne me paie plus. Je garde quand même l'uniforme, au cas où quelqu'un voudrait être arrêté.¦No more crates, no more pay. I'm keeping the uniform. You never know, somebody might want arresting.","Cette semaine, j'ai arrêté trois personnes pour vol de chou. C'était le même chou.¦I arrested three people for stealing a cabbage. It was the same cabbage.")),
   ("("+Dsl.Sg("MAIRE")+" == 4 and random(1, 2) == 1)",L("Le maire dit que vous êtes un ami. Il disait ça du dernier, aussi, et on a fini par le raccompagner à la route.¦The mayor says you're a friend. He said that about the last one, too. We walked him out.")),
   ("("+Dsl.Sg("MAIRE")+" == 3 and random(1, 2) == 1)",L("Je garde le nouveau maire. C'est plus facile qu'avec l'ancien : c'est une statue, et personne ne lui en veut encore.¦I guard the statue. Easier to protect than the last one: nobody holds a grudge against it yet.")),
   ("("+Dsl.Sg("MAIRE")+" == 2 and random(1, 2) == 1)",L("J'ai fait don d'un bouton doré, comme tout le monde. Je l'ai repris au pauvre à la sortie.¦I gave a button, same as everybody. A brass one. Took it back off the pauper at the gate.")),
   (null,L("Vous êtes seulement de passage. Ce n'était pas une question.¦You're just passing through. That wasn't a question.","On n'a pas besoin de prison, à Providence. On a la route.¦We don't have a jail. We have the road.","Le mois dernier, j'ai dû chasser mon propre frère, parce qu'il toussait. Il a été très digne. A part la toux.¦I ran my brother out last month. He was coughing. Very dignified, otherwise.","Mon uniforme est tombé d'une caisse, et la matraque aussi. Pour le reste, il faut du talent.¦The uniform fell out of a crate. So did the nightstick. The rest is talent.")));
  // The rope of the Odds and the Evens, at the Zero; and what is left of the Roadcutters when Carmin is dead: they follow the player to Tribute.
  foreach(var who in last4) Voice(who); last4.Clear();
  Crowd("BOCORDE","Hommes a la corde","Homme à la corde¦Rope man","Un homme de Vis-à-Vis. Il tient l'autre bout de la corde, et il n'en demande pas plus.¦A man from Loggerheads. He's holding the other end, and that's enough for him.","Serre ! Allez, serre !¦Pull! Pull!",4,Ropes(""),
   (null,L("Moi, je tiens le bout de la corde. On m'a pas dit pourquoi.¦I just hold the end. Nobody told me of what.","C'est pour leur bien, ce qu'on fait. C'est écrit nulle part, mais on me l'a répété plusieurs fois.¦It's for their own good. It's not written anywhere, but I've been told twice.","A l'aller, le chemin est long. Au retour, on est plus nombreux, alors ça passe plus vite.¦It's a long way out. There's more of us going back, it goes quicker.")));
  Crowd("BOEMBUS","Derniers Coupe-Route","Coupe-Route¦Roadcutter","Un Coupe-Route. Il a gardé le carnet de Carmin, et il l'a ouvert à la page qui parle de toi.¦A Roadcutter. He kept Carmin's notebook, open at your page.","Pour Carmin !¦For Carmin!",3,"procedure bo_state begin\n   if ("+Dsl.Sg("EMBUS")+" == 0) then set_obj_visibility(self_obj, 1);\n   else set_obj_visibility(self_obj, 0);\nend\nprocedure map_enter_p_proc begin\n   call bo_state;\nend\nprocedure critter_p_proc begin\n   variable someone; variable near; variable all; variable n; variable o;\n   if ("+Dsl.Sg("EMBUS")+" >= 1) then begin\n      if (local_var(0) == 0) then begin\n         set_local_var(0, 1);\n         call bo_state;\n         float_msg(self_obj, message_str(NAME, 102 + (tile_num(self_obj) % 3)), 2);\n         if ("+Dsl.Sg("TOUR")+" == 1) then begin   // Gontran turned the key: the bunker fires on them, for the first time in thirty years\n            critter_dmg(self_obj, get_critter_stat(self_obj, 35) - 5, 6 bwor 256);   // never the last blow: a death inside its own script would not run destroy_p_proc, and would not be counted\n            if ("+Dsl.Sg("TOURB")+" == 0) then begin\n               set_sfall_global(\""+Dsl.Key("TOURB")+"\", 1);\n               display_msg(message_str(NAME, 101));\n            end\n            if ((critter_state(self_obj) bwand 1) != 0) then return;\n         end\n         if ((tile_num(self_obj) % 2) == 0) then begin   // one in two goes for the caravan first: the list is read once, never on every turn\n            someone := 0; near := 12; all := list_as_array(0); n := 0;\n            while (n < len_array(all)) do begin\n               o := all[n]; n := n + 1;\n               if ((o != dude_obj) and (elevation(o) == elevation(self_obj)) and ((critter_state(o) bwand 1) == 0) and (has_trait(1, o, 6) == 234) and (tile_distance_objs(self_obj, o) < near)) then begin\n                  someone := o; near := tile_distance_objs(self_obj, o);\n               end\n            end\n            if (someone != 0) then attack_complex(someone, 0, 1, 0, 0, 30000, 0, 0);\n            if (someone != 0) then return;\n         end\n      end\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n      else if (anim_busy(self_obj) == 0) then animate_move_obj_to_tile(self_obj, tile_num(dude_obj), 0);\n   end\nend\nprocedure destroy_p_proc begin\n   set_sfall_global(\""+Dsl.Key("EMBUS")+"\", "+Dsl.Sg("EMBUS")+" + 1);\nend\n",
   ("0 == 1",L("Les tourelles du bunker se mettent à tirer. C'est la deuxième fois en trente ans, et cette fois, ce n'est pas sur l'âne.¦The bunker's turrets open fire. For the second time in thirty years. This time it isn't the donkey.")),
   (null,L("C'est lui ! Il est écrit page douze !¦That's the one! Page twelve!","Le chef t'avait noté au crayon !¦Boss had you down in pencil!","On va te gommer !¦We're rubbing you out!")));
  // The two at the back, whom Casimir takes when the player looks at the stones.
  Crowd("BOZERO2","Les deux du fond","Sans-numéro¦Unnumbered","Quelqu'un qui se tient toujours au fond, pour ne déranger personne.¦Somebody who keeps to the back, so as not to bother anyone.","Je m'en vais, je m'en vais !¦I'm going, I'm going!",6,Acts(6,Dsl.Sg("CORDES")+" == 4",null),
   ("("+Dsl.Sg("CORDES")+" == 2)",L("Quand ils sont venus avec la corde, vous vous êtes mis<^e> devant nous. On l'a vu, vous savez.¦You were standing in front of us when they came. We saw.")),
   (null,L("On est bien, ici, au fond. Personne ne nous remarque.¦It's fine, back here. Nobody notices us.","On ne prend pas beaucoup de place. On fait bien attention.¦We don't take up room. We've been careful.")));
  // The guard who welcomes the player behind the great door. Registered last.
  foreach(var who in last5) Voice(who); last5.Clear();
  Raw("BOBROUE","Brouette d'Anselme",0,null,@"
procedure start;
procedure use_p_proc;
procedure description_p_proc;

procedure start begin
end

// Trouvee avant d'avoir parle a Anselme, elle compte aussi : bobrouet.
procedure use_p_proc begin
   script_overrides;
   if (global_var(654) == 0) then begin
      set_sfall_global(""bobrouet"", 1);
      display_msg(message_str(NAME, 101));
   end
   else if (global_var(654) == 1) then begin
      set_sfall_global(""bobrouet"", 1);
      set_global_var(654, 2);
      display_msg(message_str(NAME, 101));
      display_msg(message_str(NAME, 102));
      give_exp_points(190);
   end
   else display_msg(message_str(NAME, 103));
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","Une brouette à la roue voilée, garée au bout du trottoir. Il y a de la terre de cimetière dessus.¦A wheelbarrow with a bent wheel, parked at the end of the sidewalk. There's graveyard dirt on it.","Au fond, sous un sac, il y a une botte bien cirée, et rien dans la botte. Il y a aussi un torchon de cuisine plein de graisse. Il sent très bon.¦At the bottom, under a sack, there's a nicely polished boot, and nothing in the boot. There's also a kitchen rag full of grease. It smells very good.","Dans cette rue, une seule personne fait la cuisine pour les autres.¦On this street, only one person cooks for everybody else.","La brouette est vide. Quelqu'un l'a lavée.¦The wheelbarrow is empty. Somebody has washed it.");
  Raw("BOPOMPE","Pompe des Rivets",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

// L'actionner montre la panne ; la reparer se fait avec la competence Reparation, une fois par jour.
procedure use_p_proc begin
   script_overrides;
   if (get_sfall_global_int(""boseau__"") == 2) then display_msg(message_str(NAME, 102));
   else if (get_sfall_global_int(""boseau__"") > 2) then display_msg(message_str(NAME, 106));
   else begin
      if (get_sfall_global_int(""bosupomp"") == 0) then set_sfall_global(""bosupomp"", 1);
      display_msg(message_str(NAME, 101));
   end
end

procedure use_skill_on_p_proc begin
   variable today;
   if (action_being_used == 13) then begin
      script_overrides;
      today := (game_time / 864000) + 1;
      if (get_sfall_global_int(""boseau__"") == 2) then display_msg(message_str(NAME, 102));
      else if (get_sfall_global_int(""boseau__"") > 2) then display_msg(message_str(NAME, 106));
      else if (get_sfall_global_int(""bopomjou"") == today) then display_msg(message_str(NAME, 105));
      else if (is_success(roll_vs_skill(dude_obj, 13, 0))) then begin
         set_sfall_global(""boseau__"", 2);
         set_sfall_global(""bosupomp"", 1);
         display_msg(message_str(NAME, 103));
         give_exp_points(300);
         set_global_var(0, global_var(0) + 10);
{FOLLOW}      end
      else begin
         set_sfall_global(""bopomjou"", today);
         set_sfall_global(""bosupomp"", 1);
         display_msg(message_str(NAME, 104));
      end
   end
end

procedure description_p_proc begin
   script_overrides;
   if (get_sfall_global_int(""boseau__"") == 2) then display_msg(message_str(NAME, 102));
   else display_msg(message_str(NAME, 100));
end
".Replace("{FOLLOW}",Dsl.Follow("SEAU")),"La vieille pompe de la rue. Elle est toute sèche, et il manque un écrou sur le côté.¦The street's old pump. It's bone dry, and there's a nut missing on the side.","Tu l'actionnes. Elle tousse, elle siffle, et il n'en sort rien. Il manque un écrou, et il a été dévissé très proprement. Avec un peu de réparation, elle remarcherait.¦You work it. It coughs, it whistles, and nothing comes out. There's a nut missing, and it was unscrewed very neatly. With a little repair work, it would run again.","L'eau coule, et elle est à tout le monde.¦The water's running, and it belongs to everybody.","Tu mets un autre écrou, et tu serres. La pompe crache, elle tousse, puis elle se met à couler, et toute la rue sort avec des casseroles. Un peu plus loin, Rosalie regarde son seau comme on regarde un chien mort.¦You put in another nut and tighten it. The pump spits, it coughs, then it starts running, and the whole street comes out with saucepans. A little way off, Rosalie looks at her bucket the way you look at a dead dog.","Tu serres très fort quelque chose qui n'avait pas besoin de l'être, et la pompe fait un bruit qu'elle ne faisait pas avant. Il vaut mieux la laisser reposer jusqu'à demain.¦You tighten something hard that didn't need tightening, and the pump makes a noise it didn't make before. Better let it rest until tomorrow.","Tu en as assez fait pour aujourd'hui. Reviens demain.¦You've done enough for today. Come back tomorrow.","Quelqu'un a emporté le levier. Depuis que le seau a augmenté, Rosalie ne laisse plus rien au hasard.¦Somebody has taken the lever. Since the price of a bucket went up, Rosalie leaves nothing to chance.");
  Crowd("BOPRADE","Monsieur Pradel","Monsieur Pradel¦Mister Pradel","Monsieur Pradel, une goule en veston. Il garde une main sur son portefeuille, par politesse.¦Mister Pradel, a ghoul in a sport coat. He keeps one hand on his wallet, out of politeness.","Monsieur ! Pas dans le bar !¦Sir! Not in the bar!",6,Acts(6,null,null),
   (Dsl.Sg("PRADEL")+" == 2",L("Quelqu'un a payé mon ardoise. Depuis, je commande debout. C'est très haut, finalement, un comptoir.¦Somebody paid my tab. I order standing up now. A counter's very high, when you get down to it.","J'ai offert une tournée à toute la salle, pour fêter ça. Je la réglerai demain.¦I bought the whole room a round, to celebrate. I'll settle up tomorrow.")),
   (null,L("J'ai de quoi payer, vous savez. Trente-deux tickets de rationnement, tous à mon nom.¦I can pay, you know. Thirty-two ration stamps, all in my name.","Le 22 octobre 2077, j'ai offert une tournée à toute la salle. On m'a applaudi.¦On October 22, 2077, I bought the whole room a round. They clapped.","Je règle demain. Ginette est au courant.¦I'll settle up tomorrow. Ginette knows.")));
  Raw("BOPUIT2","Puits des villages",0,null,(@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   if (cur_map_index == {RI}) then display_msg(message_str(NAME, 100));
   else if (cur_map_index == {VV}) then display_msg(message_str(NAME, 101));
   else if (cur_map_index == {RL}) then display_msg(message_str(NAME, 102));
   else if (cur_map_index == {EG}) then display_msg(message_str(NAME, 105));
   else if (cur_map_index == {NC}) then display_msg(message_str(NAME, 106));
   else if (cur_map_index == {PR}) then display_msg(message_str(NAME, 107));
   else if (cur_map_index == {PA}) then display_msg(message_str(NAME, 108));
   else if (cur_map_index == {BE}) then display_msg(message_str(NAME, 109));
   else if (get_sfall_global_int(""bopuits_"") >= 2) then display_msg(message_str(NAME, 104));
   else display_msg(message_str(NAME, 103));
end

// La pompe du Tribut : un joint taille dans une semelle, une fois par jour.
procedure use_skill_on_p_proc begin
   variable today;
   if ((action_being_used == 13) and (cur_map_index == {BK}) and (get_sfall_global_int(""bopuits_"") < 2)) then begin
      script_overrides;
      today := (game_time / 864000) + 1;
      if (get_sfall_global_int(""bopuitjo"") == today) then display_msg(message_str(NAME, 112));
      else if (is_success(roll_vs_skill(dude_obj, 13, 0))) then begin
         set_sfall_global(""bopuits_"", 2);
         display_msg(message_str(NAME, 110));
         give_exp_points(230);
         set_global_var(0, global_var(0) + 10);
      end
      else begin
         set_sfall_global(""bopuitjo"", today);
         display_msg(message_str(NAME, 111));
      end
   end
end
").Replace("{RI}",Dsl.Numbers["M_RI"].ToString()).Replace("{VV}",Dsl.Numbers["M_VV"].ToString()).Replace("{RL}",Dsl.Numbers["M_RL"].ToString()).Replace("{EG}",Dsl.Numbers["M_EG"].ToString()).Replace("{NC}",Dsl.Numbers["M_NC"].ToString()).Replace("{PR}",Dsl.Numbers["M_PR"].ToString()).Replace("{PA}",Dsl.Numbers["M_PA"].ToString()).Replace("{BK}",Dsl.Numbers["M_BK"].ToString()).Replace("{BE}",Dsl.Numbers["M_BE"].ToString()),"Rosalie pose la main sur son seau. C'est un dollar, et elle ne fait pas crédit.¦Rosalie puts her hand on her bucket. It's a dollar, and she doesn't give credit.","Il n'y a qu'un seau, et c'est Perpétue qui le tient.¦There's only one bucket, and Perpetua is holding it.","Tu bois. L'eau est fraîche. Sur la margelle, quelqu'un a gravé deux colonnes de chiffres, et elles sont égales.¦You drink. The water is cool. Somebody has carved two columns of figures on the rim, and they balance.","La pompe aspire de l'air. Il lui manque un joint, et n'importe quel morceau de cuir bien taillé ferait l'affaire.¦The pump sucks air. It's missing a gasket, and any well-cut piece of leather would do.","Tu bois. L'eau est claire, et tout le village te sourit. Pour de vrai, cette fois.¦You drink. The water is clear, and the whole village smiles at you. For real, this time.","Tu bois, et personne ne te demande rien en échange. C'est presque inquiétant.¦You drink, and nobody asks for anything in return. It's almost unsettling.","Tu bois. L'eau est tiède, elle a un goût de fer, et elle brille à peine.¦You drink. The water is lukewarm, it tastes of iron, and it hardly glows at all.","Tu bois. Sur la margelle, il y a une plaque : \"Don du Ciel. Prière de ne pas dire merci.\"¦You drink. There's a plaque on the rim: \"A gift from Heaven. Kindly refrain from saying thank you.\"","Quelqu'un tousse derrière toi. Ici, il y a aussi une file pour le puits, et tu n'as pas de numéro.¦Somebody coughs behind you. There's a line for the well here too, and you don't have a number.","Tu bois. L'eau est très froide. Moïse en tire un seau par jour, et il s'en sert pour laver les pierres.¦You drink. The water is very cold. Moses draws one bucket a day, and he uses it to wash the stones.","Tu tailles un joint dans la semelle de ta botte, et il tient. L'eau qui monte est brune, puis un peu moins brune, puis presque claire. Léonard boit dans ses mains, les yeux fermés, et il va chercher les petits.¦You cut a gasket out of the sole of your boot, and it holds. The water comes up brown, then a little less brown, then almost clear. Leonard drinks from his hands, his eyes closed, and goes to get the little ones.","La semelle se déchire en deux. Il te reste une botte et demie, et Léonard te regarde avec l'air de quelqu'un qui a déjà essayé.¦The sole tears in two. You've got a boot and a half left, and Leonard looks at you like somebody who's already tried it.","Il ne te reste plus assez de semelle pour aujourd'hui. Reviens demain.¦You don't have enough sole left for today. Come back tomorrow.");
  Raw("BOPRESS","Presses de l'usine",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure bo_look begin
   script_overrides;
   if (get_sfall_global_int(""bocran__"") == 1) then display_msg(message_str(NAME, 101));
   else display_msg(message_str(NAME, 100));
end

procedure use_p_proc begin
   call bo_look;
end

procedure description_p_proc begin
   call bo_look;
end

// Le cran de securite : Clovis attend qu'un doigt libere un lit ; repare, il en faut un de plus a l'usine.
procedure use_skill_on_p_proc begin
   variable today;
   if ((action_being_used == 13) and (get_sfall_global_int(""bocran__"") == 0)) then begin
      script_overrides;
      today := (game_time / 864000) + 1;
      if (get_sfall_global_int(""bocranjo"") == today) then display_msg(message_str(NAME, 104));
      else if (is_success(roll_vs_skill(dude_obj, 13, -5))) then begin
         set_sfall_global(""bocran__"", 1);
         display_msg(message_str(NAME, 102));
         give_exp_points(230);
      end
      else begin
         set_sfall_global(""bocranjo"", today);
         display_msg(message_str(NAME, 103));
      end
   end
end
","Une presse de l'usine. Il y avait un cran de sécurité, sur le côté, mais quelqu'un l'a limé pour aller plus vite.¦One of the factory's presses. There was a safety catch on the side, but somebody filed it off to go faster.","La presse, avec son cran de sécurité. Elle va moins vite, et tout le monde repart avec ses doigts.¦The press, with its safety catch. It's slower, and everybody goes home with their fingers.","Tu refais le cran de sécurité. Odile essaie la presse avec une carotte, et la carotte en ressort entière. Elle la regarde longtemps. \"Ils vont travailler moins vite. Il va me falloir un homme de plus.\"¦You put the safety catch back. Odile tests the press with a carrot, and the carrot comes out whole. She looks at it for a long time. \"They'll be working slower. I'm going to need one more man.\"","La presse se referme sur ta clé à molette et la coupe en deux. Odile ramasse les morceaux et les pèse, par habitude. \"D'ordinaire, ce n'est pas une clé que je ramasse.\"¦The press closes on your wrench and cuts it in two. Odile picks up the pieces and weighs them, out of habit. \"Usually it isn't a wrench I'm picking up.\"","Odile te surveille. Elle ne te laissera pas recommencer avant demain.¦Odile's watching you. She won't let you try again before tomorrow.");
  Raw("BOPUIZE","Puits du Zero",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   if (get_sfall_global_int(""bopuizer"") == 1) then display_msg(message_str(NAME, 103));
   else display_msg(message_str(NAME, 101));
end

// Une fois par jour, comme les jets des dialogues.
procedure use_skill_on_p_proc begin
   variable today;
   if (action_being_used == 13) then begin
      script_overrides;
      today := (game_time / 864000) + 1;
      if (get_sfall_global_int(""bopuizer"") == 1) then display_msg(message_str(NAME, 103));
      else if (get_sfall_global_int(""bopuizjo"") == today) then display_msg(message_str(NAME, 105));
      else if (is_success(roll_vs_skill(dude_obj, 13, -10))) then begin
         set_sfall_global(""bopuizer"", 1);
         display_msg(message_str(NAME, 102));
         give_exp_points(300);
         set_global_var(0, global_var(0) + 10);
      end
      else begin
         set_sfall_global(""bopuizjo"", today);
         display_msg(message_str(NAME, 104));
      end
   end
end

procedure description_p_proc begin
   script_overrides;
   if (get_sfall_global_int(""bopuizer"") == 1) then display_msg(message_str(NAME, 103));
   else display_msg(message_str(NAME, 100));
end
","Le puits du Zéro. Les rochers se sont éboulés dessus, et la chaîne pend dans le vide.¦The Zero's well. The rocks have come down on it, and the chain is hanging over nothing.","La manivelle tourne à vide. La chaîne a cassé, et des pierres bouchent le fond. Avec de la réparation, il remarcherait.¦The crank turns freely. The chain is broken, and stones are blocking the bottom. With some repair work, it would run again.","Tu remontes les pierres une par une, tu raccroches la chaîne, et le seau redescend. Il revient plein. Derrière toi, quelqu'un du Zéro va chercher une assiette, pour boire.¦You haul up the stones one by one, you hook the chain back on, and the bucket goes down again. It comes up full. Behind you, somebody from the Zero goes to fetch a plate, to drink from.","L'eau est claire. Tu bois, et personne ne te demande de quel côté tu es.¦The water is clear. You drink, and nobody asks which side you're on.","La chaîne t'échappe et retombe au fond avec un bruit long. Tu la repêcheras demain.¦The chain slips away and drops to the bottom with a long rattle. You'll fish it out tomorrow.","Tu as les mains en sang. Reviens demain.¦Your hands are bleeding. Come back tomorrow.");
  Crowd("BOSCRIV","Scribes du bunker","Scribe¦Scribe","Une robe de la Confrérie, avec de l'encre jusqu'aux coudes.¦A Brotherhood robe, with ink up to the elbows.","Pas les archives ! Tapez ailleurs !¦Not the archives! Hit something else!",7,Acts(7,null,Siege.Dies("BOSCRIV",Fall)),
   (null,L("J'ai classé la poussière par année. Il manque 2161. Quelqu'un a dû éternuer.¦I've filed the dust by year. 2161 is missing. Somebody must have sneezed.","On m'a demandé de réparer cette machine. Je l'ai inventoriée trois fois, et elle ne marche toujours pas.¦They asked me to fix that machine. I've inventoried it three times, and it still doesn't work.","Les paladins portent les armures, et nous, nous portons les paladins sur la liste.¦The paladins carry the armor. We carry the paladins, on the list.")));
  Raw("BOPORTC","Portail de la cage de Malor",0,null,@"
procedure start;
procedure map_enter_p_proc;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure map_enter_p_proc begin
   if (global_var({CAGE}) >= 2) then obj_unlock(self_obj);
   else obj_lock(self_obj);
end

// Tant que Malor tient ses prisonniers, c'est avec lui que ca se regle.
procedure use_p_proc begin
   if (global_var({CAGE}) >= 2) then obj_unlock(self_obj);
   else begin
      script_overrides;
      display_msg(message_str(NAME, 101));
   end
end

procedure use_skill_on_p_proc begin
   variable hard;
   variable night;
   variable quiet;
   if ((action_being_used == 9) and (global_var({CAGE}) < 2)) then begin
      script_overrides;
      night := (game_time_hour >= 2100) or (game_time_hour < 500);
      if (night) then hard := -30; else hard := -70;
      // De nuit et accroupi, il n'entend rien. Sinon il faut se battre pour eux.
      quiet := night and using_skill(dude_obj, 8);
      if (get_sfall_global_int(""bocagejo"") == (game_time / 864000) + 1) then display_msg(message_str(NAME, 104));
      else if (is_success(roll_vs_skill(dude_obj, 9, hard))) then begin
         obj_unlock(self_obj);
         if (quiet) then begin
            set_global_var({CAGE}, 3);
            give_exp_points(900);
            display_msg(message_str(NAME, 105));
         end else begin
            give_exp_points(380);
            display_msg(message_str(NAME, 106));
            set_map_var(5, 1);
         end
      end else begin
         set_sfall_global(""bocagejo"", (game_time / 864000) + 1);
         if (night) then display_msg(message_str(NAME, 107));
         else display_msg(message_str(NAME, 102));
      end
   end
end

procedure description_p_proc begin
   script_overrides;
   if (global_var({CAGE}) >= 2) then display_msg(message_str(NAME, 103));
   else display_msg(message_str(NAME, 100));
end
".Replace("{CAGE}",Dsl.G["CAGE"].ToString()),"Le portail de la cage. Il est fermé par un cadenas, et Malor porte la clé autour du cou.¦The gate of the pen. It's padlocked, and Malor wears the key around his neck.","Le cadenas tient bon. C'est Malor qui a la clé.¦The padlock holds. Malor has the key.","Au premier grincement, Malor se retourne et te regarde, sans un mot. Il va falloir régler ça avec lui.¦At the first squeak Malor turns around and looks at you, without a word. You'll have to settle this with him.","Le portail de la cage. Le cadenas pend, ouvert.¦The gate of the pen. The padlock hangs open.","Tu as déjà faussé le cadenas aujourd'hui. Il faut le laisser reposer jusqu'à demain, et laisser Malor se rendormir.¦You've already jammed the padlock today. Leave it alone until tomorrow, and let Malor go back to sleep.","Le cadenas s'ouvre dans ta main, sans un bruit. Odette pousse Denis devant elle. Il chuchote qu'il ne passera pas le premier devant une Paire, elle lui marche sur le pied, et ils disparaissent dans le noir. Malor ronfle, la clé autour du cou.¦The padlock opens in your hand without a sound. Odette pushes Denis ahead of her. He whispers that he won't go first in front of an Even, she steps on his foot, and they vanish into the dark. Malor is snoring, the key around his neck.","Le cadenas s'ouvre, et le portail grince comme un vieux chien. Malor se retourne. \"Tu casses mon outil de travail.\" Son associé a déjà son arme à la main.¦The padlock opens, and the gate squeals like an old dog. Malor turns around. \"You're breaking my tools.\" His partner already has his gun in his hand.","Le crochet glisse. Malor cesse de ronfler, il dit \"trois cent un\" dans son sommeil, et il se remet à ronfler. Ce sera pour demain.¦The pick slips. Malor stops snoring, says \"three hundred and one\" in his sleep, and starts snoring again. Tomorrow, then.");
  // The storeroom of the vault: lockers and chests that were there already, now locked. Registered last.
  Raw("BOMAGAS","Magasin de l'abri",1,null,Locked(-20,"         if (is_success(do_check(dude_obj, 0, -2))) then begin   // Strength: it opens, and everybody hears it\n            obj_unlock(self_obj);\n            if ("+Dsl.Sg("ACCES")+" == 0) then set_sfall_global(\""+Dsl.Key("ALERTE")+"\", 1);\n            display_msg(message_str(NAME, 103));\n         end else display_msg(message_str(NAME, 104));\n")+"procedure description_p_proc begin\n   script_overrides;\n   if (obj_is_locked(self_obj)) then display_msg(message_str(NAME, 105 + (tile_num(self_obj) % 3)));\n   else display_msg(message_str(NAME, 108));\nend\n",LockTexts.Concat(new[]{
   "Tu fais levier de toutes tes forces, et la porte cède avec un bruit de casserole. Tout l'abri l'a entendu, et chacun a dû penser que c'était prévu.¦You lean on it with all your might, and the door gives with a noise like a dropped saucepan. The whole Vault heard it, and everyone must have assumed it was scheduled.",
   "La tôle plie un peu, mais elle ne cède pas.¦The metal bends a little, but it won't give.",
   "Magasin de l'abri. L'étiquette dit : \"A n'ouvrir qu'en cas de fin du monde.\" Quelqu'un a ajouté au crayon : \"Laquelle ?\" C'est fermé à clé.¦Vault stores. The label says: \"Open only in the event of the end of the world.\" Somebody has added in pencil: \"Which one?\" It's locked.",
   "Magasin de l'abri. L'étiquette dit : \"Matériel de survie, réservé aux survivants.\" C'est fermé à clé.¦Vault stores. The label says: \"Survival equipment. Survivors only.\" It's locked.",
   "Magasin de l'abri. D'après la fiche collée dessus, le contenu est vérifié tous les ans depuis 2077, et personne n'a jamais eu la permission de s'en servir. C'est fermé à clé.¦Vault stores. According to the sheet stuck on it, the contents have been checked every year since 2077, and nobody has ever been allowed to use them. It's locked.",
   "Un rangement du magasin de l'abri. La serrure est ouverte.¦Storage from the Vault's stores. The lock is open."}).ToArray());
  // Only words, read by gl_boulon: what changes in the reputations.
  Raw("BOREPUT","Reputations",0,null,"\nprocedure start;\nprocedure start begin\nend\n",Fame.Texts());
  // ---- the trial of the disk: the chest of Harmony, the door of the bunker, and the candidates who failed.
  foreach(var who in last6) Voice(who); last6.Clear();
  Raw("BOPORTB","Porte du bunker",0,null,"\nprocedure start;\nprocedure use_p_proc;\nprocedure use_skill_on_p_proc;\n\nprocedure start begin\nend\n\n// De l'interieur, elle s'ouvre toujours.\nprocedure use_p_proc begin\n   if (source_obj == dude_obj) then begin\n      if (("+Dsl.Sg("EPREUV")+" < 4) and (tile_num(dude_obj) > tile_num(self_obj))) then begin\n         script_overrides;\n         display_msg(message_str(NAME, 100));\n      end\n   end\nend\n\nprocedure use_skill_on_p_proc begin\n   if ("+Dsl.Sg("EPREUV")+" < 4) then begin\n      script_overrides;\n      display_msg(message_str(NAME, 101));\n   end\nend\n",
   "La porte du bunker est fermée. L'initié tient la clé contre lui et fait non de la tête, l'air vraiment désolé.¦The bunker door is locked. The initiate holds the key against his chest and shakes his head, looking genuinely sorry.","Ce n'est pas la serrure, le problème. Ce sont les quatre tourelles qui regardent tes mains.¦The lock isn't the problem. The four turrets watching your hands are.","Quatre personnes attendent sur la route, devant le bunker. Elles ne disent pas un mot. L'une d'elles porte une ardoise autour du cou, et elles regardent toutes ton sac.¦Four people are waiting on the road, in front of the bunker. They don't say a word. One of them has a slate around her neck, and they are all looking at your bag.");
  Crowd("BORECAL","Les recales","Candidat recalé¦Failed candidate","Quelqu'un qui a répondu au hasard, devant un coffre. Depuis, il n'a plus de voix, et beaucoup de temps.¦Somebody who guessed, in front of a chest. He has had no voice ever since, and a lot of time.","...¦...",3,Slates(false),
   (null,L("[Il écrit à la craie, sur une ardoise : LE DISQUE.]¦[He writes in chalk, on a slate: THE DISK.]")));
  foreach(var who in last7) Voice(who); last7.Clear();
  foreach(var who in last8) Voice(who); last8.Clear();
  Underground(); Bottom();
 }
}
