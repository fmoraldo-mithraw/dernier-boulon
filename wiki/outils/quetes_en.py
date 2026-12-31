# -*- coding: utf-8 -*-
"""The English text of the quest wiki. Same quests, steps and outcomes as quetes.py, in the same order: the pictures come from there.
“...”: a reply or a word of the game, word for word; wiki.py checks that it still exists in the English half of content/."""
EN=[]
def page(cle,titre,intro,partie=1): EN.append(dict(cle=cle,titre=titre,intro=intro,partie=partie,q=[]))
def q(num,titre,qui,etapes,issues,note=''): EN[-1]['q'].append(dict(num=num,titre=titre,qui=qui,etapes=etapes,issues=issues,note=note))

page('dernier-boulon','Last Bolt and the Rivets','Last Bolt is south of the Den, and shows on the world map from the start. The Rivets are its lower district: you walk there, through the bottom of the map.')
q('680','The rats in the cellar','Basile, the mayor',[
 'Talk to Basile: “Can I help you with anything?”, then “All right, I\'ll take care of it.”',
 'Take the ladder down, in the middle of the factory. Kill **every** rat in the cellar, then those in the tunnels right below. A very big rat waits at the far end: bring stimpaks.',
 'Go back to Basile: “I cleaned out the cellar and the tunnels. There isn\'t a rat left alive.”'],
 [('Rats dead','$100, 150 XP, karma +10')],'You can also kill the rats first and ask for the money afterward.')
q('681','Firmin\'s son','Firmin, the merchant',[
 'Talk to Firmin: “You keep looking over at the door. Is something wrong?”, then “I\'ll go find him.”',
 'Léo is in the tunnels, under the factory cellar. If the rats are gone, tell him: “The rats are all gone. You can go home.” With 7 Charisma or 50% Sneak, you can walk him out past the rats.',
 'Go back to the store: “So, did Léo get home all right?”'],
 [('Léo gets home','a jacket, two stimpaks, 150 XP, and better prices at Firmin\'s'),('Léo dies','quest failed: Firmin throws you out')])
q('682','The generator','Odile, at the factory',[
 'Ask Odile for work: “What kind of work?”',
 'The spare part is in a metal crate, in the factory cellar.',
 'Fit it to the generator, at the back of the workshop. With 40% Repair, you can also try without the part.',
 'Go back to Odile: “The generator\'s running again.”'],
 [('Generator fixed','$150, a knife, 190 XP')])
q('683','The stolen parts','Odile, at the factory',[
 'After the generator, ask Odile: “Is there something else wrong at the factory?”',
 'Search the crate at Nino\'s place. It is padlocked: his grandmother has the key, or else Lockpick or a crowbar.',
 'Talk to Nino: “I found the crate at your place. With the factory\'s stamp on it.” He steals to treat his grandmother. Give him a stimpak or two healing powders, and he puts everything back.',
 'See Odile: “I know who\'s been helping himself to your stock.”'],
 [('“It\'s Nino, but he did it to treat his grandmother. Give him a chance.” (Speech, easy)','he keeps his job: $100, 230 XP, karma +30'),
  ('“It was the rats. They carry off anything shiny.” (Speech, if Nino gave everything back)','$50, 190 XP, karma +10'),
  ('“It\'s Nino. He\'s selling the parts to a trader.”','he is fired: $100, 110 XP')])
q('684','The hatch in the tunnels','Basile',[
 'Once the rats are gone, ask Basile: “Is everything all right, now that the rats are gone?”, then “All right, I\'ll go take a look.”',
 'At the far end of the tunnels, speak into the intercom next to the hatch. Several ways to open it: the password, “red copper”, which Ferdinand gives; the tag taken from Big Mama, the big rat; a tall story (Speech); or “[Unscrew the casing and look for the right wire.]” (Science).',
 'You come out in front of Vault 47. Look around, then go back to Basile: “I saw what\'s under the hatch.”'],
 [('“It\'s a Vault. There are people living in it, and they\'ve been studying you for generations.”','$100, 230 XP, karma +15'),
  ('“Just an old storeroom, completely empty. [Lie.]”','$50, 80 XP, karma -10; you must lie to become Vasseur\'s agent')])
q('679','Ferdinand\'s remedies','Nino, or Marcel',[
 'Ask Nino: “Who is this trader who gives you remedies?” (or listen to Marcel\'s stories, in the Rivets)',
 'Make Ferdinand talk. With 7 Perception: “It says "Vault 47" on the label, and the glue is still wet.” Otherwise: Doctor, Speech, or the delivery slip kept by Séraphin, in Providence.',
 'Settle the matter with him.'],
 [('Take his account book (Steal) and hold it under his nose, scare him (Speech) or give him $100','he treats Josette for free: 190 XP, karma +20'),
  ('Cure Josette first, then “Josette is cured. You can pack up your powders.”','190 XP, karma +10'),
  ('“We split it fifty-fifty, and I didn\'t hear a thing.”','$150, 110 XP, karma -20'),
  ('Report him to Vasseur: “Ferdinand is selling the remedies you give him.”','110 XP')])
q('691','Josette\'s cough','Josette, Ferdinand or the infirmary',[
 'Something made in the Vault makes Josette cough. Nurse Solène (Vault, level 1) can make the remedy, but she needs a gray mold: “Josette\'s cough comes from something the Vault makes. Did you know?” Brother Lambert, in the bunker, can make it too.',
 'Go to Harmony. A few steps from the well, a steel hatch leads down to substation 61.',
 'Take the right strain, gray and thick as fur, at the end of the tunnel. The other trays are useless. Watch out for the gas and the animals.',
 'Bring it to Solène or Lambert: you get the remedy (450 XP).',
 'Give it to Josette: “Drink this. It\'s the real remedy, this time.”'],
 [('Josette recovers','260 XP, karma +25')],'Keep a dose if you also want to treat Lazare or the sick of Providence.')
q('661','Telling Firmin the truth','Iris, while she travels with you',[
 'Iris wrote the reports that led Léo down there. When she asks you what to do: “I\'d tell him the truth.”',
 'Take her to Firmin: “There\'s somebody here who\'d like to talk to you.”',
 'See him again later, “What about Iris? Would you be willing to see her again?”, then with her: “Iris is here. She brought the nine pages.”'],
 [('She confesses','600 XP, karma +20'),('He reads the nine pages','750 XP, karma +10'),('“Don\'t say anything. It would ease your mind more than his.”','230 XP, and the quest ends there')])
q('654','Anselme\'s dead','Anselme, the gravedigger (Rivets)',[
 'Anselme keeps losing his dead: “I\'ll look into it. Any leads?”',
 'Look at the wheelbarrow, at the top of the street: there\'s a boot and a dishcloth in it. Go tell Anselme.',
 'The dead end up on skewers, at Bertille\'s. Talk to her, or turn her in.'],
 [('Turn her in to Anselme','$150, 380 XP, karma +10'),
  ('Find her gecko meat: ask Onésime, in Tribute, then “Tribute can deliver you twenty geckos a month, for some nails and a chair.”','530 XP, karma +25'),
  ('Talk her into serving rat (Speech)','450 XP, karma +20'),
  ('“Give me three hundred dollars, and I didn\'t see a thing.”','$300, 150 XP, karma -30')])
q('653','Blaise, the ghoul','Simone, his neighbor (Rivets)',[
 'Simone wants him gone: “And you want him to leave, is that it?”',
 'Talk to Blaise. If you already know about the ghouls of Nine Hundred, you can tell him: “Your customers are still alive, in Nine Hundred.” He doesn\'t dare go without an invitation.',
 'Ask Dolores, the mayor: “The man who sold you your places would like to come and live here.” He owes them sixty claims.',
 'Go back to Blaise: “They want their money back. Show me your contract.” Read the back.',
 'Settle the matter with Dolores, then tell Blaise: “Nine Hundred is expecting you. Pack your suitcase.”'],
 [('“It\'s because you glow at night.”, then to Simone: “In the Den, people would pay to have a street with lighting.”','he becomes the street lamp: $100, 380 XP, karma +20'),
  ('“Article 9: he owes you his company, until the case is settled.” (if you read his contract)','300 XP, then he leaves: 530 XP, karma +10'),
  ('Pay $300, or “He lost the same door you did. He was number 901.” (Speech)','150 or 230 XP, then he leaves: 530 XP, karma +10'),
  ('“They\'re paying me to make you leave. Pack your suitcase.”','$100, 150 XP, karma -20')])
q('635','Clovis\'s bunk','Clovis, in his tent (Rivets)',[
 'Clovis is waiting for a worker to die so he can have the bunk. Talk to him.',
 'For the best job, first fit a safety catch on one of the factory presses, with the Repair skill.'],
 [('“The press has a safety catch, and Odile\'s hiring.”','230 XP, karma +10'),
  ('“I could put in a word for you with the factory boss.” (Speech)','300 XP'),
  ('“I saw an empty shack, the last one on the left. Move in.”','230 XP'),
  ('“I know some empty beds, and nobody screams there.” (if the bunker needs a recruit)','450 XP, karma +10; also settles the Brotherhood\'s recruit'),
  ('“Wait. At the factory, somebody always ends up screaming.”','80 XP')])
q('515','Rosalie\'s water','Rosalie, at the well (Rivets)',[
 'Rosalie sells water at a dollar a bucket, because the street pump is broken.',
 'Fix the pump, or send Hubert, from Nine Hundred: “The pump in the Rivets has broken down, and they\'re out of water.”',
 'See Rosalie again the next day. The pump is broken again: “That\'s a pretty thing you\'ve got in your hair.”',
 'Ask her where her wrench comes from, then decide.'],
 [('“That wrench, your mother used to turn it the other way.”, then get Basile to have the village pay ($100 or Barter)','she fixes every pump in the valley: 600 XP, karma +15'),
  ('Tell Gaston, at the Last Glass','she draws water for everybody: 300 XP, karma -5'),
  ('“One breakdown a week is believable. I want my cut.”','$150, 110 XP, karma -15'),
  ('Become her partner for $100 before fixing it, and come back the next day','your share: $250, 150 XP, karma -10'),
  ('“And the factory, does it let you sell the street\'s water?” (Barter)','Odile takes half: 230 XP')],'Fixing the pump is already worth 300 XP.')
