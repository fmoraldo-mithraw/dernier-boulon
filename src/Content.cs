using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Small helper to write a dialogue of the designer in code.
public class D {
 public int HostileVar=M.Hostile; public DialogueGraph G; public Dictionary<string,DialogueNode> ids=new Dictionary<string,DialogueNode>(); List<Action> late=new List<Action>(); float x=40,y=40; public string Extra="", Name2=""; public string Name=>G.ScriptName;
 public D(string script,string npc,string refuse){ G=new DialogueGraph{ScriptName=script,NpcName=npc,RefuseText=refuse}; }
 public DialogueNode N(string id,string text,params DialogueAction[] enter){ var n=G.AddNode(x,y); y+=170; if(y>1400){y=40;x+=320;} n.Title=id; n.NpcText=text; n.OnEnter.AddRange(enter); ids[id]=n; return n; }
 public void Line(string id,string text,params DialogueCondition[] when){ var l=new DialogueLine{Text=text}; l.Conditions.AddRange(when); ids[id].Lines.Add(l); }
 public void Start(string id,params DialogueCondition[] when){ var s=new DialogueStart(); if(HostileVar>=0) s.Conditions.Add(C.MVar(HostileVar,CondOp.Equal,0)); s.Conditions.AddRange(when); G.Starts.Add(s); late.Add(()=>s.Node=ids[id].Id); }
 public DialogueReply R(string from,string text,string to,object[] parts=null,int iq=4){ var r=new DialogueReply{Text=text,MinIq=iq}; foreach(var p in parts??new object[0]) if(p is DialogueCondition c) r.Conditions.Add(c); else if(p is DialogueAction a) r.Actions.Add(a); else throw new Exception(); foreach(var f in from.Split(',')) { var q=f==from?r:Clone(r); ids[f].Replies.Add(q); late.Add(()=>q.Target=to==null?-1:ids[to].Id);} return r; }
 static DialogueReply Clone(DialogueReply r){ var q=new DialogueReply{Text=r.Text,MinIq=r.MinIq,Reaction=r.Reaction}; q.Conditions.AddRange(r.Conditions.Select(c=>c.Copy())); q.Actions.AddRange(r.Actions.Select(a=>a.Copy())); return q; }
 public void Roll(string from,string text,int skill,int mod,string ok,string fail,object[] parts=null,int iq=4){ foreach(var one in from.Split(',')){ // node by node: R copies the reply for each node, and a copy made there would never get its roll (it always succeeded)
   var r=R(one,text,ok,parts,iq); r.Check=CheckKind.SkillRoll; r.CheckRef=skill; r.CheckMod=mod; late.Add(()=>r.FailTarget=fail==null?-1:ids[fail].Id); } }
 public D Done(){ foreach(var l in late) l(); late.Clear(); return this; }
 public void Later(Action a)=>late.Add(a);
}
public static class M { public const int RatsCellar=0,RatsGallery=1,Gen=2,Stash=3,Nino=4,Leo=5,Hostile=6; public const int Count=7; }
public static class Q { public const int Rats=680,Leo=681,Gen=682,Vol=683; }
public static class C {
 public static DialogueCondition Quest(int q,CondOp op,int v)=>new DialogueCondition{Kind=CondKind.Quest,Ref=q,Op=op,Value=v};
 public static DialogueCondition At(int q,int v)=>Quest(q,CondOp.Equal,v);
 public static DialogueCondition MVar(int m,CondOp op,int v)=>new DialogueCondition{Kind=CondKind.MapVar,Ref=m,Op=op,Value=v};
 public static DialogueCondition Is(int m,int v)=>MVar(m,CondOp.Equal,v);
 public static DialogueCondition Item(int pid,int n)=>new DialogueCondition{Kind=CondKind.Item,Ref=pid,Op=CondOp.AtLeast,Value=n};
 public static DialogueCondition Skill(int s,int v)=>new DialogueCondition{Kind=CondKind.Skill,Ref=s,Op=CondOp.AtLeast,Value=v};
 public static DialogueCondition Stat(int s,int v)=>new DialogueCondition{Kind=CondKind.Stat,Ref=s,Op=CondOp.AtLeast,Value=v};
 public static DialogueCondition Met(bool yes)=>new DialogueCondition{Kind=CondKind.LocalVar,Ref=0,Op=CondOp.Equal,Value=yes?1:0};
 public static DialogueCondition Or(DialogueCondition c){ c.Or=true; return c; }
}
public static class A {
 public static DialogueAction Quest(int q,int v)=>new DialogueAction{Kind=ActionKind.SetQuest,Ref=q,Value=v};
 public static DialogueAction MVar(int m,int v)=>new DialogueAction{Kind=ActionKind.SetMapVar,Ref=m,Value=v};
 public static DialogueAction Xp(int v)=>new DialogueAction{Kind=ActionKind.GiveXp,Value=v};
 public static DialogueAction Caps(int v)=>new DialogueAction{Kind=ActionKind.Caps,Value=v};
 public static DialogueAction Karma(int v)=>new DialogueAction{Kind=ActionKind.Karma,Value=v};
 public static DialogueAction Give(int pid,int n)=>new DialogueAction{Kind=ActionKind.GiveItem,Ref=pid,Value=n};
 public static DialogueAction Take(int pid,int n)=>new DialogueAction{Kind=ActionKind.TakeItem,Ref=pid,Value=n};
 public static DialogueAction Met()=>new DialogueAction{Kind=ActionKind.SetLocal,Ref=0,Value=1};
 public static DialogueAction Msg(string t)=>new DialogueAction{Kind=ActionKind.Message,Text=t};
 public static DialogueAction Barter()=>new DialogueAction{Kind=ActionKind.Barter};
 public static DialogueAction Barter(int mod)=>new DialogueAction{Kind=ActionKind.BarterWith,Value=mod};
}
public static class Content {
 static object[] P(params object[] o)=>o; const int SPEECH=14,REPAIR=13; const int PER=1,CHA=3; const int STIM=40,POWDER=273,PART=229,JACKET=74,CKNIFE=236;
 public static D Basile(){ var d=new D("BOBASIL","Basile, le maire","Va-t'en ! On t'a fait confiance !");
  d.N("accueil","Tiens, un nouveau visage ! Moi, c'est Basile. On m'appelle le maire parce que c'est moi qui m'occupe du puits quand il tombe en panne. A vrai dire, je vais me coucher, et le lendemain matin il remarche, mais je n'ai jamais détrompé personne. Bienvenue à Dernier Boulon !",A.Met());
  d.N("retour","Ah, te revoilà ! Alors, quelles nouvelles tu nous rapportes ?");
  d.N("suite","Vas-y, demande-moi ce que tu veux. Répondre aux questions, c'est à peu près tout ce qu'un maire sait faire.");
  d.N("nom","C'est une histoire de famille. Mon grand-père passait par ici avec un chariot en panne, et il ne lui manquait qu'un boulon pour repartir. Il en a trouvé un dans les ruines de l'usine, le tout dernier de la caisse. Seulement, le lendemain, un autre voyageur est arrivé avec la même panne, et grand-père avait déjà caché le boulon. C'est comme ça qu'on a eu nos premiers voisins.");
  d.N("ville","On vit de l'usine, quand elle tourne. Odile et ses ouvriers font fondre la vieille ferraille, et ils en tirent des clous, des casseroles et des pointes de lance que les caravanes de la Fosse nous achètent. Elles nous prennent aussi beaucoup de chaînes. On s'est tous mis d'accord pour dire que c'est pour attacher les brahmines.");
  d.N("arroyo","D'Arroyo ? Alors tu es des tribus qui vivent derrière les montagnes ! Je connais bien les tiens : à Klamath, vos chasseurs nous donnent vingt peaux de gecko pour une seule de nos pointes de lance. Ce sont de braves gens. On ne leur a jamais dit ce que ça valait vraiment, on a eu peur de les vexer.");
  d.N("rats","Ce n'est pas de refus, on a un problème de rats dans la cave de l'usine. Au début, il n'y en avait que trois ou quatre, alors on y a envoyé Gus avec un balai. Depuis, les rats ont creusé des galeries, et Gus garde l'entrée du village, parce que c'est l'endroit le plus éloigné de la cave. Si tu nous en débarrasses, le village te donnera cent dollars.");
  d.N("rats_info","Tu descends par l'échelle, au milieu de l'usine. Les petits rats mordent, mais ça se soigne. Ce qui m'inquiète, c'est que les ouvriers ont entendu quelque chose de beaucoup plus gros au fond des galeries. A ta place, j'emporterais des stimpaks.");
  d.N("rats_ok","Merci, tu nous enlèves une épine du pied. L'échelle est au milieu de l'usine, tu ne peux pas la rater. Reviens me voir quand il n'en restera plus un seul. Et si ce sont eux qui gagnent, ne t'en fais pas, on comprendra tout seuls.");
  d.N("rats_reste","Il en reste, oui, je les entends encore gratter sous le plancher quand je me couche. Tu as bien cherché partout ? Il y a la cave, mais il y a aussi les galeries, juste en dessous.");
  d.N("rats_seul","Tous les rats ? Mais personne ne te l'avait demandé ! D'habitude, les gens discutent le prix d'abord. ... Bon, j'avais dit que je donnerais cent dollars à celui qui le ferait, parce que j'étais sûr que personne ne le ferait jamais. Les voilà. Et la prochaine fois que tu rends service, préviens-moi avant, que je puisse dire non.",A.Quest(Q.Rats,3),A.Caps(100),A.Xp(150),A.Karma(10),Dsl.Rep("DB",10));
  d.N("rats_fini","Plus un seul ? Vraiment ? ... Quand je pense que je t'ai promis cent dollars en étant sûr de ne jamais les payer ! Enfin, une promesse est une promesse, les voilà. Et si tu repasses par ici, il y aura toujours une assiette pour toi à ma table. Je ne te garantis pas ce qu'il y aura dedans, mais l'assiette, tu peux compter dessus.",A.Quest(Q.Rats,3),A.Caps(100),A.Xp(150),A.Karma(10),Dsl.Rep("DB",10));
  d.N("bete","Hum, je vois. Dis-moi, est-ce que tu sais dessiner une croix ? Oui ? Alors reviens donc nous voir le jour du vote.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  d.R("accueil,ville","D'où vient ce nom, Dernier Boulon ?","nom");
  foreach(var n in new[]{"accueil","retour","suite"}){
   d.R(n,"J'ai nettoyé la cave et les galeries. Il n'y a plus un seul rat vivant.","rats_fini",P(C.Quest(Q.Rats,CondOp.AtLeast,1),C.Quest(Q.Rats,CondOp.LessThan,3),C.Is(M.RatsCellar,0),C.Is(M.RatsGallery,0)));
   d.R(n,"Les rats de l'usine sont morts, tous. Je reviens de la cave.","rats_seul",P(C.At(Q.Rats,0),C.Is(M.RatsCellar,0),C.Is(M.RatsGallery,0)));
   d.R(n,"Est-ce que je peux vous aider à quelque chose ?","rats",P(C.At(Q.Rats,0),C.Or(C.MVar(M.RatsCellar,CondOp.AtLeast,1)),C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"Tu crois qu'il reste encore beaucoup de rats ?","rats_reste",P(C.At(Q.Rats,1),C.Or(C.MVar(M.RatsCellar,CondOp.AtLeast,1)),C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"De quoi est-ce que vous vivez, ici ?","ville");
   d.R(n,"Gah ?","bete",null,-3); d.R(n,"Au revoir.",null,null,0); }
  d.R("nom,ville,arroyo,rats_reste,rats_ok,rats_fini,rats_seul","J'ai encore une question.","suite"); d.R("nom,ville,arroyo,rats_reste,rats_fini,rats_seul,bete,rats_ok","Au revoir.",null,null,0);
  d.R("rats","D'accord, je m'occupe de vos rats.","rats_ok",P(A.Quest(Q.Rats,1))); d.R("rats","Qu'est-ce qu'il faut savoir avant de descendre ?","rats_info"); d.R("rats","Pas maintenant.",null,null,0);
  d.R("rats_info","Très bien, j'y vais.",null,P(A.Quest(Q.Rats,1))); d.R("rats_info","Non merci, les rats, très peu pour moi.",null,null,0);
  return d.Done(); }
 public static D Firmin(){ var d=new D("BOFIRMI","Firmin, le marchand","La boutique est fermée. Pour toi, elle le restera !");
  d.N("accueil","Bonjour, bonjour, et bienvenue chez Firmin, marchand général ! Tu trouveras de tout dans ma boutique. Si je n'ai pas ce que tu cherches, c'est que ça n'existe pas, ou alors que je viens de le vendre.",A.Met());
  d.N("retour","Content de te revoir. Qu'est-ce que je peux faire pour toi ?");
  d.N("suite","Il te faut autre chose ? Prends ton temps. Regarder, c'est gratuit, c'est quand on touche que ça se discute.");
  d.N("nouvelles","Au nord, tu as la Fosse, et je te conseille de t'en méfier : là-bas, on vend des gens comme moi je vends des casseroles. Si tu remontes encore plus haut, tu arriveras à Klamath. C'est une ville de trappeurs, ils vivent des peaux de gecko, et tu la sentiras avant de la voir.");
  d.N("leo","Ca se voit tant que ça ? C'est à cause de mon fils. Tous les soirs, je compte ma caisse, et ensuite je vais voir si Léo dort. Hier soir, la caisse était juste, mais son lit était vide. Il a neuf ans, il n'a peur de rien, et il répétait depuis des jours qu'il voulait voir le nid des rats, sous l'usine. Il n'est toujours pas rentré.");
  d.N("leo_peur","J'ai essayé, figure-toi. Avec ma mauvaise jambe, il m'a fallu un quart d'heure pour descendre l'échelle. Quand j'ai vu combien de rats m'attendaient en bas, je l'ai remontée en dix secondes. Je ne suis pas fier de moi.");
  d.N("leo_ok","Merci... Je crois qu'il est descendu plus bas que la cave, dans les galeries que les rats ont creusées. Ramène-le-moi, et je te donnerai ce que j'ai de mieux en boutique. Enfin, presque ce que j'ai de mieux. Il faudra quand même que je continue à le nourrir.");
  d.N("leo_attend","Tu ne l'as pas trouvé ? Il doit être dans les galeries, sous la cave de l'usine. Il a emporté des biscuits pour trois jours, mais je le connais : il les avait sûrement terminés avant d'arriver en bas de l'échelle. Dépêche-toi, s'il te plaît.");
  d.N("leo_fini","Oui, il est là, il est rentré ! Je l'ai compté trois fois, et à la troisième il s'est mis à rire. Tiens, prends cette veste et ces stimpaks, c'est ma meilleure marchandise, et pour toi c'est gratuit. Profites-en, je ne dis pas ce mot-là deux fois dans l'année. Et à partir d'aujourd'hui, tu auras toujours un prix d'ami.",A.Quest(Q.Leo,3),A.Give(JACKET,1),A.Give(STIM,2),A.Xp(150),A.Karma(20),Dsl.Rep("DB",15));
  d.N("mort","On m'a raconté ce qui s'est passé en bas. Ce soir, il ne me restera que la caisse à compter. Sors de ma boutique, s'il te plaît.",A.Quest(Q.Leo,4));
  d.N("bete","Toi vouloir acheter quelque chose ? Alors toi montrer du doigt. Voilà, comme ça, c'est très bien.");
  d.Start("mort",C.Is(M.Leo,2)); d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour","suite"}){
   d.R(n,"Montre-moi ce que tu as à vendre.","suite",P(C.Quest(Q.Leo,CondOp.NotEqual,3),A.Barter()),0);
   d.R(n,"Montre-moi ce que tu as, au prix d'ami.","suite",P(C.At(Q.Leo,3),A.Barter(-20)),0);
   d.R(n,"Alors, est-ce que Léo est bien rentré ?","leo_fini",P(C.At(Q.Leo,2)));
   d.R(n,"Tu regardes sans arrêt du côté de la porte. Quelque chose ne va pas ?","leo",P(C.At(Q.Leo,0)));
   d.R(n,"Tu peux me redire où je dois chercher Léo ?","leo_attend",P(C.At(Q.Leo,1)));
   d.R(n,"Qu'est-ce qui se passe, dans la région ?","nouvelles"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Au revoir.",null,null,0); }
  d.R("leo,leo_peur","Je vais aller te le chercher.","leo_ok",P(A.Quest(Q.Leo,1))); d.R("leo","Pourquoi est-ce que tu n'y vas pas toi-même ?","leo_peur"); d.R("leo,leo_peur","Je n'ai vraiment pas le temps.",null,null,0);
  d.R("nouvelles,leo_attend,leo_ok,leo_fini,bete","Je voulais te demander autre chose.","suite"); d.R("nouvelles,leo_ok,leo_attend,leo_fini,bete","A plus tard.",null,null,0); d.R("mort","[Partir]",null,null,0);
  var g=d.G.Shop; void S(int pid,int min,int max,int chance=100)=>g.Goods.Add(new ShopGood{Pid=pid,Min=min,Max=max,Chance=chance});
  S(STIM,1,3); S(POWDER,2,5); S(4,1,2); S(7,1,1); S(45,2,4); S(79,2,4); S(127,1,1); S(126,1,3); S(284,2,5); S(124,2,6); S(106,1,4); S(29,1,2); S(49,1,2,60); S(84,1,1,50); S(75,1,1,50); S(299,1,1,40); S(101,1,1,60); S(289,1,1,60); S(47,1,1,30); S(86,1,1,30);
  g.CapsMin=180; g.CapsMax=320; g.Days=3;
  return d.Done(); }
 public static D Odile(){ var d=new D("BOODILE","Odile, la contremaitresse","Tu as levé la main sur les miens. Dehors !");
  d.N("accueil","Attention où tu mets les pieds, il y a un trou en plein milieu de l'atelier. Je m'appelle Odile, c'est moi qui dirige l'usine. Si tu cherches du travail, tu tombes bien, je manque de bras. Par contre, si tu cherches les ennuis, tu tombes mal, parce que j'en ai déjà plus qu'il ne m'en faut.",A.Met());
  d.N("retour","Oui, qu'est-ce qu'il y a ? Fais vite, j'ai du travail par-dessus la tête."); d.Line("retour","Tu entends cette machine ? Les gens se plaignent du bruit, mais moi, depuis qu'elle tourne, je dors comme un bébé. Alors, qu'est-ce qui t'amène ?",C.Is(M.Gen,1));
  d.N("suite","Tu voulais autre chose ? Parle plus fort, on ne s'entend pas avec les presses.");
  d.N("usine","On fait des clous, des boulons, des casseroles et des pointes de lance. On fond la ferraille dans la grande cuve, et ensuite on la passe dans les presses. Avant la guerre, ils fabriquaient des pièces de tracteur, ici. Nous, on fabrique ce que les gens achètent, et en ce moment ils achètent surtout de quoi se défendre.");
  d.N("gen","Du travail, j'en ai, mais c'est l'usine qui n'en a plus. La génératrice est tombée en panne la semaine dernière, parce que le régulateur a grillé. J'en ai bien un de rechange, seulement la caisse est restée à la cave, et la cave est pleine de rats. Mes ouvriers refusent d'y descendre.");
  d.N("gen_ok","En bas, tu trouveras une caisse en métal, la pièce est dedans. Ensuite, il faudra la monter sur la génératrice, au fond de l'atelier. Si tu t'y connais en mécanique, tu peux aussi essayer de réparer sans la pièce. De toute façon, elle ne risque pas d'être plus cassée qu'elle ne l'est déjà.");
  d.N("gen_attend","La pièce de rechange est dans une caisse en métal, à la cave. Une fois que tu l'auras, tu la montes sur la génératrice, au fond de l'atelier, à côté des placards. Pour le reste, il faudra un peu de force et pas mal de patience.");
  d.N("gen_fini","Oui, j'ai entendu ! Avec un vacarme pareil, on n'entend même plus les ouvriers se plaindre, c'est un bonheur. Voilà cent cinquante dollars, et un couteau qui sort de nos presses. Ne me remercie pas, je l'ai retenu sur leur paye : ils ont passé la semaine à ne rien faire.",A.Quest(Q.Gen,3),A.Caps(150),A.Give(CKNIFE,1),A.Xp(190));
  d.N("vol","Puisque tu le demandes, oui. On me vole. Ce sont des boulons, du cuivre, des outils, un petit peu chaque semaine. C'est forcément quelqu'un du village, parce qu'un étranger aurait tout emporté d'un seul coup. Je voudrais que tu trouves qui c'est, et il y a cent dollars pour toi. Mais quand tu reviendras, je veux un nom, pas des suppositions.");
  d.N("vol_ok","Fais ça discrètement. Regarde un peu dans les maisons, parle avec les gens, et tu finiras bien par remarquer quelque chose. Si quelqu'un vient se plaindre de toi, je dirai que je ne te connais pas.");
  d.N("vol_attend","Tu n'as toujours rien trouvé ? Continue à chercher, alors. Tout ce cuivre est bien passé quelque part.");
  d.N("rats_non","Des rats ? Des rats qui emportent le cuivre et qui laissent le fromage ? Ne te moque pas de moi. J'ai demandé un nom, et je l'attends toujours.");
  d.N("vol_qui","Ah ! Je t'écoute. Qui est-ce ?");
  d.N("vol_nino","Nino ? Mais c'était mon meilleur ouvrier, il a encore ses dix doigts ! ... Bon. Un vol, c'est un vol, et si je ferme les yeux une fois, toute l'usine va se servir. Il fera son sac ce soir. Voilà ce que je t'avais promis.",A.Quest(Q.Vol,3),A.MVar(M.Nino,2),A.Caps(100),A.Xp(110));
  d.N("vol_dur","S'il était venu m'en parler, je l'aurais aidé. Enfin, non, je lui aurais dit non, mais au moins je le lui aurais dit en face. Il a préféré me voler dans le dos. Il fera son sac ce soir. Tiens, voilà ce que je te dois.",A.Quest(Q.Vol,3),A.MVar(M.Nino,2),A.Caps(100),A.Xp(110));
  d.N("vol_pardon","Josette est malade à ce point ? Et cette tête de mule ne m'a rien dit ! ... C'est d'accord, il garde sa place, et l'usine paiera les remèdes de sa grand-mère. En échange, il travaillera tous les dimanches jusqu'à ce qu'elle soit guérie. Voilà ce que je te dois, et ne raconte à personne que j'ai été gentille.",A.Quest(Q.Vol,4),A.MVar(M.Nino,1),A.Caps(100),A.Xp(230),A.Karma(30),Dsl.Rep("DB",15));
  d.N("vol_rats","Les rats, bien sûr. Et ces mêmes rats sont revenus tout remettre en place pendant la nuit, bien rangé par taille ? ... Enfin, le compte y est de nouveau, et c'est tout ce qui m'intéresse. Prends ça pour ta peine, et on n'en parle plus.",A.Quest(Q.Vol,4),A.Caps(50),A.Xp(190),A.Karma(10),Dsl.Rep("DB",5));
  d.N("bete","Non, pose ça. Repose-le par terre. Voilà, comme ça, tout doucement.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour","suite"}){
   d.R(n,"Ca y est, la génératrice tourne de nouveau.","gen_fini",P(C.Quest(Q.Gen,CondOp.LessThan,3),C.Is(M.Gen,1)));
   d.R(n,"J'ai découvert qui se sert dans ton stock.","vol_qui",P(C.At(Q.Vol,2)));
   d.R(n,"Tu aurais du travail pour moi ?","gen",P(C.At(Q.Gen,0),C.Is(M.Gen,0)));
   d.R(n,"Tu peux me redire comment réparer la génératrice ?","gen_attend",P(C.At(Q.Gen,1)));
   d.R(n,"Est-ce qu'il y a autre chose qui ne va pas, à l'usine ?","vol",P(C.At(Q.Vol,0),C.At(Q.Gen,3)));
   d.R(n,"Je cherche encore qui t'a volé ces pièces.","vol_attend",P(C.At(Q.Vol,1)));
   d.R(n,"Qu'est-ce que vous fabriquez, dans cette usine ?","usine"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Je te laisse travailler.",null,null,0); }
  d.R("usine,gen_attend,vol_attend,rats_non,gen_fini,gen_ok,vol_ok,vol_nino,vol_dur,vol_pardon,vol_rats","J'ai encore une question.","suite"); d.R("usine,gen_ok,gen_attend,gen_fini,vol_ok,vol_attend,rats_non,vol_nino,vol_dur,vol_pardon,vol_rats,bete","Au revoir.",null,null,0);
  d.R("gen","D'accord, je descends chercher cette pièce.","gen_ok",P(A.Quest(Q.Gen,1))); d.R("gen","Je pense pouvoir la réparer sans pièce de rechange.","gen_ok",P(C.Skill(REPAIR,40),A.Quest(Q.Gen,1))); d.R("gen","Ce travail ne m'intéresse pas.",null,null,0);
  d.R("vol","D'accord, je vais ouvrir l'oeil.","vol_ok",P(A.Quest(Q.Vol,1))); d.R("vol","Je ne suis pas de la police.",null,null,0);
  d.R("vol_qui","C'est Nino. Il revend tes pièces à un caravanier.","vol_nino");
  d.Roll("vol_qui","C'est Nino, mais il le fait pour soigner sa grand-mère. Donne-lui une chance.",SPEECH,20,"vol_pardon","vol_dur");
  d.Roll("vol_qui","C'étaient les rats. Ils emportent tout ce qui brille.",SPEECH,0,"vol_rats","rats_non",P(C.Is(M.Nino,1)));
  d.R("vol_qui","Je ne suis pas encore sûr de moi. Laisse-moi un peu de temps.",null,null,0);
  return d.Done(); }
 public static D Nino(){ var d=new D("BONINO","Nino","Ne m'approche pas !");
  d.N("accueil","Hein ? C'est pas moi ! ... Ah, pardon, salut. Moi, c'est Nino. Je travaille aux presses, à l'usine. Enfin, je travaille quand elles marchent, et là, elles marchent pas.",A.Met()); d.Line("accueil","Hein ? C'est pas moi ! ... Ah, pardon, salut. Moi, c'est Nino. Je travaille aux presses, à l'usine. Elles se sont remises à tourner, tu les entends ? Mais ça non plus, j'y suis pour rien.",C.Is(M.Gen,1));
  d.N("retour","Salut. Tu voulais me demander quelque chose ?");
  d.N("suite","Tu voulais savoir autre chose ? Fais vite, parce que si Odile me voit bavarder, elle va croire que je cache quelque chose.");
  d.N("travail","C'est pas compliqué : tu poses la plaque, tu retires tes doigts, et tu baisses le levier. Il faut juste bien faire les choses dans cet ordre-là. Les anciens qui se sont trompés, tu les reconnais facilement, ils te saluent avec trois doigts.");
  d.N("non","Des pièces ? Quelles pièces ? J'ai rien vu et je suis au courant de rien. Demande plutôt aux autres.");
  d.N("aveu","Chut, pas si fort ! ... D'accord, c'est moi. Ma grand-mère est malade des poumons, et il y a un caravanier qui me donne des remèdes en échange du cuivre. J'aurais pu demander de l'aide à Odile, c'est vrai. Mais elle aurait dit non, j'aurais volé quand même, et en plus elle aurait su que c'était moi.",A.Quest(Q.Vol,2),Dsl.Knows("TOUXJO"));
  d.N("attend","Alors... est-ce que tu as parlé à Odile ?");
  d.N("dire","Je comprends, c'est normal. Laisse-moi juste le temps de prévenir ma grand-mère, d'accord ? Je voudrais pas qu'elle l'apprenne par les voisins.");
  d.N("merci","Tu... tu me les donnes ? Pour rien ? Je te jure que je remettrai tout en place cette nuit, jusqu'au dernier boulon. Merci. Je sais pas quoi te dire d'autre. Merci.",A.MVar(M.Nino,1),A.Xp(80),A.Karma(20),Dsl.Rep("DB",10));
  d.N("promis","J'ai tout remis à sa place, je te le jure. Il reste juste à trouver quoi raconter à Odile. Et si tu lui disais que c'étaient les rats ? Ils viendront sûrement pas la contredire.");
  d.N("sauve","Ma grand-mère respire beaucoup mieux ! Ce matin, elle m'a crié dessus pendant vingt minutes sans reprendre son souffle une seule fois. C'était magnifique, j'en ai presque pleuré.");
  d.N("vire","Odile m'a donné jusqu'à ce soir pour faire mon sac. Je vais aller à la Fosse. On m'a dit que là-bas, il y a des gens qui embauchent tout le monde, qu'on est nourri et logé, et qu'on a même pas besoin de discuter la paye. Ca a l'air bien, non ?");
  d.N("bete","Euh... oui, bonjour. A toi aussi.");
  d.Start("vire",C.At(Q.Vol,3)); d.Start("sauve",C.At(Q.Vol,4)); d.Start("promis",C.At(Q.Vol,2),C.Is(M.Nino,1)); d.Start("attend",C.At(Q.Vol,2)); d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour","suite"}){
   d.R(n,"J'ai trouvé la caisse chez toi. Il y a le poinçon de l'usine dessus.","aveu",P(C.At(Q.Vol,1),C.Is(M.Stash,1)));
   d.R(n,"Tu sais quelque chose sur les pièces qui disparaissent ?","non",P(C.At(Q.Vol,1)));
   d.R(n,"C'est dur, le travail aux presses ?","travail"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"A plus tard.",null,null,0); }
  d.R("non","Tu transpires beaucoup, pour quelqu'un qui n'a rien vu.","aveu",P(C.Or(C.Stat(PER,7)),C.Skill(SPEECH,50))); d.R("non","Bon, merci quand même.",null,null,0);
  foreach(var n in new[]{"aveu","attend"}){
   d.R(n,"Prends ces poudres médicinales pour elle, et rends les pièces.","merci",P(C.Item(POWDER,2),A.Take(POWDER,2)));
   d.R(n,"Prends ce stimpak pour elle, et rends les pièces.","merci",P(C.Item(STIM,1),A.Take(STIM,1)));
   d.R(n,"Il faut que j'en parle à Odile.","dire"); d.R(n,"Il faut que j'y réfléchisse.",null,null,0); }
  d.R("travail,sauve,promis","J'ai encore une question.","suite"); d.R("travail,bete","Bon courage, alors.",null,null,0); d.R("dire,merci,promis,sauve,vire","Au revoir.",null,null,0);
  return d.Done(); }
 public static D Josette(){ var d=new D("BOJOSET","Josette","Au secours !");
  d.N("accueil","*Une longue quinte de toux la plie en deux. Elle lève un doigt pour te faire patienter, puis elle s'essuie la bouche.* \"Voilà, c'est passé. Approche un peu, mes yeux ne valent plus grand-chose. Oh, mais toi, tu viens d'Arroyo ! Ne dis pas le contraire, je le sens d'ici : tu sens la sauge et la fumée, comme les chasseurs que je voyais passer quand j'étais petite. Moi, je m'appelle Josette.\"",A.Met(),Dsl.Knows("TOUXJO"));
  d.N("retour","Ah, c'est encore toi ! Assieds-toi donc, si tu arrives à trouver une chaise qui tient debout.",Dsl.Knows("TOUXJO"));
  d.N("suite","Vas-y, demande-moi ce que tu veux. D'habitude, on ne me pose jamais de question, à part pour savoir si j'ai froid.");
  d.N("sante","Comme tu l'entends, je tousse, et ça ne me laisse pas beaucoup de temps pour autre chose. Heureusement, mon petit-fils Nino me rapporte des remèdes, il est si gentil. Je ne lui demande pas où il les trouve, parce que ça l'obligerait à me mentir, et il ment très mal."); d.Line("sante","Je vais beaucoup mieux, et c'est bien dommage. Du temps où je toussais, tous les voisins m'apportaient de la soupe. Maintenant, ils me demandent si je peux garder leurs enfants.",C.At(691,3)); d.Line("sante","Je vais un peu mieux, ces jours-ci. J'ai même réussi à gronder Nino ce matin, presque jusqu'au bout, avant que la toux me reprenne.",C.At(Q.Vol,4)); d.Line("sante","Je vais mal, pour être honnête. Nino est parti, et il n'y a plus personne pour me rapporter des remèdes. La maison est devenue très silencieuse, entre deux quintes de toux.",C.At(Q.Vol,3));
  d.N("argent","Avec sa paye de l'usine ? Tu plaisantes, elle ne lui suffit même pas pour s'acheter des gants ! ... Oh. Oublie ce que je viens de dire, tu veux bien ? Je suis une vieille femme malade, je raconte n'importe quoi. Tu ne vas pas lui faire d'ennuis, dis ?");
  d.N("vieux","Ma mère me racontait souvent la même histoire. Quand elle était petite, elle a vu passer des gens qui montaient vers le nord, avec à leur tête un homme en combinaison bleue, qui portait un grand 13 dans le dos. Il lui a demandé un peu d'eau. Elle disait toujours qu'elle n'avait jamais vu un héros avoir l'air aussi fatigué.");
  d.N("bete","Oh, pauvre petite chose. Attends, je vais te donner un biscuit. ... Ah non, je n'en ai plus.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour","suite"}){ d.R(n,"Comment est-ce que vous vous sentez ?","sante"); d.R(n,"Racontez-moi comment c'était, dans le temps.","vieux"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Reposez-vous.",null,null,0); }
  d.R("sante","Comment est-ce que Nino paie tous ces remèdes ?","argent",P(C.At(Q.Vol,1),C.Quest(691,CondOp.LessThan,3))); d.R("sante,vieux,argent","J'ai encore une question.","suite"); d.R("sante,vieux,argent,bete","Reposez-vous.",null,null,0);
  return d.Done(); }
 public static D Leo(){ var d=new D("BOLEO","Léo, dans les galeries","Papa !");
  d.N("accueil","Chut ! Tu vas réveiller la Grosse ! ... C'est papa qui t'envoie ? Tu peux lui dire que je suis pas perdu du tout. J'explore.",A.Met());
  d.N("retour","Alors, on y va ? J'ai faim. J'ai mangé tous mes biscuits, et après les rats ont mangé toutes les miettes.");
  d.N("suite","Quoi ? Il faut parler tout bas, ici.");
  d.N("peur","Je voudrais bien rentrer, mais les rats sont entre moi et l'échelle. Si tu les chasses des galeries, je te promets que je remonte en courant.");
  d.N("grosse","C'est la maman de tous les autres rats. Elle est aussi grande qu'un chien. Elle y voit rien du tout, mais elle entend tout ce qui bouge, et même quand on respire trop fort.");
  d.N("part","C'est vrai, je peux passer ? Super ! Dis, quand tu verras papa, tu lui diras que j'ai pas eu peur du tout, hein ?",A.Quest(Q.Leo,2),A.MVar(M.Leo,1),A.Xp(50));
  d.N("bete","T'es bizarre, toi. Je t'aime bien.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour","suite"}){
   d.R(n,"Il n'y a plus de rats. Tu peux rentrer chez toi.","part",P(C.Is(M.RatsGallery,0)),0);
   d.R(n,"Ton père s'inquiète beaucoup. Il faut rentrer, maintenant.","peur",P(C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"C'est quoi, la Grosse ?","grosse"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Ne bouge pas d'ici, je reviens te chercher.",null,null,0); }
  d.R("peur","Accroche-toi à mon sac et ne fais pas de bruit, on va passer entre eux.","part",P(C.Or(C.Stat(CHA,7)),C.Skill(8,50))); d.R("peur","Je vais m'occuper des rats.",null,null,0);
  d.R("grosse,bete","D'accord, je vois.","suite",null,0); d.R("part","File devant, je te suis.",null,null,0);
  return d.Done(); }
 public static D LeoHome(){ var d=new D("BOLEO2","Léo, à la boutique","Papa ! Papa !");
  d.N("accueil","Papa m'a dit que j'avais plus jamais le droit de descendre à la cave. Mais il a rien dit pour le toit, alors demain je vais explorer le toit."); d.Line("accueil","Tu savais qu'à Church-City, ils ont une piscine dans une boîte ? Papa dit que c'est pas possible. Alors j'ai mesuré ma boîte à moi, et j'ai réussi à y mettre trois biscuits. Une piscine, ça doit être plus grand que ça.",C.At(695,3)); d.Line("accueil","Au Zéro, il y a des gens qui se sont fait emmener avec une corde. Depuis que papa le sait, il a remis le verrou, et il vient voir si je suis là quatre fois par nuit. Cette fois, j'ai pas râlé.",C.At(514,4)); d.Line("accueil","Au Zéro, ils ont un chien qui a le droit de vote ! J'ai demandé pourquoi pas moi. Papa a dit que je pourrais voter quand j'aurais passé un an sans mordre personne.",C.At(514,2));
  d.N("rats","Tu les as tous eus ? Même la Grosse ? Quand je serai grand, je ferai pareil que toi, mais avec un lance-flammes.");
  d.Start("accueil"); d.R("accueil","Et les rats, ils ne te font plus peur ?","rats"); d.R("accueil,rats","Sois sage, d'accord ?",null,null,0);
  return d.Done(); }
}
