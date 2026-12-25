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
 public void Roll(string from,string text,int skill,int mod,string ok,string fail,object[] parts=null,int iq=4){ var r=R(from,text,ok,parts,iq); r.Check=CheckKind.SkillRoll; r.CheckRef=skill; r.CheckMod=mod; late.Add(()=>r.FailTarget=fail==null?-1:ids[fail].Id); }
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
  d.N("accueil","Tiens, une tête nouvelle ! Moi, c'est Basile. On m'appelle le maire, mais ici, ça veut surtout dire que c'est moi qui répare le puits. Bienvenue à Dernier Boulon.",A.Met());
  d.N("retour","Te revoilà. Alors, quelles sont les nouvelles ?");
  d.N("nom","Mon grand-père est arrivé ici avec une roue cassée. Il ne lui manquait qu'un boulon. Il en a trouvé un dans les ruines de l'usine, le dernier de la caisse. Il s'est dit qu'un endroit pareil portait chance, et il est resté.");
  d.N("ville","On vit de l'usine. Odile et ses ouvriers font fondre la ferraille et en tirent des clous, des pointes de lance, des casseroles. Les caravanes de Klamath nous les achètent. Enfin... quand l'usine tourne.");
  d.N("arroyo","Le village de l'autre côté des collines, à l'ouest ? Bien sûr. Vos chasseurs nous échangent des peaux contre des pointes de lance. De braves gens. Pas très bavards.");
  d.N("rats","Ce n'est pas de refus. Il y a des rats dans la cave de l'usine. Au début, trois ou quatre. Maintenant ils ont creusé des galeries, et plus personne n'ose descendre. Débarrasse-nous d'eux et le village te donnera 100 dollars.");
  d.N("rats_info","L'échelle est au milieu de l'usine. Les petits mordent, sans plus. Mais les ouvriers ont entendu quelque chose de plus gros, tout au fond des galeries. Emporte de quoi te soigner.");
  d.N("rats_ok","Merci. L'échelle est au milieu de l'usine, impossible de la rater. Reviens me voir quand il n'en restera plus un seul.");
  d.N("rats_reste","Je les entends encore gratter sous le plancher. Cherche bien : il y a la cave, et les galeries en dessous.");
  d.N("rats_fini","Plus un seul ? Je n'y croyais plus ! Tiens, voilà ton argent, tu l'as bien mérité. Et si tu repasses par ici, il y aura toujours une assiette pour toi.",A.Quest(Q.Rats,3),A.Caps(100),A.Xp(200),A.Karma(10));
  d.N("bete","Hum. Je vois. Assieds-toi un peu à l'ombre, ça passera.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){
   d.R(n,"J'ai nettoyé la cave. Il n'y a plus un rat vivant.","rats_fini",P(C.Quest(Q.Rats,CondOp.LessThan,3),C.Is(M.RatsCellar,0),C.Is(M.RatsGallery,0)));
   d.R(n,"Vous avez besoin d'un coup de main ?","rats",P(C.At(Q.Rats,0),C.Or(C.MVar(M.RatsCellar,CondOp.AtLeast,1)),C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"Il reste beaucoup de rats, à votre avis ?","rats_reste",P(C.At(Q.Rats,1),C.Or(C.MVar(M.RatsCellar,CondOp.AtLeast,1)),C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"D'où vient ce nom, Dernier Boulon ?","nom"); d.R(n,"De quoi vivez-vous, ici ?","ville"); d.R(n,"Je viens d'Arroyo.","arroyo");
   d.R(n,"Gah ?","bete",null,-3); d.R(n,"Au revoir.",null,null,0); }
  d.R("nom,ville,arroyo,rats_reste","J'ai d'autres questions.","retour"); d.R("nom,ville,arroyo,rats_reste,rats_fini,bete,rats_ok","Au revoir.",null,null,0);
  d.R("rats","D'accord, je m'en occupe.","rats_ok",P(A.Quest(Q.Rats,1))); d.R("rats","Qu'est-ce que je dois savoir ?","rats_info"); d.R("rats","Pas maintenant.",null,null,0);
  d.R("rats_info","Très bien. J'y vais.",null,P(A.Quest(Q.Rats,1))); d.R("rats_info","Non merci. Les rats, très peu pour moi.",null,null,0);
  return d.Done(); }
 public static D Firmin(){ var d=new D("BOFIRMI","Firmin, le marchand","La boutique est fermée. Pour toi, elle le restera !");
  d.N("accueil","Bonjour, bonjour ! Firmin, marchand général. Si je ne l'ai pas, c'est que ça n'existe pas. Ou que je l'ai déjà vendu.",A.Met());
  d.N("retour","Qu'est-ce que je peux faire pour toi ?");
  d.N("nouvelles","Klamath est à l'est : des trappeurs, des peaux de gecko, et l'odeur qui va avec. Si tu vas plus loin, méfie-toi de la Fosse. On y vend des gens comme moi je vends des casseroles.");
  d.N("leo","Ca se voit tant que ça ? C'est mon fils, Léo. Il a neuf ans et il n'a peur de rien, c'est bien le problème. Il voulait voir le nid des rats sous l'usine. Il n'est pas rentré depuis hier soir.");
  d.N("leo_peur","J'ai essayé. Avec ma jambe, j'ai mis un quart d'heure à descendre l'échelle et dix secondes à la remonter. Les rats étaient trop nombreux.");
  d.N("leo_ok","Merci... Il a dû descendre plus bas que la cave, dans les galeries. Ramène-le-moi, et tu auras ce que j'ai de mieux.");
  d.N("leo_attend","Toujours rien ? Les galeries, sous la cave de l'usine. Il est là-bas, j'en suis sûr. Dépêche-toi, je t'en prie.");
  d.N("leo_fini","Il est là, sale comme un peigne, et il ne parle que de toi ! Prends ça : c'est solide, et pour toi c'est gratuit. Et désormais, je te fais un prix.",A.Quest(Q.Leo,3),A.Give(JACKET,1),A.Give(STIM,2),A.Xp(200),A.Karma(20));
  d.N("mort","On m'a raconté ce qui s'est passé en bas. Mon Léo... Sors de ma boutique. Sors, avant que j'oublie que je suis un homme calme.",A.Quest(Q.Leo,4));
  d.N("bete","Toi vouloir acheter ? Montrer du doigt. Voilà. Comme ça.");
  d.Start("mort",C.Is(M.Leo,2)); d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){
   d.R(n,"Montre-moi ce que tu as.","retour",P(C.Quest(Q.Leo,CondOp.NotEqual,3),A.Barter()),0);
   d.R(n,"Montre-moi ce que tu as. Au prix d'ami.","retour",P(C.At(Q.Leo,3),A.Barter(-20)),0);
   d.R(n,"Léo est rentré ?","leo_fini",P(C.At(Q.Leo,2)));
   d.R(n,"Tu as l'air d'avoir des soucis.","leo",P(C.At(Q.Leo,0)));
   d.R(n,"Où est-ce que je dois chercher Léo ?","leo_attend",P(C.At(Q.Leo,1)));
   d.R(n,"Quelles sont les nouvelles ?","nouvelles"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Au revoir.",null,null,0); }
  d.R("leo,leo_peur","Je vais le chercher.","leo_ok",P(A.Quest(Q.Leo,1))); d.R("leo","Pourquoi n'y vas-tu pas toi-même ?","leo_peur"); d.R("leo,leo_peur","Je n'ai pas le temps.",null,null,0);
  d.R("nouvelles,leo_attend,bete","Autre chose...","retour"); d.R("nouvelles,leo_ok,leo_attend,leo_fini,bete","A plus tard.",null,null,0); d.R("mort","[Partir]",null,null,0);
  var g=d.G.Shop; void S(int pid,int min,int max,int chance=100)=>g.Goods.Add(new ShopGood{Pid=pid,Min=min,Max=max,Chance=chance});
  S(STIM,1,3); S(POWDER,2,5); S(4,1,2); S(7,1,1); S(45,2,4); S(79,2,4); S(127,1,1); S(126,1,3); S(284,2,5); S(124,2,6); S(106,1,4); S(29,1,2); S(49,1,2,60); S(84,1,1,50); S(75,1,1,50); S(299,1,1,40); S(101,1,1,60); S(289,1,1,60); S(47,1,1,30); S(86,1,1,30);
  g.CapsMin=180; g.CapsMax=320; g.Days=3;
  return d.Done(); }
 public static D Odile(){ var d=new D("BOODILE","Odile, la contremaitresse","Tu as levé la main sur les miens. Dehors !");
  d.N("accueil","Attention où tu mets les pieds, il y a un trou au milieu de l'atelier. Odile, contremaîtresse. Si tu cherches du travail, tu tombes bien. Si tu cherches les ennuis, tu tombes mal.",A.Met());
  d.N("retour","Oui ? Fais vite, je travaille."); d.Line("retour","Tu entends cette machine ? Moi, je dors mieux depuis qu'elle tourne. Alors, qu'est-ce qui t'amène ?",C.Is(M.Gen,1));
  d.N("usine","Des clous, des boulons, des pointes de lance, des casseroles. On fond la ferraille dans la cuve et on la passe dans les presses. Avant la guerre, ils faisaient des pièces de tracteur ici. Nous, on fait ce qui se vend.");
  d.N("gen","Tout est arrêté. La génératrice est morte la semaine dernière : le régulateur a grillé. J'en ai un de rechange, une petite pièce mécanique, mais la caisse est restée dans la cave. Et dans la cave, il y a les rats.");
  d.N("gen_ok","Cherche une caisse en métal, en bas. Ensuite, monte la pièce sur la génératrice, au fond de l'atelier. Si tu t'y connais en mécanique, tu peux aussi essayer de la réparer sans pièce de rechange. Elle ne sera pas plus cassée qu'avant.");
  d.N("gen_attend","La pièce est dans une caisse en métal, à la cave. La génératrice est au fond de l'atelier, près des placards. Le reste, c'est de l'huile de coude.");
  d.N("gen_fini","J'ai entendu ! J'avais oublié à quel point ce vacarme est agréable. Voilà 150 dollars, et un couteau sorti de nos presses. Tu ne trouveras pas mieux d'ici à Klamath.",A.Quest(Q.Gen,3),A.Caps(150),A.Give(CKNIFE,1),A.Xp(250));
  d.N("vol","Puisque tu demandes... Il me manque des pièces. Des boulons, du cuivre, des outils. Un peu chaque semaine. C'est quelqu'un d'ici, et ça me rend malade. Trouve qui, et dis-moi la vérité.");
  d.N("vol_ok","Discrètement, hein. Je ne veux pas d'une chasse aux sorcières. Regarde dans les maisons, parle aux gens.");
  d.N("vol_attend","Alors ? Non ? Continue de chercher. Du cuivre, ça ne s'envole pas.");
  d.N("vol_qui","Je t'écoute.");
  d.N("vol_nino","Nino... Je lui ai appris le métier. Bon. Un vol est un vol. Ce soir, il fera son sac. Voilà ce que je te dois.",A.Quest(Q.Vol,3),A.MVar(M.Nino,2),A.Caps(100),A.Xp(150));
  d.N("vol_dur","Je l'aurais aidé, s'il était venu me voir. Il a préféré voler. Ce soir, il fera son sac. Voilà ce que je te dois.",A.Quest(Q.Vol,3),A.MVar(M.Nino,2),A.Caps(100),A.Xp(150));
  d.N("vol_pardon","Josette est malade à ce point ? Et cette tête de mule n'a rien dit... Il gardera sa place, et l'usine paiera les remèdes. Merci d'avoir creusé un peu. Voilà ce que je te dois.",A.Quest(Q.Vol,4),A.MVar(M.Nino,1),A.Caps(100),A.Xp(300),A.Karma(30));
  d.N("vol_rats","Les rats... Bien sûr. Et la nuit, ils reviennent tout remettre en place, maintenant ? Enfin. Le compte y est de nouveau, et c'est ce qui m'intéresse. Tiens, pour ta peine.",A.Quest(Q.Vol,4),A.Caps(50),A.Xp(250),A.Karma(10));
  d.N("bete","Pose ça. Non, pose. Voilà. Doucement.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){
   d.R(n,"La génératrice tourne de nouveau.","gen_fini",P(C.Quest(Q.Gen,CondOp.LessThan,3),C.Is(M.Gen,1)));
   d.R(n,"Je sais qui se sert dans ton stock.","vol_qui",P(C.At(Q.Vol,2)));
   d.R(n,"Quel genre de travail ?","gen",P(C.At(Q.Gen,0),C.Is(M.Gen,0)));
   d.R(n,"Rappelle-moi, pour la génératrice ?","gen_attend",P(C.At(Q.Gen,1)));
   d.R(n,"Il y a autre chose qui ne va pas ?","vol",P(C.At(Q.Vol,0),C.At(Q.Gen,3)));
   d.R(n,"Pour les pièces volées, je cherche encore.","vol_attend",P(C.At(Q.Vol,1)));
   d.R(n,"Que fabriquez-vous ici ?","usine"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Je te laisse travailler.",null,null,0); }
  d.R("usine,gen_attend,vol_attend,gen_fini","J'ai une autre question.","retour"); d.R("usine,gen_ok,gen_attend,gen_fini,vol_ok,vol_attend,vol_nino,vol_dur,vol_pardon,vol_rats,bete","Au revoir.",null,null,0);
  d.R("gen","Je vais chercher cette pièce.","gen_ok",P(A.Quest(Q.Gen,1))); d.R("gen","Je peux sans doute la réparer sans pièce.","gen_ok",P(C.Skill(REPAIR,40),A.Quest(Q.Gen,1))); d.R("gen","Ca ne m'intéresse pas.",null,null,0);
  d.R("vol","Je vais ouvrir l'oeil.","vol_ok",P(A.Quest(Q.Vol,1))); d.R("vol","Je ne fais pas la police.",null,null,0);
  d.R("vol_qui","C'est Nino. Il revend les pièces à un caravanier.","vol_nino");
  d.Roll("vol_qui","C'est Nino, mais c'est pour soigner Josette. Donne-lui une chance.",SPEECH,20,"vol_pardon","vol_dur");
  d.Roll("vol_qui","C'étaient les rats. Ils emportent tout ce qui brille.",SPEECH,0,"vol_rats","vol_attend",P(C.Is(M.Nino,1)));
  d.R("vol_qui","Laisse-moi encore un peu de temps.",null,null,0);
  return d.Done(); }
 public static D Nino(){ var d=new D("BONINO","Nino","Ne m'approche pas !");
  d.N("accueil","Hein ? Ah, salut. Moi, c'est Nino. Je travaille aux presses. Enfin, quand elles marchent.",A.Met()); d.Line("accueil","Hein ? Ah, salut. Moi, c'est Nino. Je travaille aux presses. Elles tournent de nouveau, tu entends ça ?",C.Is(M.Gen,1));
  d.N("retour","Salut. Tu voulais quelque chose ?");
  d.N("travail","Tu poses la plaque, tu baisses le levier, tu retires tes doigts. Le plus important, c'est l'ordre.");
  d.N("non","Des pièces ? Quelles pièces ? Non. Rien vu. Demande aux autres.");
  d.N("aveu","Pas si fort ! ... D'accord, c'est moi. Ma grand-mère est malade des poumons. Un caravanier me donne des remèdes contre du cuivre. J'aurais dû en parler à Odile, mais j'avais honte.",A.Quest(Q.Vol,2));
  d.N("attend","Alors ? Tu... tu as parlé à Odile ?");
  d.N("dire","Je comprends. Laisse-moi au moins prévenir ma grand-mère.");
  d.N("merci","Tu... tu me les donnes ? Je remettrai tout en place cette nuit, jusqu'au dernier boulon. C'est promis. Merci.",A.MVar(M.Nino,1),A.Xp(100),A.Karma(20));
  d.N("promis","J'ai tout remis en place, je te le jure. Pour Odile... dis-lui ce que tu veux. Je l'ai mérité.");
  d.N("sauve","Ma grand-mère respire mieux. Et moi aussi. Je ne l'oublierai pas.");
  d.N("vire","Odile m'a donné jusqu'à ce soir pour partir. Tu dois avoir la conscience tranquille.");
  d.N("bete","Euh... oui. Pareil pour toi.");
  d.Start("vire",C.At(Q.Vol,3)); d.Start("sauve",C.At(Q.Vol,4)); d.Start("promis",C.At(Q.Vol,2),C.Is(M.Nino,1)); d.Start("attend",C.At(Q.Vol,2)); d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){
   d.R(n,"J'ai trouvé la caisse, chez toi. Avec le poinçon de l'usine.","aveu",P(C.At(Q.Vol,1),C.Is(M.Stash,1)));
   d.R(n,"Tu sais quelque chose sur les pièces qui disparaissent ?","non",P(C.At(Q.Vol,1)));
   d.R(n,"C'est dur, le travail aux presses ?","travail"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"A plus tard.",null,null,0); }
  d.R("non","Tu transpires beaucoup, pour quelqu'un qui n'a rien vu.","aveu",P(C.Or(C.Stat(PER,7)),C.Skill(SPEECH,50))); d.R("non","Bon. Merci quand même.",null,null,0);
  foreach(var n in new[]{"aveu","attend"}){
   d.R(n,"Tiens, des poudres médicinales pour elle. Et rends les pièces.","merci",P(C.Item(POWDER,2),A.Take(POWDER,2)));
   d.R(n,"Voilà un stimpak pour elle. Et rends les pièces.","merci",P(C.Item(STIM,1),A.Take(STIM,1)));
   d.R(n,"Je vais devoir le dire à Odile.","dire"); d.R(n,"J'ai besoin d'y réfléchir.",null,null,0); }
  d.R("travail,bete","Bon courage.",null,null,0); d.R("dire,merci,promis,sauve,vire","Au revoir.",null,null,0);
  return d.Done(); }
 public static D Josette(){ var d=new D("BOJOSET","Josette","Au secours !");
  d.N("accueil","Approche, je n'y vois plus grand-chose. Tu viens d'Arroyo, toi. Ca se sent : la sauge et la fumée. Moi, c'est Josette.",A.Met());
  d.N("retour","Ah, c'est encore toi. Assieds-toi, si tu trouves une chaise qui tient debout.");
  d.N("sante","Je tousse. A mon âge, c'est presque une occupation. Mon petit-fils Nino me rapporte des remèdes, il est si gentil. Je ne sais pas où il les trouve."); d.Line("sante","Beaucoup mieux ! J'ai même grondé Nino ce matin, sans m'arrêter une seule fois pour tousser.",C.At(Q.Vol,4)); d.Line("sante","Mal. Nino est parti, et il ne m'a pas dit pourquoi. La maison est bien silencieuse.",C.At(Q.Vol,3));
  d.N("argent","Avec sa paye de l'usine ? Non... Tiens, c'est vrai, ça. Tu ne vas pas lui faire d'ennuis, hein ? C'est un bon garçon.");
  d.N("vieux","Quand ma mère était petite, des gens sont passés, qui montaient vers le nord. Leur chef portait une combinaison bleue avec un 13 dans le dos. Il lui a demandé de l'eau. Elle disait toujours qu'il avait l'air plus fatigué qu'un héros.");
  d.N("bete","Pauvre petite chose. Tiens, prends un biscuit. Ah non, je n'en ai plus.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){ d.R(n,"Comment vous sentez-vous ?","sante"); d.R(n,"Racontez-moi le vieux temps.","vieux"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Reposez-vous.",null,null,0); }
  d.R("sante","Nino a de quoi payer des remèdes ?","argent",P(C.At(Q.Vol,1))); d.R("sante,vieux,argent","J'ai une autre question.","retour"); d.R("sante,vieux,argent,bete","Reposez-vous.",null,null,0);
  return d.Done(); }
 public static D Leo(){ var d=new D("BOLEO","Léo, dans les galeries","Papa !");
  d.N("accueil","Chut ! Tu vas réveiller la Grosse ! ... C'est papa qui t'envoie ? Je ne suis pas perdu. J'explore.",A.Met());
  d.N("retour","On y va ? J'ai faim. J'ai mangé tous mes biscuits, et les rats ont mangé les miettes.");
  d.N("peur","Je voudrais bien, mais les rats sont entre moi et l'échelle. Si tu les chasses des galeries, je remonte en courant.");
  d.N("grosse","C'est la maman de tous les autres. Elle est grande comme un chien, elle n'y voit rien, mais elle entend tout. Même quand on respire.");
  d.N("part","La voie est libre ? Super ! Dis, tu leur diras que je n'ai pas eu peur, hein ?",A.Quest(Q.Leo,2),A.MVar(M.Leo,1),A.Xp(50));
  d.N("bete","T'es bizarre, toi. J'aime bien.");
  d.Start("retour",C.Met(true)); d.Start("accueil");
  foreach(var n in new[]{"accueil","retour"}){
   d.R(n,"Il n'y a plus de rats. Tu peux rentrer chez toi.","part",P(C.Is(M.RatsGallery,0)),0);
   d.R(n,"Ton père s'inquiète. Il faut rentrer.","peur",P(C.MVar(M.RatsGallery,CondOp.AtLeast,1)));
   d.R(n,"C'est quoi, la Grosse ?","grosse"); d.R(n,"Gah ?","bete",null,-3); d.R(n,"Ne bouge pas d'ici. Je reviens.",null,null,0); }
  d.R("peur","Accroche-toi à mon sac et ne fais pas un bruit. On passe entre eux.","part",P(C.Or(C.Stat(CHA,7)),C.Skill(8,50))); d.R("peur","Je m'en charge.",null,null,0);
  d.R("grosse,bete","Je vois.","retour",null,0); d.R("part","File, je te suis.",null,null,0);
  return d.Done(); }
 public static D LeoHome(){ var d=new D("BOLEO2","Léo, à la boutique","Papa ! Papa !");
  d.N("accueil","Papa a dit que je n'avais plus le droit de descendre à la cave. Il n'a rien dit pour le toit.");
  d.N("rats","Tu les as tous eus ? Même la Grosse ? Quand je serai grand, je ferai pareil. Mais avec un lance-flammes.");
  d.Start("accueil"); d.R("accueil","Tu n'as plus peur des rats ?","rats"); d.R("accueil,rats","Sois sage.",null,null,0);
  return d.Done(); }
}