page('abri-47','Vault 47','You get in through the hatch, at the far end of the Last Bolt tunnels. The first quest explains the badge and the elevator.')
q('685','The Good Neighbor Program','the whole Vault',[
 '**Getting in.** Regis, the guard, sends you to Brandt. You need a certificate from Solène ($60, a vaccine, or the Doctor skill), then a good reason or some money for Brandt: that gets you the level 2 badge. For level 3, ask Auguste for an audience. You can also force the elevator\'s reader (Lockpick, hard).',
 '**The console** is the black cabinet in Vasseur\'s room, on level 3, against the right-hand wall. Bruno gives the password, “password2”. You can also force your way in (Science).',
 '**First validation, technical.** Ask Bruno: “The console is asking for your technical validation.” Hold the valve (Repair), pay $150, or give him Colas\'s gasket.',
 '**Second, the code.** On the console, type 231077: it\'s the date of the last message from headquarters, which you can read in the mail.',
 '**Third, an empty listening room.** Ask Paulin: “I need the listening room to empty out for ten minutes.” (Speech or $100), or cut the headphones from the console (Sneak).',
 'Pick the ending in the console\'s menu, or take another route.'],
 [('Stop the program (three validations)','900 XP, karma +40'),
  ('**Broadcast the truth**: three validations and Auguste\'s findings (see [The four reports](#les-quatre-rapports))','1880 XP and karma +50, or 2250 XP and karma +60 if Iris speaks'),
  ('**A pact with Vasseur**: tell Basile the truth, talk him into being paid, then see Vasseur: “Last Bolt agrees to go on, provided it gets paid.” Auguste, her file, Science or Speech convince her','$300, 1130 XP, karma +60'),
  ('**Become her agent**: lie to Basile, then “Could you use somebody on the outside?”','$500 and then a salary, 530 XP, karma -50'),
  ('**Brandt\'s coup**: give him Vasseur\'s file, then accept','$800, a weapon, 750 XP, karma -40'),
  ('**Protocol 9** (first two validations): everyone in the Vault dies','600 XP, karma -250'),
  ('**Hand the Vault to the Brotherhood**, or attack it with them','see the bunker page'),
  ('**Steal the Listening Core**, which the Brotherhood wants','see the bunker page')],
 'Whichever ending you choose, the story goes on seven days later. See [The fourth button](#le-quatrième-bouton), but play it before you read it.')
q('686','Doctor Corbin\'s vial','Doctor Corbin (level 3)',[
 '“You wouldn\'t have any work for me, would you?” He gives you a vial of Serenity-7 to pour into the Last Bolt well.',
 'The well is on the west side of town. It\'s up to you.'],
 [('Pour it in, then go back to Corbin','$300, 230 XP, karma -30'),
  ('Give it to Basile: “I was paid to pour this in your well. It makes people happy with everything.”','230 XP, karma +15'),
  ('Lie to Corbin (Speech); easier if you rigged the sensor in the well','$300, 260 XP, karma +10'),
  ('Show him his study is worthless: “Your two groups, the treated one and the control, drink from the same well.”','560 XP, karma +20'),
  ('Pour it in the coffee at Loggerheads','530 XP, karma -30; see the anonymous letters')])
q('687','Vasseur\'s file','Brandt (level 1)',[
 'Brandt wants Vasseur\'s file: “That can probably be arranged. What would you pay?”',
 'It\'s in a locked cabinet, on level 3. Auguste has the key: bring him back the Harmony log, persuade him (Speech), or take it from his drawer (Steal).',
 'Decide who gets it. Célestin, in Loggerheads, can also make a fake for $100 or $200.'],
 [('To Brandt, the real one','$400, 230 XP'),('To Brandt, the fake','$400, 340 XP, and you keep the real one'),('To Vasseur, for $600','300 XP'),('To Vasseur, for free','380 XP, karma +5'),('Use it to get the pact','see the Good Neighbor Program')])
q('688','Getting Iris out','Iris Delmas (level 3)',[
 'Talk with Iris until she opens up, then ask her to leave. She refuses at first: see the next quest.',
 'When she agrees, she has to come off the register: Auguste, Brandt or Vasseur can do it.',
 'Go back for her: “Yes, let\'s go.”'],
 [('Through Auguste, her grandfather: “Your granddaughter wants to leave, and one stamp would do it.”','300 XP, karma +10'),('Through Brandt or Vasseur','110 XP'),('She joins you','300 XP, and a companion')],
 'If you destroy the Vault first, she refuses to come with you.')
q('662','Why Iris stays','Iris Delmas',[
 '“Have you never wanted to leave this place, and go and see them for real?” She worries about what her reports are used for.',
 'Ask Corbin: “What do you do with Iris Delmas\'s reports?” Doctor Edmée has a copy. You get the form.',
 'Bring it to Iris: “I\'ve seen what your reports are used for.”'],
 [('“[Give her the form.] It\'s because of your report that they chose Léo.”','380 XP, karma +10'),('“[Give her the form.] They used your reports. You couldn\'t have known.”','260 XP'),('Lie to her','150 XP, karma -10')])
q('689','Paulin\'s skewers','Paulin, the cook (level 3)',[
 'He wants three iguanas-on-a-stick: “Three iguanas on a stick, got it.”',
 'Bertille sells them, in the Rivets, and so do others in the game.',
 'Bring them to him.'],
 [('“Here are three iguanas on a stick. They\'re still warm.”','$200, 190 XP'),
  ('“I have deep-cave iguana. [Sell him the rats from the cellar.]” (Speech), or “[Sew three rats into a single iguana.]” (Doctor)','$200, 260 XP'),
  ('Have Bertille deliver, if she has stopped cooking the dead: “Forty-three meals, delivered under the factory. Would that interest you?”','$250, 340 XP'),
  ('“Here are three skewers. [Don\'t tell him who\'s in them.]”','$200, 300 XP, karma -40')])
q('690','The Harmony log','Auguste, archivist (level 2)',[
 'Ask him: “Has a case ever made you doubt?”, then “I can go and have a look, if you like.”',
 'Moses, the last resident of Harmony, has the log. He gives it for $300, for a promise (a true one, if Vasseur gave you the key to his room), for the sake of his dead (Speech), or at night, while he reads his names (Sneak). Narcisse, at the cemetery, sells it for $60.',
 'Bring it to Auguste: “I\'ve found the observer\'s log from Harmony.”'],
 [('To Auguste','530 XP, karma +20, and the key to Vasseur\'s cabinet'),('To Vasseur, for $700','230 XP, karma -30')])
q('663','The four reports','Auguste, after the log',[
 '“And the other villages, do you know what was done to them?” He\'s missing two reports.',
 'Célestin, the postman, has the one on Loggerheads.',
 'Séraphin has the one on Providence: $600, a good lie (Speech), or his strongbox. Careful, it is trapped: disarm it first (Traps), then open it (Lockpick).',
 'Bring both to Auguste: he gives you the **findings**.'],
 [('Read them at the console, to every village','see the Good Neighbor Program'),('Sell them to Vasseur, $1500','450 XP, karma -40'),('Give them back to Auguste once the program is over','230 XP')],'The findings themselves are worth 900 XP.')
q('637','The doctors\' quarrel','Edmée and Octave (level 3)',[
 'Edmée and Octave wrote the same paper. Hear them both out, then read their drafts (Science).',
 'Corbin had the idea before them: “2219, gratitude and gifts. Where did you get that idea, doctor?”',
 'At the complaints office: “I\'m looking for a complaint about presents, and people who don\'t say thank you.”',
 'Take the sheet back to Edmée: “I\'ve found the author of your idea. She was eight years old.”'],
 [('“Then put her name first. Lucie, age eight.”','450 XP, karma +10'),
  ('“Nobody else has read it. It would be a shame for your careers.”','$200, 230 XP, karma -10'),
  ('“I cut off the crates, and still no thank you.” (after redirecting Providence\'s Manna)','380 XP'),
  ('Side with one, the other or neither','150 XP')])
q('93','The inspector','Auguste (level 2)',[
 'The Vault has been waiting for an inspector since 2077. Agree to play the part.',
 'Inspect Paulin: “General inspection. Serve me today\'s special.” Right answer: taste it and show nothing. **An inspector never says thank you.**',
 'Inspect Bruno. Right answer: “Four centimeters.”',
 'Inspect Corbin. Right answer: “There is no 12-C.”',
 'Report to Auguste.'],
 [('“Compliant. Change your light bulbs.”','the Vault goes on as before'),('“Three positions are redundant. I\'m checking the box.”','three residents are thrown out'),('“Write that the inspector never came, and that nobody is coming.”','the Vault learns the truth'),('Two mistakes','you are found out, and the quest is lost')])
q('96','The man who counts','Vasseur (level 3)',[
 '“Does anybody here worry you? Besides me.” She would like Odilon to pass away.',
 'Odilon is on level 2. Listen to him before you choose.',
 'To save him, warn him, then ask Solène: “I\'d need a death certificate for Odilon. He\'s in very good health.”',
 'A dead man doesn\'t get through the great door by himself. Settle it with Regis: “I have a dead man to take out. He\'s in a bag.” (Doctor, Speech or $200)'],
 [('Get him out with a false certificate','750 XP, karma +20'),('Advise him to declare everything compliant','980 XP, karma +15'),('Kill him quietly (Repair or Doctor), then collect the bounty','$800, 1050 XP, karma -50'),('After saving him, make her believe he died (Speech, very hard)','$800, 600 XP')])
q('98','The gray paint','Bruno (level 3)',[
 '“Are you short of anything here?” He\'s out of gray paint.',
 'Gray powder sits in the drums of substation 61, under Harmony. Firmin sells yellow pigment, for $150.',
 'Bring Bruno what you found.'],
 [('The gray powder','$200, 680 XP, karma -5'),('The yellow','$100, 830 XP, karma +5'),('Redo the seal so that nobody ever has to paint again (Repair, very hard)','1050 XP, karma +10')])
q('90','The fourth button','a black envelope, seven days after the end of the program',[
 '**Warning, huge spoiler: play this quest before you read on.** In the Vault 47 elevator: “[The fourth button. It wasn\'t there yesterday.]”, then “[Press it.]”',
 '**Level 4.** The dormitory chief, the ghoul who glows, has the key. He sleeps in the corner room, at the far left end.',
 '**Level 5.** At the end of the corridor, behind the broken window, a single lectern is lit. Pick “[The last one. It has your name on it.]” A wrong answer hurts and locks you out until the next day.',
 '**Level 6.** Read the terminal in the break room: it gives the name of the missing man. Then go to the glass-walled room and vote in Paul Vernier\'s name: “Against.” You can also fight.',
 '**Level 7.** The false Basile has the key on his belt. Talk to him, and choose “[Don\'t answer.]” If you answer, the whole floor attacks.',
 '**Level 8.** The Director is in the reading room. Shut down the three pumps first, or he heals himself. Four turrets rise with him: the terminal against the wall, just before his office, stops them or turns them on him (Science, or the archivist\'s signature). There is a way to beat him with words: ask him the question nobody has ever asked him.',
 'Sit down at the screen behind him, and choose the fate of the four villages. “[Ask the screen which villages would believe you.]” helps you decide.'],
 [('**The microphone**: each village saves itself if it likes you enough','reputation 15 in Last Bolt, 5 in Harmony, 5 with the Evens and with the Odds, 10 in Providence; 3750 XP'),
  ('**Sit down**: all four are saved','“How are you?”: karma +30; “Carry on.”: $2000, karma -40; 3000 XP'),
  ('**Call whoever runs the Vault**','all four are saved; impossible after Protocol 9; 2630 XP'),
  ('**Sacrifice a village**','the other three live; karma -20 to -50; 2250 XP')],'Whenever the lift refuses, you can force its panel with Repair or Science. It\'s hard. Every village that is spared gains 60 reputation, except with “Carry on.”: from 50 on, they welcome you with open arms.')
q('447','Filing Unit 9','a robot (becomes a companion)',[
 'It is on level 5. Its track is caught in a drawer. Free it (Repair, easier with tools) or restart its program (Science).',
 'Offer it to leave: it is waiting to be relieved. Auguste can sign the order: “Under this Vault, there\'s a robot waiting for an archivist to sign his relief order.”',
 'Give it the order: “I have your relief order. It\'s signed by an archivist.”'],
 [('With Auguste\'s order','680 XP, karma +10'),('Tell it headquarters won\'t answer anymore, after beating the Director','530 XP'),('Imitate a director (Speech, very hard)','680 XP, karma -5'),('Wipe its memory (Science)','530 XP, karma -10'),('It joins you','380 XP')])

page('vis-a-vis','Loggerheads and the Zero','Two halves of a village on either side of a road: the Evens and the Odds. The Zero is the district next door, to the right of the map.')
q('666','The anonymous letters','Hortense or Célestin',[
 'Hortense is clutching a paper: “What\'s that paper you\'re clutching in your hand?”',
 'Listen to the rumors: Firmin, in Last Bolt (“Who buys ink from you, in Loggerheads?”); Achille (“Do you get letters too?”); Perpétue, at the well, about the suspects.',
 'Rumors aren\'t enough for Hortense. There is a draft in the postman\'s old satchel, locked, outside his place (Lockpick).',
 'Accuse Célestin, the postman, or report him to Hortense. Without the draft, Célestin may still confess (Speech or Science).'],
 [('“Célestin, the postman. I can prove it.”','530 XP'),('Get him to confess','150 XP, and a very handy forger'),('Reconcile everyone against Providence, at Achille\'s','900 XP, karma +10'),('Keep quiet for $200','190 XP, karma -15'),('Pour Corbin\'s vial in the Thursday coffee','530 XP, karma -30')])
q('652','Zoé and Zéphyrin\'s breakup','Zoé (the Zero)',[
 '“I can stop by Hortense\'s and Achille\'s, if you like.”',
 'Hortense pays $150: “Zoé is leaving her Odd, and she needs money.”',
 'So does Achille: “Zéphyrin is leaving his Even, and he needs money.”',
 'Go back to Zoé.'],
 [('“Here\'s the take: two hundred for you, a hundred for me.”','380 XP, karma +10, and $100 for you'),('Keep it all','$300, 150 XP, karma -15')])
q('651','Malor\'s two prisoners','Malor, slaver (the Zero)',[
 'Malor keeps Odette and Denis in a cage. Talk to him about the price.',
 'Hortense and Achille can pay $300 and $301 if you tell them.',
 'Free them.'],
 [('“Their neighbors are buying them back, and they apologize. [$601]”','680 XP, karma +35'),('“I\'ll take both. Open the cage. [$601]” ($400 if you are a slaver)','530 XP, karma +30'),('Steal the key, unscrew the hinge (Traps), turn his partner against him or scare him (Speech)','530 XP, karma +15 to +30'),('Fight him','possible, but dangerous')])
q('634','The fourth boot','Anicet or Léonie',[
 'Three brothers, on the Odd side, have three boots. Léonie, the widow across the road, has the fourth on her table.',
 'Get the boot: $80, Steal (easy), or let them work it out.',
 'To please everybody, ask Anselme, in the Rivets, for a fifth boot.',
 'Go back to Anicet.'],
 [('Five boots: “I\'ve got the widow\'s boot, and another the gravedigger gave me. With yours that makes five.”','530 XP, karma +15'),('Give them the fourth','300 XP'),('Talk the widow into taking them in (Speech)','300 XP'),('Sell it to them for $60','150 XP')])
q('514','Seven of us','Gédéon (the Zero)',[
 'Loggerheads can\'t stand odd numbers. Help Gédéon not to be seven anymore: have the dog counted, or sign up yourself.',
 '**Come back two days later**: Casimir is there, with a rope and two men.'],
 [('“Your godson Zéphyrin invites you to stay for dinner.” (if you told Zéphyrin about it)','680 XP, karma +25'),('Pull on the rope (Unarmed)','600 XP, karma +15'),('Win him over (Speech) or cut the rope (Steal)','530 XP, karma +15'),('Ask the dog what it thinks','380 XP, karma +10'),('Pay $150','300 XP, karma +10'),('Hand over two residents','$300, karma -40')])

page('providence','Providence and the Not-Yets','A rich village that is given everything, and, on the hill, those who are waiting to get in.')
q('669','The Manna','Sister Felicity',[
 '“But who gives you all these beautiful things?”',
 'Séraphin, at the store, has copper stamped Last Bolt.',
 'The Manna is a big cabinet, out in the street. Read its log, then set the needle.'],
 [('“[Set the needle on Last Bolt.]”','600 XP, karma +15'),('“[Set the needle on Loggerheads.]”','600 XP'),('“[Rip out the dial.]”','380 XP')],'Two days later, Providence gets no more crates: do its other quests first.')
q('668','The sick','Lazare, at the edge of Providence',[
 'Lazare coughs, and they drove him out.',
 'You need a remedy: see Josette\'s cough. Felicity is sick too: “You\'re coughing too.”'],
 [('Give it to Felicity if she takes Lazare back (Speech or Doctor)','530 XP, karma +25'),('Find Lazare a place with Zoé, at the Zero','450 XP, karma +25'),('Cure Lazare','300 XP, karma +25'),('Sell the remedy to Felicity, $600','230 XP, karma -5')])
q('727','The mayor\'s button','Fulgence, the mayor',[
 'He\'s missing a button, the day before the vote.',
 'Achille, in Loggerheads, has the same one on his jacket. Lazare knows a secret about the suit. Felicity can have the suit elected on its own.'],
 [('“I found you a brass button, from before the War.”','530 XP, karma +5'),('“Lazare told me about the crate, and about the hole under the pocket.”','$400, 380 XP, karma -10'),('“Sister Felicity agrees to elect the suit, without you.”','260 XP, karma +5'),('“Just say you gave that button to a poor man.” (Speech)','260 XP')])
q('378','Becoming somebody','Sister Felicity',[
 '“How does one become somebody, in Providence?” You have to collect three offerings of $60: Séraphin, the mayor and Honorine.',
 'Bring them back: “Here are the three offerings. It\'s all there.”',
 'On Sunday, give the reading. The rules: never thank Heaven, don\'t mention the poor, **end on “we”**: “"On Sunday the crates were on time. So were we."”, and at the end “"And if all of this was perfect, it is because we were here."”',
 'You are offered Evariste\'s chair.'],
 [('Sit down','900 XP, three super stimpaks, karma -20; Evariste ends up in the line'),('Refuse','750 XP, karma +20'),('“What if we added a thirteenth chair?” (8 Charisma)','980 XP, karma +15')],
 'Offerings: 450 XP. Reading: 900 XP.')
q('94','Very polite raiders','Fulgence, the mayor',[
 '“I\'ll take care of the defense.”',
 'Get ready: set traps (Traps), train the policemen (Speech), take over the bell (if you gave the reading). Each preparation removes two attackers.',
 '“Providence is ready. We\'re waiting for you know who.” Step out, and fight off the attack.'],
 [('Victory','$500, 680 XP, karma +10, plus 230 to 300 XP per preparation'),('Send them $400','380 XP')])
q('95','The crate of sugar','Honorine',[
 'Once you know about the Manna: “Do you keep an eye on the crates too?”',
 'Question Barnabé (at the Not-Yets), Séraphin and Sergeant Hilaire: “You\'ve got something white on your boots.”',
 'Give Honorine a name.'],
 [('Hilaire, with two clues (the real culprit)','1050 XP, karma +15'),('Take Hilaire\'s money: “I\'m very fond of flowers.”','$450, 380 XP, karma -20'),('Séraphin','80 XP, karma -5'),('Barnabé, who did nothing','80 XP, karma -25')])
q('650','The storehouse that never opens','Agathe, number 4 (Not-Yets)',[
 '“And nobody ever tried the handle?”',
 '“[Walk over and turn the handle in front of her.]” The door isn\'t locked.',
 'Decide what to do about it, with Agathe or Sister Charity.'],
 [('Charity opens it herself: “Do it. And take off the other glove too.”','530 XP, karma +25'),('Shout it to the whole line','300 XP, karma +15'),('Keep quiet for $60','150 XP, karma -5')],'Finding out is already worth 230 XP.')
q('649','A poor man who is too clean','Sister Charity (Not-Yets)',[
 '“I\'ll see what I can dirty.”',
 'Talk to Barnabé.'],
 [('“Charge them. Ten dollars a visit.”','$150, 380 XP, karma +5'),('“Leave this place. At the factory in Last Bolt you get dirty, but they pay you.”','300 XP, karma +15'),('“It\'s that, or they won\'t give anything anymore. Here\'s some mud.”','$150, 150 XP, karma -15')])
q('297','Number 3','Placide, number 2 (Not-Yets)',[
 'Number 3 in the line has died on his feet. Nobody wants to say so.',
 'Anselme, the gravedigger of the Rivets, can come for him: tell him about the man who died standing.',
 'Go back to Placide.'],
 [('“Somebody from the family has come for number 3.”','450 XP, karma +20'),('“[Take him away tonight, without anybody seeing.]” (Sneak)','300 XP'),('“A death has to be reported. I\'m going to tell Sister Charity.”','150 XP'),('“Leave him where he is. He waits better than any of you.”','80 XP')])

page('peage','The Tollhouse','The Contingencies, raiders under contract, hold the road and hand out receipts. The Vault console, or a meeting along the way, reveals the place.')
q('665','Three months\' pay','Captain Prudence',[
 '“Does the Vault pay you well?” They are owed $900.',
 'Claim the money from Brandt or Vasseur, in the Vault. Carmin, at the Relay, can also buy the debt.',
 'Four Contingencies are waiting for you on the Tollhouse road, and they want it all. Ask them for a receipt with their names on it (Barter), remind them the captain counts who\'s missing (Speech), or fight.',
 'Bring it back: “Here\'s the nine hundred dollars you were owed.”'],
 [('Give them the $900','530 XP, karma +10'),('Keep it all: “The Vault refuses to pay. [Keep the money.]”','$900, 150 XP, karma -10'),('Let Brandt pay them in bottles of Serenity-7','380 XP, karma -10')])
q('648','Colin\'s first holdup','Colin, apprentice raider',[
 'Colin tries to rob you: “[Put your hands up and give him $10.]”, or steal his gun (Steal, easy).',
 'Ask him: “So, you\'re a real raider now?” He needs real loot and a signed receipt.',
 'In the line, Ursule is in a hurry to be robbed: “There\'s a young raider over there with no customers. He doesn\'t take breaks.”',
 'Go back to Colin. He looked inside the bag.'],
 [('“Redding\'s straight ahead. You wanted to look after brahmin: she has one.”','he leaves for good: 380 XP, karma +20'),
  ('“Take these two stimpaks for the captain, and I\'ll have the bag delivered.”','300 XP, karma +15'),
  ('“A raider doesn\'t read the mail. Give it to the captain.”','$40, 150 XP, karma -25'),
  ('Sign the receipt yourself, for $50','110 XP, karma +5'),
  ('“You know the Brotherhood\'s recruiting? They supply the armor.” (if Hautmont is looking for a recruit)','300 XP; also settles the recruit')])
q('639','The man on the post','Fulbert, tied to the post',[
 'Fulbert has had three reminders. **He is executed after a few days**: don\'t wait.',
 'Negotiate with Prudence, or cut the rope.'],
 [('Find him an employer: ask Firmin, then “He has an employer now. Here\'s his advance. [$150]”','450 XP, karma +25'),('“[Cut the rope while they\'re counting the people in line.]” (Sneak, hard), or “[Slip a firecracker under the barrier, and wait for them to run.]” (Traps)','450 XP, karma +15'),('Pay $150','300 XP, karma +20'),('Prove they have the wrong man (Speech): another takes his place','380 XP, karma -10'),('Watch','110 XP, karma -30')])
q('351','The three signatures','Sidonie (becomes a companion)',[
 '“Give me those receipts. I\'ll get them signed.”',
 '**Léonie**, in Loggerheads: bring her the other boot of her husband\'s, which Sidonie keeps, or persuade her.',
 '**Anselme**, in the Rivets: find the name of the man with the harmonica, Fernand, or examine the body (Doctor).',
 '**Ginette**, in Nine Hundred: drink Gustave\'s glass (7 Endurance), fetch Mister Pradel, or persuade her.',
 'Hand over the receipts, then settle her leaving with Prudence: $300, some Barter, or the back pay.'],
 [('Three real signatures','680 XP, karma +10'),('Three forged ones, by Célestin, $150 (then a lie, Speech)','230 XP, karma -10'),('She joins you','380 XP')])

page('bunker','The Brotherhood bunker and Tribute','Tribute is the village on the surface. The bunker is underneath. The armored patrol, north of Last Bolt, tells you where it is.')
q('376','Getting into the bunker','Gontran, at the door',[
 '“What did those raiders take from you?” Three places appear on your world map.',
 '**The Unleaded filling station**: kill everyone, then take the targeting computer from the chest.',
 '**The Scrapyard**: the coolant regulator.',
 '**The Dead Farm**: the transmitter.',
 'Return all three to Gontran.'],
 [('All three items','$300, 750 XP and a gift for each one, then 1130 XP'),
  ('**The other way**, the old trial: the chest in the last house of Harmony (code **61**, the number of graves), then Ginette, in Nine Hundred, then the failed candidates outside the door','450 + 900 + 600 XP')],
 'The last survivor of each post carries the key to the chest. Killing Carmin counts as one of the three.')
q('672','The Brotherhood is looking for a Vault','Paladin Durance',[
 'Durance is with his patrol, then in the bunker. Once the Council knows, he only deals with somebody accredited.',
 'To steal the Listening Core from the Vault console: Traps or Repair, or a power cut bought from Gaspard.',
 '**The assault has to be prepared.** Once he has the address, Durance wants three things. One: the Roadcutters off the south road (kill Carmin, or send him to the Tollhouse).',
 'Two: the hours of the rounds. Odilon counts them; Gaspard takes bets on them, $100.',
 'Three: the great door. Set it on its terminal (Science), or talk to Regis about fresh air.',
 '**Or betray him.** Warn whoever runs the Vault, Vasseur or Brandt. You need a bolt, with Bruno, and an absurd order, stamped by Auguste. Then invite Durance in.'],
 [('Give him the Vault\'s address','$1000, a weapon, 750 XP, karma -30'),('“I have something better than the address: here\'s their Listening Core.”','$1200, 900 XP, karma -10'),('Send him digging in Harmony (Speech or Repair)','530 XP, karma +10'),('“I have something better: a Vault-Tec crate, still sealed.”','$500, 750 XP, karma +20'),('Hand him over to Vasseur or Brandt','$1000, a weapon, 900 XP, karma -20, then $1200'),('Bring him the Council\'s vote: no more breaking down doors','900 XP, karma +25'),('Storm the Vault, once everything is ready','$1500, a suit of armor, karma -100')])
q('375','The Doors and the Windows','Elder Hautmont (level 2)',[
 'Durance sends you to get accredited. You need four votes, or three including Aldric\'s.',
 '**Berthe**: settle the missing brahmin, or $300, or Barter.',
 '**Guibert**: beat his best recruit, or fight off the attack on Tribute.',
 '**Mélisande**: return Relic 213, or Science.',
 '**Ysolde**: fix something in front of her, or the village pump.',
 '**Aldric**: bring Josse\'s words, an order from Durance, or Speech (very hard).',
 'Go back to Hautmont, then decide the future of the bunker.'],
 [('Get elected','680 XP'),('A false letter from Auguste','380 XP, karma -10'),('**The Windows**: open up (with Ysolde or Mélisande)','1130 XP, karma +30'),('**The Doors**: lock down (with Aldric or Berthe)','$600, 900 XP, karma -25')])
q('645','Relic 213','Scribe Mélisande (level 2)',[
 '“I\'ll keep my eyes open. And my nose.” It\'s a toaster.',
 'Colas, on level 1, smells of toast. Hubert, in Nine Hundred, can give you another one.'],
 [('Return it to Mélisande','$250, 380 XP'),('“Keep it. But remember to open a window.”','380 XP, karma +10')])
q('644','A recruit','Elder Hautmont',[
 '“There aren\'t many of you left in this bunker.”',
 'Recruit Colin, at the Tollhouse, or Clovis, in the Rivets.',
 'Go back to Hautmont, then come again the next day: the bed is empty.',
 'Gontran, at the door, heard him go out: “The new recruit went out last night. Did you see him?”',
 'At Léonard\'s, in Tribute: “There\'s a young man from the bunker in your house.”',
 'Give Hautmont your answer: “I\'ve found your recruit.”'],
 [('Have Léonard write: “Write to them. Ask for him.”, then “Read this. The village is asking for him, and it\'s signed.”','liaison officer: 380 XP, karma +15'),
  ('“He didn\'t leave. He\'s on assignment with the village.” (Speech, hard)','the same, without the letter'),
  ('“He got scared. He\'ll be back tonight, if nobody asks him any questions.”','230 XP, karma -5')],'Either way, the Council pays afterward: $300, ammunition, 450 XP.')
q('638','The sunburn','Brother Lambert (level 1)',[
 'Josse\'s back is burned. “Who burned you like that?”'],
 [('Treat him (60% Doctor)','530 XP, karma +15'),('Solène\'s balm, from the Vault infirmary','530 XP, karma +15'),('Give him a super stimpak','380 XP, karma +15'),('Make the Council vote again: “[Slip behind Taillefer\'s chair, and speak for him.]” (Sneak)','600 XP, karma +15'),('Sell the story to Vasseur','$600, 300 XP, karma -10')])
q('171','The missing patrol','Elder Hautmont, or Brother Anselin himself',[
 '“Is everybody back home, down here?” Three brothers went down under Harmony.',
 'Go down to substation 61, through the hatch in Harmony. Anselin, the last one, is at the end of the tunnel.',
 'Examine his neck (Doctor): he is contaminated. A remedy cures him. Then walk him **to the ladder**.',
 'Tell Hautmont.'],
 [('Bring him back','$500, two super stimpaks, 680 XP, karma +10; +530 XP if you cured him'),('Leave him there','380 XP, karma -5, then $200 and 380 XP')],'Bringing him back untreated has consequences, a few days later.')
q('239','Relic 214','Scribe Mélisande',[
 '“There\'s a voice coming from your shelves.”',
 'Answer the machine: “Knowledge.”, then “Twelve.”, then “Yes. All twenty-eight. On October 23.”',
 'Discuss its future with Mélisande.'],
 [('Send it to teach school in Loggerheads (Speech, Lockpick at night, or if the bunker is open)','900 XP, karma +10'),('“What if the pupils came here, at night?”','680 XP')],'One wrong answer and you stand in the corner until the next day. Passing the exam is worth 750 XP.')
q('495','The missing brahmin','Onésime, elder of Tribute',[
 '“You look worried. Is it the next tribute that\'s bothering you?”',
 'Bring back a brahmin from the Tollhouse, or find ten gecko pelts.'],
 [('Bring back the brahmin','680 XP, karma +10'),('Ten gecko pelts','380 XP, karma +10'),('Talk Berthe into entering one that doesn\'t exist (Barter)','230 XP')])

page('relais','The Roadcutters\' Relay','Far to the southeast. Onésime, in Tribute, tells you where.')
q('694','The caravans held up','Onésime, then Carmin',[
 '“And the Brotherhood, can\'t it feed itself?” Onésime tells you about the Roadcutters.',
 'Go to the Relay and talk to Carmin.',
 '**To bring down the bunker**, see the next quest.',
 'Go back to Onésime. **If you killed Carmin, his men attack Tribute**: stay and fight.'],
 [('Kill Carmin and fight off the revenge','$300, 450 XP, karma +15'),('Send him to rob the Tollhouse: “Up north some raiders run a tollhouse, and they hand out receipts.” (Barter)','380 + 380 XP, $150')])
q('chute','The fall of the bunker','Carmin, at the Relay',[
 'Carmin wants proof: two suits of power armor, or the forward post emptied. Then a poison with no smell: Corbin makes it overnight, with three radscorpion tails (a very good Doctor can do without him).',
 'Onésime takes the animal: $200, a favor done, or a roll (Speech, Doctor).',
 '**Lambert checks the meat before the others.** Convince him (Doctor or Speech, hard), or have Célestin write a certificate ($200, or Speech). It\'s also the time to confess everything.',
 'Three days later, half the bunker is dead. **Guibert** is looking for the culprit: Speech, Doctor, Lambert\'s certificate, or a false accusation.',
 'Three acts of sabotage, as you choose, before you go back to Carmin. **The turrets**, with Gontran (Traps, or Speech). **The armory**: jam its locks (Lockpick, Traps or Repair on the door). **The radio**, on the lowest level (Repair or Science). A failed roll can be tried again the next day.',
 '“It\'s time.” Six of Carmin\'s people wait for you outside the bunker. Clear all three levels.',
 'Decide what becomes of Hautmont.',
 'Carmin wants to keep everything: Barter, all three acts of sabotage, or handing over Hautmont will get you your share.'],
 [('For yourself','about 4500 XP, $700 and a weapon; karma -40 at least'),('For Vault 47','the same, and $600 from Brandt'),('Ask Carmin for nothing','1130 XP, karma +10'),('**Tell Lambert everything**','900 XP, karma +60; the Brotherhood thanks you, Carmin much less')],
 'If the radio still works, four paladins from Lost Hills show up behind you. If the armory isn\'t jammed, the survivors keep their big guns.')
q('97','The third column','Carmin',[
 '“Do your two columns always add up?” He wants Théobald\'s route.',
 'Théobald is in Tribute. Steal the sheet from him (Steal, hard), or warn him: “Carmin sent me to take it from you.”',
 'Bring Carmin a sheet.'],
 [('The false sheet: a trap for the raiders','$600, 1050 XP, karma +15'),('The real one: Théobald dies','$600, 530 XP, karma -25')])
q('91','Rémi, page nine','Théobald (Tribute)',[
 '“Why two plates?” His son is held at the Relay. You have four days.',
 'Rémi is in the Roadcutters\' camp.',
 'Pay Carmin, or break Rémi out at night, between 9 p.m. and 5 a.m.'],
 [('“Your father sent me. Follow me, and don\'t sing.” (Sneak, at night)','980 XP, karma +15'),('Pay $600, or $300 if you get his sums right (528)','680 XP, karma +15'),('Keep the father\'s money','karma -15')])

page('neuf-cents','Nine Hundred','The town of the ghouls. Basile\'s petition points to it, among other things.')
q('643','The petition','Basile',[
 '“What\'s this sheet covered with X\'s?”, then “Give it here, I\'ll take it to them.”',
 'Read it to Dolores, the mayor.',
 'A support committee has followed you, with tools. Tell them who fixes their pump, if you know, or try Doctor, Speech, or a fight. If you let them through, ghouls die.',
 'Go back to Basile.'],
 [('Talk Hubert into a pump strike: “The whole valley\'s signing a petition to have you thrown out.”','230 + 680 XP, karma +20'),('Bring back the ghouls\' answer','150 + 450 XP, karma +15'),('Take $200 and lie to Basile','230 XP, karma -20')])
q('642','Who fixes the pump?','Hubert, repairman',[
 '“And what if somebody told them the truth?”',
 'Tell Firmin: “It\'s not a cousin. It\'s a ghoul: Hubert, from Nine Hundred.”',
 'Go back to Hubert.'],[('The truth is out','$100, a tool kit, 530 XP, karma +10')])
q('641','The lady in the green hat','Mister Forty-Four',[
 'He would like to know whether the lady with number 43 remembered him.',
 'Ask Vasseur, in the Vault: “In 2077, a Vasseur came in here wearing a green hat.”, or Blaise, in the Rivets.',
 'Bring back the answer.'],
 [('The letter, the hat that was kept, or a kind lie','300 XP, karma +15'),('Vasseur\'s truth','300 XP')])
q('640','Forty-three beds','Dolores, the mayor',[
 '“And if some room opened up in that Vault?”',
 '**Moses**, in Harmony, has sixty-one empty beds. **Vasseur** can also honor the receipts.',
 'Radscorpions have moved into the last houses. Kill them, or smoke them out with Moses (Outdoorsman).',
 'Go back to Dolores.'],
 [('“I\'ve found you sixty-one beds, in Harmony.”','830 + 230 XP, karma +35; the ghouls really do move'),('Through Vasseur','680 XP, karma +15'),('The Vault is open: let them in','680 XP, karma +25'),('Sell them the Vault a second time','$600, 380 XP, karma -30')])
q('636','The divorce','Hector and Hermine',[
 'Married since 2077, they want a stamp.',
 'Auguste, in the Vault: “Two ghouls from Nine Hundred want a divorce.” Or the mayor of Providence, who cuts ribbons.',
 'Bring them the paper or the ribbon.'],
 [('The mayor\'s ribbon','450 + 150 XP, karma +10'),('Auguste\'s stamp','380 XP'),('Talk them into staying together (Speech)','230 XP'),('“Officially, you both died in 2077. So your marriage is over.”','230 XP')])

page('church-city','Church-City','To the east. Rosalie, in the Rivets, talks about it. A church, ten faithful, and a blue police box.')
q('695','The Box','Brother Horace and Sister Clémence',[
 'Horace is waiting for the Doctor. Clémence would like to measure the inside.',
 'Open the Box. Tibère, the sexton, has had the key all along.',
 'Decide with Clémence what to tell people.'],
 [('“Go on, tell them the truth.”','380 XP, and the village splits'),('“Wait. What if we told them it\'s enormous instead?” (Speech)','$100, 380 XP, karma -5'),('“I won\'t open that Box. They look happy the way they are.”','150 XP'),('Become the Doctor: Doctor skill, or a lie (Speech)','230 XP')],'You can also send them Octave, the Vault\'s sociologist.')
q('374','Site 7','Vasseur (Vault 47)',[
 'Vasseur wants a voice in the Box. Take the speaker.',
 'Fit it in the Box, at Horace\'s (Repair).',
 'Choose: go back to Vasseur, or show Clémence the wire.'],
 [('Clémence connects the wire backward','680 XP, karma +20, and the Vault\'s listening room empties'),('“The speaker is in place at Church-City.”','$800, 450 XP, karma -25')])
q('372','Blandine\'s Doctor','Blandine (becomes a companion)',[
 'She is waiting for the Doctor, with her shoes on.',
 'You need **more than 120% in Doctor or Science**. Examine her, or answer her questions.'],[('She recognizes you','600 XP, karma +5'),('She leaves with you','380 XP')],'She is good at science and energy weapons, and carries a plasma pistol.')
q('docteur','Six questions','A man in a bow tie',[
 'Walk right past the blue box in Church-City, then travel, with at least 750 karma. This is a **special encounter on the world map**: one roll for each day on the road, and the more Luck you have, the more likely you are to meet him. If you leave without answering, you\'ll run into him some other day. He\'s hungry, and he\'s picky: “I\'ve also got breaded gecko. In fingers.”, then “Ask the first question.”',
 '**The Columns, at night.** Take the key from the altar and bring it back. The angels move as soon as you turn your back: face them, walk backward, or stand so that two of them look at each other. In daytime nothing happens.',
 '**The Swing.** Five questions. Tell the truth, even when it\'s ugly. If he closes his notebook, come back the next day.',
 '**The Weather Station.** Somebody is there, and you forget it the moment you turn around. Read your own notes, take the tape recorder from the locker and make it talk: “I want you to leave.” Then play the tape at the console, and “[Turn around.]”',
 '**Twin Wells.** Nobody may die, and you have ten hours. The water is the same on both sides: look at both wells, treat both children, then talk to Hank and Ida. Use a weapon even once and it\'s over, and he won\'t be back for a month.',
 '**The bus stop.** Keep his box for two weeks. A very polite gentleman will want to buy it, for more and more money. Don\'t sell it, don\'t open it.',
 '**The Betting Pit.** He gives you an order. Go and talk to her first: pay Rudge, or get in some other way, and read her logs. Then disobey: “She disobeyed, in 2077. She refused to fire.”',
 'Meet him again in front of the box: “So, about that key?”'],
 [('All six questions without a fault','the key to the box and the sonic screwdriver, 4000 XP, karma +50'),('With a fault (a death, the box sold or opened, the order obeyed)','the key only, 2000 XP')],
 'The box then takes the place of the car: touch it, the world map opens, and every click takes you there at once, with no encounter and no day lost. The screwdriver adds 40% to Lockpick, Repair and Science while you hold it. Take good care of it: he said he\'d be back. This quest has no line in the Pip-Boy.')

page('kermesse','The Funfair','A traveling fair that kills for laughs. You only find it by putting together the four pieces of its poster.')
q('446','The four quarters of the poster','Suzon, in Last Bolt',[
 'Suzon escaped. Listen to her, or promise her safety: she gives you the first quarter. “Where are the other three pieces of the poster?”',
 '**Pipo** is hiding in Nine Hundred. Rid him of the men after him, or persuade him (Speech).',
 '**The stand**, on the Loggerheads road, is booby-trapped: Traps, or a stone thrown from a distance.',
 '**Trumpet** is in Church-City: bluff (Speech).',
 'The camp then appears on your map. The Ringmaster offers you games.'],
 [('**Win two games**, then ask for “The prisoners.”','1500 XP, karma +40'),('**Fight** the whole troupe','karma for each raider killed; then free each prisoner by talking to them'),('**Blow up the powder keg**, at the edge of the camp','1880 XP'),('Take over the troupe','karma -300')],
 'Knife throwing: aim for the rope. The barrel is a game of chance. The arena is a real fight.')

NOMS=dict(terminal_tourelles='The security terminal',BODOCTE='A man in a bow tie',BOSILEN='Somebody',BOANTEN='The weather console',BOMARSH='Hank Marsh',BOIDAPE='Ida Pell',BOACHET='A polite gentleman',BORUDGE='Rudge',BOMACHI='The last of her series',BOGRANG='The barn, in Three Cisterns',trou_motel='The hole at the deep end',fil_repaire='A tripwire',registre4='The dormitory screen',sous_station='The station machine',terminal_porte='The great door terminal',sacoche='The postman\'s satchel',coffre_seraphin='Séraphin\'s strongbox',BOCHEFD='The dormitory chief',BOBASIL='Basile, the mayor',BOFIRMI='Firmin, the merchant',BOODILE='Odile, at the factory',BONINO='Nino',BOJOSET='Josette',BOLEO='Léo, in the tunnels',BORAT='The cellar rats',BORATG='Big Mama',BOPOLIC='A Providence policeman',BODEBOU='Number 3',BOPRADE='Mister Pradel',BOANSEL='Anselme, the gravedigger',BOTABLO='The booby-trapped stand',
 trappe_interphone='The hatch intercom',generatrice='The generator',caisse_piece='The metal crate',caisse_nino='The crate at Nino\'s place',presse='One of the factory presses',puits_boulon='The Last Bolt well',console='The program console',ascenseur='The elevator, level 1',armoire_vasseur='Vasseur\'s cabinet',trappe_bonne_entente='The hatch, near the well',coffre_disque='The disc chest',souche='The right strain',futs='The drums of gray powder',echelle_station='The substation ladder',manne='The Manna',brouette='The wheelbarrow',pompe_rivets='The broken pump',relique='Relic 214',pupitre='The lit lectern',terminal_pause='The break room terminal',valves='The screen of the four villages',coffre_poste1='The filling station chest',coffre_poste2='The Scrapyard chest',coffre_poste3='The farm chest',pompes='One of the three pumps')
q('201','The Ringmaster\'s list','The Ringmaster, once you\'re in the troupe',[
 'Take your place in the troupe (win two games), then ask: “Do you have any work for me?” The four names come in order, and each can be betrayed.',
 '**Pipo**, in Nine Hundred: kill him, or bring back a proof he gives you himself.',
 '**Blaise**, in the Rivets: kidnap him (Speech, $100 or Sneak), or warn him and bring back his jar (Speech or Science).',
 '**Suzon**, in Last Bolt: take her, or send her away and show her coin to the Ringmaster.',
 '**Malor**, at the Zero: kill him, or make him run (Speech or Barter).'],
 [('**Obey**','$4500 and 1950 XP; about -400 karma'),('**Cheat**','from $1700 to $3400, more XP; everybody gets away'),('Finish the list','$1000, combat armor, 1130 XP')],
 'If you put an end to the troupe afterward, talk to the people you had taken there: they\'ll leave.')
page('compagnons','The companions','Iris, Sidonie, Blandine and Filing Unit 9 each have something to settle. It starts when you talk to them while they follow you. Romance only comes after friendship, at least a day later, and with one person only.')
q('87','The stairs','Iris, while she follows you',[
 'Ask her: “You\'ve been somewhere else since this morning. What is it?”',
 '**Auguste**, in the Vault\'s archives, keeps the register and the stamp. He denies it at first: press him (Speech), steal the record (Steal), or come with Iris and 7 Charisma. If he\'s gone, the Vault\'s console holds the same record.',
 '**Moses**, in Harmony, remembers the last woman to arrive.',
 'Go down into the station under Harmony: the microphone in the tree kept everything.',
 '**On the way out, four Vault agents** want the tape back. Fight, hand over a blank tape (Steal), prove the tape no longer exists (Speech, hard), or let Iris talk to Rolande.',
 'Outdoors, give Iris the tape, and choose what you tell her about her grandfather.',
 '**The next day**, “You listened to the tape again last night.” Four minutes are missing at the end, and she knows the voice of the man who cut them out.',
 '**In Providence, the confrontation.** Go south with her, behind the last house: a gardener is singing off key. His three old colleagues don\'t want him to talk. First ask him if that\'s his voice, then lift the tape from his pocket (Steal), shame them (Speech), pay $600, tell them the Vault will never pay another pension if that\'s true, or fight.',
 'Talk to Iris about the four minutes.'],
 [('Tell her the truth','750 XP, karma +5; she writes to Auguste'),('Protect Auguste','750 XP'),('The four minutes found','830 to 1200 XP'),('**Romance**, as a man or a woman: the next day, then outdoors, in the evening after nine','450 XP')])
q('351b','The first receipt','Sidonie, while she follows you',[
 '“That pan that clangs when you run, where did it come from?” There\'s a mark engraved on the bottom.',
 '**Marcel**, at the Last Glass, knows his own work. If he\'s dead, ask Gaston.',
 'At the Tollhouse, with her, you have to dig under the parking lot: at night and quietly (Sneak), with a lie (Speech), for $200, or once nobody is left.',
 '**At the slightest noise, or if you paid**, four inspectors show up. Fight, pay $300, or let Sidonie quote them the regulations (Barter).',
 '**Anselme**, in the Rivets, gives the seller a grave ($50), or dig it yourselves.',
 'Take Sidonie to talk to Marcel. If you keep quiet, he raises the bottle: calm him down (Speech), step between them, or let her answer for it.',
 '“You haven\'t written anything since the Rivets.” Then, **the next day**: “You\'ve opened the book again.” Years ago, a pilgrim saw Lucien alive.',
 '**In Church-City, the confrontation.** South of the church, a man sells pans under that name. With 7 Perception, turn one of his pans over: the rest settles without an argument. Otherwise tell him about the partner, then ask for half on Marcel\'s behalf (Barter), or talk him into owning up (Speech), or fight.',
 'Talk to Sidonie about the pan seller in Church-City.'],
 [('Without the book, or with a properly filled receipt','1500 XP in all, karma +15; she stops deducting her $15 a day'),('He keeps the name, and pays its debts','1200 XP, karma +10; Marcel gets an envelope'),('He says who he is','1200 XP, karma +5'),('**Romance**, as a man: the next day, then outdoors, in the evening after nine','450 XP')])
q('372b','Tick, tick, tick','Blandine, while she follows you',[
 '“You stopped again, on the way up.” First, she has to be talked into it.',
 '**Solène**, in the Vault, or **Lambert**, in the bunker, will say what it takes. With 75 in Doctor, you can listen to it yourself.',
 'You need a watch that\'s never wrong. In Nine Hundred, somebody is very punctual; otherwise Hubert has one for $500.',
 '**Hubert** connects it with a small energy cell, and needs a night. With Repair, do it yourself.',
 '**At Hubert\'s, the watch is stolen overnight.** Aristide and his men are at the end of the street: fight, pay $600, steal it back, or talk to him about the time that\'s left. During that fight Blandine\'s heart stops: protect her.',
 'Have Solène or Lambert operate (three stimpaks, or a Doctor roll), or do it yourself (Doctor, hard). Her heart stops in the middle of the operation: keep a small energy cell or a super stimpak.',
 '“How are things, in there?” Then, **the next day**: “You turn around every time somebody coughs.”',
 '**In the Rivets, the confrontation.** By the graveyard, a doctor takes his money in advance and promises to come back. Ask him if he went to get the part, then get the truth (Speech, or Doctor by taking his pulse), or open his satchel (Steal). You can also fight his porters, but then Blandine won\'t get her answer.',
 'Talk to Blandine again.'],
 [('Her heart no longer stops','from 1050 to 1200 XP; she gains 25 hit points'),('The doctor gives the money back','1650 XP, karma +15, reputation +10 in the Rivets'),('The doctor goes back to see his patients','1650 XP, karma +5, reputation +5 in the Rivets'),('**Romance**, as a man who told her he isn\'t the Doctor: the next day, then outdoors, in the evening after nine','450 XP')])
q('447b','Late','Filing Unit 9, while he follows you',[
 '“Do you really have no name? Apart from Nine?” Remember what he remembers.',
 'The screen sealed into the wall, on the dormitory floor where he was found, keeps the mail room\'s list.',
 'Three names: only one fits his memories. A mistake costs a day.',
 'He needs proof: his badge stayed on the floor where you found him. **Unit 8** is wearing it, and thinks it\'s Raymond. Tell it its real name (Speech), unplug it (Repair), or fight.',
 'Take him to **Nine Hundred**, to the Bicentennial, then talk to him again.',
 '“That empty drawer doesn\'t close right, Raymond.” A registered letter is stuck behind it, and he means to deliver it.',
 '**In Loggerheads, the confrontation.** Four men, two from each side of the road, claim it. Read it through the envelope (Science), unstick it (Steal) or persuade Raymond to open it (Speech): then you decide whether to read it out loud or sell it. You can also sell it unopened, or fight.',
 'Talk to Filing Unit 9 again.'],
 [('He gets his name back, and better','1800 XP in all, karma +15'),('The letter read out loud','1430 XP, karma +10'),('The letter sold','$400, 830 to 1280 XP')],
 'If he lost his memories during the repair, the quest works all the same.')

# ---- part two: Junktown
page('depotville','Junktown','Junktown lies to the south, between Vault 13 and Vault 15. This part starts in the capital of the NCR and is meant for a character of level 10 or more. You can play it before, during or after Last Bolt.',2)
q('200','The camp in the hills','Ruth Maddox, who commands the garrison',[
 'In the capital of the NCR, in President Tandi\'s office, talk to Senator Howard Tibbets: “I\'m looking for work.” He marks Junktown on your map.',
 'In Junktown, in the palace quarter, talk to Commander Maddox: “What kind of work?”, then “All right. I\'m going.” Three soldiers and the Ranger Danvers will be waiting for you at the camp.',
 'At the camp, one man is guarding far more tents than he needs. Look closely at the tents and at the dust: something is missing.',
 'Go back and report. On the way, or outside the town gate, you\'re already needed somewhere else.'],
 [('Fight, with the soldiers','700 XP'),
  ('“You\'ve got beds for fifty, and I count six men.” (6 Perception), then talk him into leaving (Speech, or Outdoorsman: the mule tracks)','1000 XP, karma +10; the Khans you meet later remember it'),
  ('Burn the camp\'s supplies, between 8 p.m. and 6 a.m. (Sneak)','1000 XP, karma +5'),
  ('Your report to Maddox','$500, 500 XP')],
 'A camp emptied without killing anybody opens replies at the Station, under the Station, and at the end.')
q('252','Brown water','Walt Briggs, at the town gate',[
 'When you get back from the camp, Briggs comes to meet you: the pumping Station has stopped answering. Say yes, and the wagon takes you there at once.',
 'At the Station, masked Khans are pouring out a drum. Fight, or scare them off: “There are twenty soldiers behind me. Run.” (Speech). Either way, it\'s too late.',
 'A pale man in a blue jumpsuit puts his hands up. Let him tell you where he comes from: “A Vault. There\'s water in your Vault.” Then decide what becomes of him: “There\'s a doctor in Junktown who doesn\'t know what to give the sick. Go to her.”',
 'In town, an angry crowd is besieging Samuel Ott at the Water Office. Ask him “Can you prove that?”, then show the log to Harlan Pike. Science works too, and Sidonie can calm a crowd with her book.',
 'Go down the hatch, at the back of the Station. Take the service card from Ivo\'s body and insert it in the maintenance desk: the robots stop.',
 'Turn the valves in the order given on the wall notice: **blue, yellow, red**. A mistake burns you, and you have to start again. The level below drains.',
 'Tessa is hiding in a dry corner: “The way\'s clear. Go on up.”',
 'At the very bottom, Orhan and four Khans are waiting. Fight, or treat the one who\'s coughing: “He needs charcoal and clean water. He has an hour left.” (80 Doctor, or Doctor Abbott\'s advice).',
 'Read the drums: “[Wipe the label.]”, and taste the trickle of clear water: “[Taste it.]” Open the Khans\' chest too: the letter will come in handy.',
 'Go and tell the mayor what you read: “I found the drums. I read what\'s written on them.”, then “There is. Right at the bottom there\'s a trickle of clear water. It isn\'t coming from your reservoir.”'],
 [('The crowd: “[Show him the log.] Upper street, closed at four past noon. Go and count them.”','450 XP, karma +10'),
  ('The crowd: “Out. Maddox had sent them all off to take an empty camp. I was there, too.”','600 XP, karma +10; the town holds it against Maddox'),
  ('Get Ott out: “Put on a guard\'s jacket and go out the back.”','350 XP'),
  ('Do nothing: “[Step aside.]”','Ott is hanged, karma -60'),
  ('The verdict, at the mayor\'s','1200 XP, karma +10')],
 'At the Station you can also shut down the pump (Repair, or 7 Strength): the fountain stops, and fewer people drink. 400 XP, karma +10.')
q('sherif','The sheriff\'s cases','Sheriff Amos Lars, at the Junktown courthouse',[
 'His office is in the brick wing of the courthouse, on the square. “Would you have any work for somebody like me?” He has three cases, in any order you like.',
 '**Killian\'s rifle.** Talk to the drifter in the cell next door, then to Rose Darkwater. “[Look at the wall.]” helps you work out who\'s lying. Then tell the sheriff the truth, or buy the rifle back from Elias Corrigan (six hundred dollars, less with Barter, nothing with Steal) and return it to Rose. You can still bring the rifle back to Rose after telling the truth.',
 '**What\'s digging under the wall.** The burrow is inside the wall, behind the hospital, between two wrecks. Block it (Repair), bring the animals out and fight, or “[Lie down and listen.]” (Perception 6) to find another idea.',
 '**Eleven dollars.** Josef Adler has barricaded himself in at the end of Killian\'s quarter. Ask him first what the eleven dollars are for, then talk to Doctor Abbott and Samuel Ott. Paying for him doesn\'t help at all.'],
 [('The rifle is returned, or the truth is told','$100, 700 to 900 XP, karma +10 or +15'),('Accusing the drifter','$50, karma -25'),('The wall is saved','$150; leaving the animals alive is worth +10 karma'),('Adler puts down his rifle','$100, up to 900 XP, karma +20')],
 'These cases have no line in the Pip-Boy: the sheriff keeps it all in his ledger. “Where do my cases stand?”')

q('341','Erdem\'s hide','Erdem, at the Khan camp (becomes a companion)',[
 'At the Khan camp of the first mission, a man in red leather is chained to a stake. He only talks once the band has left or been beaten. “I can do something about that chain.”: Lockpick, Repair, Strength 8, or Small Guns at 90%. Then “Come with me.”',
 'Once he follows you, ask about his fingers or the hides he used to paint, then: “You only paint what you\'ve seen. Have you always followed the rule?”',
 'The hide is with Temur, in the cave under the Spring. Once Temur is dealt with: “[Look for the hide with him.]”',
 'Ask Doctor Abbott: “I need the names of the people who drank.” Speech, three stimpaks, or a lie.',
 'Anton Holm is waiting outside the hospital: talk to him while Erdem is following you. What you do then shows in the painting. Give him a day, then ask: “Is it dry?”, and “And now, where do we hang it?”',
 '**At the Khan camp, the confrontation.** “[Hang the hide with him.]” His old master turns up with three Khans, and wants it turned over. Erdem can answer him by himself, unless you shielded him in front of Holm. Otherwise: Speech, hand over the hide, or fight.'],
 [('He follows you','500 XP, karma +10; a marksman who hunts once a day'),('The master tightens the cord','900 XP, karma +10'),('The hide is hung','900 XP, karma +10, a suit of Khan armor')],
 'A romance is possible afterwards if you play a man.')
q('178','Gizmo\'s ledger','Gil Moretti, on the square in Junktown (becomes a companion)',[
 'He signs in at the sheriff\'s every morning: “What is it you sign in the morning?”, then “Why don\'t you leave?”',
 'Go and see the sheriff: “Gil Moretti signs your ledger every morning.” One of his cases solved is enough. Otherwise, $400 bail, Speech, or the page torn out (Steal).',
 'Once he follows you: “You were looking at that palace as if you\'d lost something there.” Then, in the collector under the Station: “[Look for the wall with him.]” The strongbox is trapped: Traps, Lockpick, or Perception 8.',
 'Choose what to do with the ledger: “We burn it.”, or show it, with Gil, to Rose Darkwater, the sheriff or the mayor.',
 'A day later: “You haven\'t said a word since the ledger.”, then “You didn\'t read all of it out loud that day.” There was a contract left.',
 '**At the Ford, the confrontation.** Go there with him. Kenji and Sons have been waiting for their money for eighty years, and they intend to do the job. If Rose has paid, or if the sheriff has copied the ledger, tell them so. Otherwise: $4000, Barter, Speech, or guns. First ask how much, and what happens afterward.'],
 [('He follows you','a .44 Magnum, and a few dollars won at dice every day'),('Rose pays','$500, 500 XP, karma +5'),('The sheriff copies it','600 XP, karma +10'),('The mayor buys it','$1000, 300 XP, karma -5'),('The house of Kenji leaves','900 to 1200 XP'),('The end','900 XP, karma +10')],
 'A romance is possible afterwards if you play a woman.')
q('345b','The color of their eyes','Danvers, at the barracks in Junktown, once it\'s all over',[
 'He\'s handing in his armor on Saturday, and has one visit left to make: “I\'ll take you there.” Ask him first: “What will you tell them?”',
 '**The cave under the Spring.** The names are missing. The photograph is still in Temur\'s chest: “[Take the photograph, for Danvers.]”',
 '**At the Spring, the confrontation.** Tell Sarnai: “I\'ve brought somebody. He was here, the morning of the seven.” A mother steps forward with her rifle.'],
 [('“[Give Danvers the photograph.]”','1500 XP, karma +20, and he stays at the Spring'),('A bucket, like Temur, if Temur is carrying water','1000 XP, karma +10'),('Speech','900 XP, karma +5'),('Step aside','600 XP')],
 'Only if Sarnai and her people are still at the Spring.')
q('ezra','Any ammunition you like','Ezra Pell, in Rose Darkwater\'s store',[
 'At his bench he makes twenty-five kinds of ammunition, from BBs to microfusion cells. “I\'ll take five boxes at a time.” to go faster.'],
 [('One box','half as much again as its normal price')])

page('eau-claire','Another source','The reservoir is lost for two hundred years, and the town is living off the convoys\' barrels. That trickle of clear water comes from somewhere.',2)
q('253','The surveyor\'s line','Samuel Ott, at the Water Office',[
 'Tell Ott: “Clear water. It comes out of the rock, under your tank.” He wants to know where the same water comes out elsewhere. He needs **two points**, in any order; pick from the steps below.',
 '**Crane\'s quarry.** The weeping wall is underground: “[Compare it with the glass from the works.]” Crane lets you by for $1000, or $400 with some Barter. Otherwise, raise the prisoners with Nell: a stick of dynamite, the key to the shed (it\'s with Crane\'s register), or a speech.',
 '**The Spring.** Sarnai only lets you into her cave with proof against Temur: the letter found under the Station, the page from Crane\'s register, or “Look at Orhan\'s hands.” if you spared him.',
 'The way in is a black mouth in the cliff, to the left of the pool. At the back of the cave, settle things with Temur (a duel, a fight, or talk him into facing his people), then compare the water in the river. His chest holds a piece of map: that alone is enough.',
 '**The Ford.** Jonas Hask has a dead surveyor\'s notebook. Stay and defend the convoy for a night, fix his wheel: “[Rebuild the hub.]”, pay $700, or steal it.',
 '**The man in blue**, if he told you about his journey, counts as a point too: “The man in blue comes from a place full of water. He walked for two days with the morning sun on his left shoulder.”',
 'Go back to Ott: “[Show him what you\'ve found.]” He draws the line, and a ravine appears on your map.',
 'In the ravine, clean the grating: “[Scrape off the moss.]”, then go and tell the mayor: “It isn\'t a spring. It\'s a Vault.”'],
 [('Two points','1800 XP'),('Temur\'s map: “[Give him Temur\'s piece of map.]”','1500 XP'),('The grating, then the mayor','3000 XP, karma +5'),
  ('Send the soldiers to take the Spring from the Khans','karma -90; thirty people die, and it isn\'t enough')],
 'At the Ford as at the quarry, the people you help come back at the end of the story.')
q('254','What\'s behind the grating','Helen Darkwater, the mayor',[
 'Open the grating in the ravine: “[Unscrew the grating.]” (Repair), 8 Strength, or call out. The water duct leads to Vault 48.',
 'The Overseer, Nathan Oakes, is on the first level, at the end of the corridor on the right: “Water. A whole town\'s been poisoned.” He agrees, as long as nobody touches the great door.',
 'Something is wrong. At the wall of letters: “[Compare two of them, from two different people.]” Then to Ada, on the pumps: “All the letters are in the same handwriting.” She gives you a key.',
 'The “maintenance” door goes down to level 4 (Ada\'s key, or Lockpick). Vance and two guards watch it: “There won\'t be a twentieth cross. Let me by.” (Speech), the box on the wall (Lockpick), Ada\'s name, or force.',
 'In the airlock: “[Look for a green suitcase.]” That is the Vault\'s secret.',
 'Decide what the residents should know: the reception microphone tells everything, Oakes can confess himself (Speech, or steal the unfinished letter), or you keep quiet. Iris knows how to talk into a microphone. If the water isn\'t running yet, ask Oakes for it, or Ada once everybody knows.',
 'Outside, Jochi wants to blow up the door. Fight alongside your allies, talk to him, or cut his fuse (Traps); Sarnai can stop him, if you helped her and went to tell her where the Vault is.',
 'Then Maddox is waiting in front of the cliff: who does the Vault belong to? Your answer decides the ending. Go and see the mayor to finish.'],
 [('**The Republic**: “The Republic\'s. It\'s yours.”','2500 XP, $2000; the water runs, and it has to be paid for'),
  ('**A free Vault**: “It belongs to the people who live in it. They\'ve written down their terms, and asked me to bring them to you.” (Ada\'s sheet, at the pumps: “And if somebody wants to come in?”), or, without the sheet, “It belongs to the people who live in it. I\'m proposing a treaty: they give the town their water, and the Republic stays outside.” The residents have to know, and you need a good reason (Sarnai, the airlock shown to Maddox, the Spring spared, the same water found at the quarry and in the cave, or Speech, very hard)','5000 XP, $1000, karma +40'),
  ('**Silence**: “Nobody\'s. The water\'s already running. Leave that rock where it is.”, then “No. Drink.” to the mayor','2500 XP, karma -50'),
  ('**The door blows**: “I won\'t stop you.”, then “I don\'t live anywhere. Light it.”','1500 XP, karma -100; the town has no more water')],
 'Talk to June before the end: she is the next to leave. If you tell her the truth, Oakes gives in more easily.')
page('khans','Hunting the Khans','Once the water is back, the last Khans show themselves. Three camps, then their lair. Each can be settled without a fight, and Togoril takes note.',2)
q('352','Three helmets','Walt Briggs, then Ruth Maddox or the mayor',[
 'Briggs shows you three helmets nailed to the sign. Go to Maddox (or the mayor): “Somebody nailed three helmets to your sign.”, then “I\'ll go all the way to the last one.”',
 '**The camp of bones.** Bayan and six Khans. If Sarnai has laid down her guns, tell him: “The Khans at the Spring have laid down their guns.” (then Speech), or unhook the tags from his belt (Steal). Afterwards, read the **painted hide**: it\'s the road to the next camp.',
 '**Three Cisterns.** Seven hostages are in the barn. First open its bar quietly (Lockpick), then go and see Checheg: “The barn\'s empty. Go and look.” If you shoot first, the hostages die, unless you run very fast (8 Agility). The **motel key** is under the plate on her table.',
 '**The Dino Motel.** Dorj feeds the beasts. Buy his whistle ($1500), or steal it: it will change the last fight. Go down into the pool and face the striped deathclaw alone: if you win, the others let you by. The way in is the **hole at the deep end**.',
 '**The lair, level 1.** Odval guards the fence. Show the whistle, treat the boy\'s hand (Doctor), talk, or sneak by. Watch out for the tripwires (Traps).',
 '**The lair, level 2.** The grate at the back takes the say-so of the three captains, or their deaths. **Bataar**: drink with him (8 Endurance). **Narantsetseg**: “[Shoot the coin.]” (130% Small Guns), or Speech. **Kuchlug**: his dice are loaded (8 Perception), or win with Gambling.',
 '**Togoril** is waiting at the bottom with four deathclaws. “[Blow two long notes on the whistle.]” makes them lie down, which leaves only him and three guards.',
 'Tell Maddox or the mayor: “Togoril\'s dead.”'],
 [('Each camp settled without a fight','1500 to 2000 XP'),('Togoril','6000 XP, and his chest: $6000'),('The reward','$6000, 4000 XP, karma +25')],
 'The other Khans in the lair watch and stay out of it, as long as you don\'t attack them.')
page('veilleur','The Watchman','A quest of its own, in Junktown, open as soon as you arrive. This is the only place to find the Ranger armor and their sniper rifle.',2)
q('53','One for the well','Caleb Stroud, a carpenter in Junktown',[
 'Caleb has his workshop across from the Crash House: “You wouldn\'t have any work for me?” Have him show you the shell cases, then listen to the rhyme to the end: you\'ll need it four times. “I\'ll look for him. Alive or dead.”',
 'Put the eight cases in the order of their notches: the letters spell **Saltfork**. Ask **Ott** for the place: “I\'m looking for a place on your maps. A name with eight letters.” Don\'t ask Wade Hollis: he would follow you.',
 'In Saltfork there are three wells. The one that “drinks no more” is **the one with a lid on it**; another is booby-trapped. Open it with 7 Strength, a crowbar, or Repair. Read the whole letter.',
 'At the two mines, fix the telephone (Repair or Science) and ring it. In the other tunnel, listen for **which cave-in** it\'s ringing behind, and dig there.',
 'Three lamps hold a rope. Take them down from the oldest to the newest: **brass, copper, gray**. The oldest is the shiniest, because it has been rubbed for so long. Or undo the knot (Traps, very hard).',
 'On Josiah\'s table: “[Take the page.]” It proves who sold the houses. The notebook gives the last place.',
 'If Hollis followed you, the guild is waiting outside. Fight, or send them somewhere else: a false route (Speech), or “[Redraw the sketch, with the crest on the wrong side.] [Science 90%]”.',
 'At the mouth of the gorge, Eli asks “How many?” Finish the rhyme: “Four for me, and I watch the door.”',
 'Deathclaws are sleeping at the foot of the rope. The crates of food can draw them away (Sneak or Outdoorsman). Climb up to the crest.',
 'Josiah is at his post. Take the armor and the rifle, read his notebook to the last page, and bring back the ninth case. If the guild comes, there\'s a fuse ready at the bottom.',
 'Go back to Caleb, and choose what to do with the truth.'],
 [('Take over the watch: “The crest is empty now. They\'re waiting for a rifle shot in the evening.”','3000 XP, $700, karma +20'),
  ('Clear his name: “The Rangers have to know. His name should be cleared.”','3000 XP, $1500, karma +10'),
  ('Keep quiet: “Nobody can know where they are. Not even you.”','3000 XP, $500, karma +15'),
  ('Sell the place to the guild','up to $5500, karma -100 and more; you\'ll have to tell Caleb')],
 'The page of accounts, laid in front of Hollis in Junktown, lets you have him arrested: 1500 XP, karma +10.')

