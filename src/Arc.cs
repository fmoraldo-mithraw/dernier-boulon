using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using System.Text.RegularExpressions; using OFFalloutEditor;
/// Vault 47: items, scripts, texts. Everything is written in French and in English.
public static partial class Make {
 public static readonly SortedSet<string> Untold=new SortedSet<string>(StringComparer.Ordinal); static Dictionary<string,string> tr;
 static Dictionary<string,string> Table(){ if(tr!=null) return tr; tr=new Dictionary<string,string>(); if(File.Exists("content/tr.txt")) foreach(string l in File.ReadAllLines("content/tr.txt")) if(l.Trim().Length>0){ string[] p=Dsl.Both(l).Split('¦'); tr[p[0]]=p[1]; } return tr; }
 /// French and English of a text: "fr¦en", or a French one that the table translates.
 public static readonly Regex Sexes=new Regex(@"<([^<>^]*)\^([^<>^]*)>"); static bool woman;
 /// (le client^la cliente) between angle brackets says how a text speaks to a man and to a woman.
 public static (string fr,string en) Two(string s){ s=(s??"").Trim(); if(tr==null) Table(); if(s.IndexOf('^')>=0) s=Sexes.Replace(s,m=>m.Groups[woman?2:1].Value); int i=s.IndexOf('¦'); string fr=i<0?s:s.Substring(0,i).Trim(), en=i<0?"":s.Substring(i+1).Trim(); if(i<0){ if(fr.Length==0||fr=="..."||!fr.Any(char.IsLetter)) en=fr; else if(!Table().TryGetValue(fr,out en)){ Untold.Add(fr); en=fr; } }
  foreach(string t in new[]{fr,en}) if(t.Any(c=>c>255||c==0xC9||c==0xC0||c==0xCA||c==0xC8||c=='¦'||c=='|'||c=='{'||c=='}'||c=='^'||c=='<'||c=='>')) throw new Exception("bad letter: "+t); return (fr,en); }
 static byte[] Side(DialogueDocument d,string name,bool en){ var o=DialogueDocument.CreateNew(name+".MSG"); o.Entries.Clear(); foreach(var e in d.Entries){ var t=Two(e.Text); o.Entries.Add(new DialogueEntry{Id=e.Id,Sound=e.Sound,Text=en?t.en:t.fr}); } return o.WriteBytes(); }
 /// Reads and writes the texts of one language, as the Language list of SHELTER does.
 static void In(string language,Action what){ Fs.UseLanguage(language); try{ what(); } finally{ Fs.UseLanguage("french"); } }
 static void Both(Action<bool> what){ foreach(bool en in new[]{false,true}) In(en?"english":"french",()=>what(en)); }
 static void Text(string name,DialogueDocument doc){ Fame.Words(name,doc); if(Dry){ foreach(bool en in new[]{false,true}) Side(doc,name,en); return; }
  Both(en=>GameList.Write(Fs,"text/english/dialog/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false));
  // sfall reads this file instead for a heroine (FemaleDialogMsgs in ddraw.ini).
  if(doc.Entries.Any(e=>Sexes.IsMatch(e.Text??""))){ woman=true; try { Both(en=>GameList.Write(Fs,"text/english/dialog_female/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false)); } finally { woman=false; } } }
 /// Texts of the game's own lists, in both languages.
 public static void Name(string file,int id,string name,string about)=>Lists(file,new Dictionary<int,string>{{id,name},{id+1,about}});
 static void Lists(string file,IDictionary<int,string> texts){ Both(en=>GameList.SetTexts(Fs,"text/english/game/"+file+".msg",texts.ToDictionary(t=>t.Key,t=>{var w=Two(t.Value); return en?w.en:w.fr;}))); }
 static void Fresh()=>T.Db=ProtoDatabase.Load(GameFileSystem.Open(T.Root));

 // ---- items and Iris
 static void Items(){
  void Item(string key,int like,int cost,int weight,string name,string about){ T.Db.TryGet(like,out var p); byte[] raw=Fs.ReadFile("proto/items/"+p.FileName); var rec=ProtoRecord.Read(0,raw,false); var saved=rec.Clone(); rec.Name=Two(name).fr; rec.Description=Two(about).fr; saved.Name=p.Name; saved.Description=p.Description; if(rec.Field("cost")!=null) rec.Set("cost",cost); int pid=ProtoWriter.Duplicate(Fs,T.Db,T.Art,p,rec,saved); Fresh(); T.Db.TryGet(pid,out var made); int id=made.MessageId; In("english",()=>GameList.SetTexts(Fs,"text/english/game/pro_item.msg",new Dictionary<int,string>{{id,Two(name).en},{id+1,Two(about).en}})); Dsl.Items[key]=pid; Say("item "+key+" "+pid+" text "+id); }
  Item("TAG",56,5,0,"Etiquette d'oreille R-1¦Ear tag R-1","Une étiquette de métal, percée. \"R-1. Abri 47. Si vous trouvez ce sujet, courez.\"¦A punched metal tag. \"R-1. Vault 47. If you find this subject, run.\"");
  Item("FIOLE",126,50,0,"Fiole de Sérénité-7¦Vial of Serenity-7","Un liquide bleu, très calme. L'étiquette précise : \"Ne pas goûter, même si ça vous semble une bonne idée. Surtout si ça vous semble une bonne idée.\"¦A blue liquid, very calm. The label says: \"Do not taste, even if it seems like a good idea. Especially if it seems like a good idea.\"");
  Item("DOSSIER",448,0,1,"Dossier de Vasseur¦Vasseur's file","Une chemise jaunie, marquée \"Correspondance avec le siège\". Elle est presque vide, et c'est bien là tout le problème.¦A yellowed folder: \"Correspondence with headquarters\". It's almost empty, and that's the whole problem.");
  Item("LOG",294,0,0,"Journal de Bonne-Entente¦Harmony log","L'holodisque d'un observateur. Plus on avance dans le journal, plus les entrées sont courtes.¦An observer's holodisk. The last entries are shorter than the others.");
  Item("REMEDE",440,150,0,"Remède pour les poumons¦Lung remedy","\"Aérosol 12 : antidote. Ne pas distribuer.\" Le mot \"pas\" est souligné deux fois.¦\"Aerosol 12: antidote. Do not distribute.\" The word \"not\" is underlined twice.");
  Item("RAPV",448,0,1,"Rapport de Vis-à-Vis¦Loggerheads report","Quatorze ans de querelles, en colonnes. Dans la marge du dernier cahier : "+(char)34+"Ils n'ont plus besoin de nous."+(char)34+"¦Fourteen years of quarrels, in columns. In the margin of the last notebook: "+(char)34+"They don't need us anymore."+(char)34);
  Item("RAPP",448,0,1,"Rapport de Providence¦Providence report","Vingt ans de rapports identiques : "+(char)34+"Gratitude : néant."+(char)34+"¦Twenty years of identical reports: "+(char)34+"Gratitude: none."+(char)34);
  Item("FICHE",448,0,0,"Fiche de sélection¦Selection form","Site 5. Sujet : Firmin, marchand. "+(char)34+"Ce qu'il a de plus précieux : voir rapport Delmas, page 4. Retrait proposé : l'enfant."+(char)34+" Au crayon : "+(char)34+"Excellente plume !"+(char)34+"¦Site 5. Subject: Firmin, merchant. "+(char)34+"Most precious possession: see Delmas report, page 4. Proposed withdrawal: the child."+(char)34+" In pencil: "+(char)34+"Beautifully written!"+(char)34);
  Item("BILAN",448,0,1,"Bilan des quatre sites¦Findings from the four sites","Cent soixante ans de recherche, résumés par Auguste en une ligne : "+(char)34+"Le groupe témoin allait bien."+(char)34+"¦A hundred and sixty years of research, summed up by Auguste in one line: "+(char)34+"The control group was fine."+(char)34);
  Item("CLE",298,0,0,"Clé des archives¦Archive key","Une petite clé, collée à un bonbon fossilisé.¦A small key, stuck to a fossilized piece of candy.");
  Item("COEUR",253,500,3,"Coeur d'écoute¦Listening Core","Une pièce de cuivre et de verre, encore tiède, qui bat doucement. Quand on parle à côté, elle bat plus vite.¦A piece of copper and glass, warm and beating. When you talk near it, it beats faster.");
  Item("CAISSE",566,5,0,"Matériel Vault-Tec classé¦Classified Vault-Tec equipment","\"CLASSE. Coniforme. Quatre mille unités.\" La caisse ne pèse presque rien, et elle froufroute quand on la secoue.¦\"CLASSIFIED. Coniform. Four thousand units.\" It weighs next to nothing, and it rustles.");
  Item("PAIN",550,20,3,"Relique 213¦Relic 213","Un grille-pain chromé. L'étiquette dit : \"Arme probable. Ne pas brancher.\" Il y a pourtant des miettes au fond.¦A chrome toaster. A tag says: \"Probable weapon. Do not plug in.\" There are crumbs.");
 }
 /// The two raider chiefs: people of the game in combat armor (a bounty hunter, and the bounty hunters' chief). They had prototypes of their own, 551 and 552; but SHELTER gives the same numbers to
 /// whatever its community adds, in the game's data folder, which comes before the mods: the list of critters then stopped at 551, and the game crashed as it loaded the Tollhouse.
 public static int ChiefM=1<<24|187,ChiefF=1<<24|186;
 /// The armor a raider is drawn in, in the bag too: it is there to be taken.
 static MapObject Dress(Town t,MapObject o){ string art=Path.GetFileNameWithoutExtension(T.Art.ResolveObjectArt(o.Fid)??"").ToLowerInvariant(); int armor=art.Contains("lthr")?1:art.Contains("metl")?2:art.Contains("cmbt")?17:0; if(armor>0) t.Item(o,armor,1); else Say("ARMURE inconnue "+art); return o; }
 public static int IrisPid;
 static int ArtOf(string name){ string[] l=ProtoDatabase.SplitLines(Fs.ReadFile("art/critters/critters.lst")); int i=Array.FindIndex(l,x=>x.Split(',')[0].Trim().Equals(name,StringComparison.OrdinalIgnoreCase)); if(i<0) throw new Exception("no art "+name); return 1<<24|i; }
 static void IrisProto(){
  const string list="proto/critters/critters.lst"; string[] lines=ProtoDatabase.SplitLines(Fs.ReadFile(list)); int line=lines.Length+1; T.Db.TryGet(1<<24|66,out var like); byte[] raw=(byte[])Fs.ReadFile("proto/critters/"+like.FileName).Clone(); void W(int word,int v)=>FrmPicture.Be(raw,word*4,v,4); int text=line*100;
  // her own way of fighting
  string ai=L1.GetString(Fs.ReadFile("data/ai.txt")); int packet=Regex.Matches(ai,@"(?mi)^[ \t]*packet_num[ \t]*=[ \t]*(\d+)").Cast<Match>().Max(x=>int.Parse(x.Groups[1].Value))+1;
  int first=0; Both(en=>first=Math.Max(first,DialogueDocument.Read("combatai.msg",Fs.ReadFile("text/english/game/combatai.msg")).Entries.Max(e=>e.Id))); first=(first/100+1)*100;
  string[][] says={ new[]{"Je note que ça fait très mal.¦Noted: it hurts.","Aïe ! J'avais pourtant tout lu sur la douleur !¦Ow! And this is so well documented!","Sur une échelle de dix, je dirais sept. Non, huit.¦Pain: seven out of ten. No. Eight.","Ca ne se passait pas comme ça dans le simulateur !¦The simulator never did that!"}, new[]{"Je recule un peu pour mieux observer !¦Stepping back for a better view!","Repli méthodologique !¦Methodological retreat!","Celui-ci ne convient plus, je change d'échantillon !¦Changing samples!"}, new[]{"N'y voyez rien de personnel, c'est pour les statistiques.¦Nothing personal. It's for the statistics.","Un, deux... On tire à trois, ou juste après trois ?¦One, two... do we shoot on three, or after three?","Pardon d'avance !¦Sorry in advance!","Le sujet est hostile. Je confirme, il est même très hostile.¦Hostile subject. I confirm: very hostile."}, new[]{"Raté. Je vais devoir recommencer l'expérience.¦Missed. Repeating the experiment.","Celui-là, c'était le tir de contrôle.¦That was the control shot.","Marge d'erreur !¦Margin of error!"}, new[]{"Excusez-moi, je passe.¦Excuse me, coming through.","Je me mets en position trois, comme dans le manuel.¦Position three, like in the manual."} };
  var set=new FollowerSetup{Pid=1<<24|line,Name="IRIS",FirstPacket=packet-4,FirstLine=first,Chance=30,BestWeapon=4,Keeps=0,Targets=0,Drugs=2,FleeAt=3}; for(int i=0;i<says.Length;i++) set.Says[i]=string.Join("\n",says[i].Select(z=>Two(z).fr));
  string p=set.Packet(4); GameList.Write(Fs,"data/ai.txt",L1.GetBytes(ai+(ai.EndsWith("\n")?"":"\r\n")+"\r\n"+p),false,false);
  var words=new Dictionary<int,string>(); for(int i=0;i<says.Length;i++) for(int k=0;k<says[i].Length;k++) words[first+i*10+k]=says[i][k]; Lists("combatai",words);
  W(0,1<<24|line); W(1,text); W(2,ArtOf("nfvalt")); W(7,-1); W(8,-1); W(9,packet); W(10,0); W(11,0); int[] spec={5,8,5,6,8,7,6}; for(int i=0;i<7;i++) W(12+i,spec[i]); for(int i=0;i<35;i++) W(47+i,0);
  W(19,42); W(20,8); W(21,7); W(24,150); W(25,2); W(26,14); W(27,1); W(28,6); W(12+33,29); W(12+34,1); int[] sk={52,20,10,30,25,20,25,20,45,40,20,30,60,55,45,20,15,25}; for(int i=0;i<18;i++) W(82+i,sk[i]); W(101,120); W(102,1);
  if(T.Db.Catalog.Any(q=>(q.Pid>>24)==1&&q.MessageId==text)) throw new Exception("critter text taken"); string name=GameList.FreeProtoName(Fs,"critters",lines,line); GameList.Write(Fs,"proto/critters/"+name,raw,false,true); GameList.Append(Fs,list,new[]{name}); Lists("pro_crit",new Dictionary<int,string>{{text,"Iris"},{text+1,"Une technicienne en combinaison bleue. Elle penche la tête, comme si le monde entier parlait trop bas.¦A technician in a blue suit. She tilts her head, as if the world were speaking too softly."}});
  IrisPid=1<<24|line; Dsl.Items["IRISPID"]=IrisPid; Fresh(); Say("Iris "+line+" "+name+" packet "+packet+" lines "+first); }

 // ---- behaviour
 const string DEAD="((critter_state(self_obj) bwand 1) != 0)";
 /// hide and die are script conditions; onMap = decided only when the map is entered (nobody vanishes before the player's eyes).
 static string Acts(int hostile,string hide,string die,string destroy="",string more="",bool fights=true,bool onlyEnter=false){ var sb=new StringBuilder();
  sb.Append("procedure bo_state begin\n"); if(hide!=null) sb.Append("   if ("+hide+") then set_obj_visibility(self_obj, 1);\n   else set_obj_visibility(self_obj, 0);\n"); if(die!=null) sb.Append("   if (("+die+") and (not "+DEAD+")) then kill_critter(self_obj, 48 + (tile_num(self_obj) % 2));\n"); sb.Append("end\n");
  sb.Append("procedure map_enter_p_proc begin\n   call bo_state;\nend\n"); sb.Append(onlyEnter?"// Pendant une visite on arrive, mais on ne disparait pas sous les yeux du joueur.\nprocedure map_update_p_proc begin\n   if (not ("+hide+")) then call bo_state;\nend\n":"procedure map_update_p_proc begin\n   call bo_state;\nend\n");
  sb.Append("procedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var("+hostile+", 1);\nend\n");
  sb.Append("procedure critter_p_proc begin\n"); if(die!=null) sb.Append("   if ("+die+") then call bo_state;\n"); sb.Append(more); if(fights) sb.Append("   if (map_var("+hostile+") == 1"+(hide!=null?" and not ("+hide+")":"")+") then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\n"); sb.Append("end\n");
  if(destroy.Length>0) sb.Append("procedure destroy_p_proc begin\n"+destroy+"end\n"); return sb.ToString(); }
 static string Looks(int id)=>"procedure description_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, "+id+"));\nend\n";
 const string Machine="procedure use_p_proc begin\n   script_overrides;\n   dialogue_system_enter;\nend\n";
 public const string P9="global_var(685) == 14 and cur_map_index == {AB}", TAKEN="(global_var(672) == 3 or global_var(672) == 8)", ASSAULT="global_var(658) == 2 and global_var(672) < 3";
 static string Var(string s)=>s.Replace("{AB}",Dsl.Numbers["M_AB"].ToString()).Replace("{IRIS}",Dsl.Items["IRISPID"].ToString());

 /// The round platform of the bunker opens its panel when one steps on it, like the lifts of the game: the real one with buttons (section 40 of mods/elevators.ini,
 /// added by install.sh), or our own list of floors when that section is missing.
 public const int Panel=40;
 static string Step(string level){ const string at="   if (fixed_param == 1) then where"; if(!level.Contains(at)) throw new Exception("lift"); return "variable bo_on := 1;\nprocedure bo_step begin\n   variable far;\n   if (elevation(dude_obj) == elevation(self_obj)) then begin\n      far := tile_distance_objs(self_obj, dude_obj);\n      if (far > 3) then bo_on := 0;\n      else if ((far <= 1) and (bo_on == 0) and (combat_is_initialized == 0)) then begin\n         bo_on := 1;\n         if (get_ini_setting(\"mods\\\\elevators.ini|"+Panel+"|ButtonCount\") > 0) then metarule(15, "+Panel+");\n         else dialogue_system_enter;\n      end\n   end\nend\nprocedure map_enter_p_proc begin\n   rm_timer_event(self_obj);\n   add_timer_event(self_obj, 5, 60);\nend\n"+level.Replace(at,"   if (fixed_param == 60) then begin\n      add_timer_event(self_obj, 5, 60);\n      call bo_step;\n      return;\n   end\n"+at); }
 static string Level(int[] h){ return "procedure timed_event_p_proc begin\n   variable where;\n   variable list;\n   variable n;\n   variable who;\n   if (fixed_param == 1) then where := "+h[0]+";\n   else if (fixed_param == 2) then where := "+h[1]+";\n   else where := "+h[2]+";\n   gfade_out(400);\n   // Tout le groupe prend l'ascenseur.\n   list := party_member_list(0);\n   n := 0;\n   while (n < len_array(list)) do begin\n      who := get_array(list, n);\n      if (who != dude_obj) then critter_attempt_placement(who, tile_num_in_direction(where, (n % 6), 1 + (n / 6)), fixed_param - 1);\n      n := n + 1;\n   end\n   move_to(dude_obj, where, fixed_param - 1);\n   gfade_in(400);\nend\n"; }
 static string Grow()=>@"
// Iris apprend : tous les deux niveaux du joueur, elle devient plus solide et tire mieux. Rien n'est a faire dans party.txt.
procedure iris_grow begin
   variable steps;
   steps := (get_pc_stat(1) - 6) / 2;
   // Elle a parle a Firmin : elle n'a plus rien a perdre.
   if ((global_var(661) == 2) or (global_var(661) == 5)) then steps := steps + 2;
   if (global_var(661) == 6) then steps := steps + 3;
   if ((global_var(655) bwand 4194304) != 0) then steps := steps + 1;   // elle a lu les noms avec Moise
   if (steps < 0) then steps := 0;
   if (steps > 10) then steps := 10;
   if (steps == iris_steps) then return;
   iris_steps := steps;
   set_critter_base_stat(self_obj, 7, 42 + steps * 9);
   set_critter_base_stat(self_obj, 8, 8 + steps / 5);
   set_critter_base_stat(self_obj, 9, 7 + steps * 2);
   set_critter_base_stat(self_obj, 17, steps / 3);
   set_critter_base_stat(self_obj, 24, steps * 3);
   set_critter_skill_points(self_obj, 0, 52 + steps * 9);
   set_critter_skill_points(self_obj, 2, 10 + steps * 7);
   set_critter_skill_points(self_obj, 6, 25 + steps * 4);
   if (steps > local_var({L})) then begin
      if ((local_var({L}) >= 0) and (party_member_obj(obj_pid(self_obj)) == self_obj)) then display_msg(message_str(NAME, 111));
      critter_heal(self_obj, 9 * (steps - local_var({L})));
      set_local_var({L}, steps);
   end
end
";
 /// What Iris says the first time she walks into each place.
 static readonly (string map,string words)[] Sights={ ("M_DB","Là, regardez, c'est Basile ! Non, ne le regardez pas. Si, regardez-le quand même.¦There! That's Basile! Don't look at him. No, do look at him."),("M_AB","Faites comme si j'étais morte, d'accord ? Officiellement, je le suis.¦Act as if I were dead. They insist on it."),("M_BE","Je n'avais jamais rien entendu sur le canal de ce village. Maintenant, je sais pourquoi.¦I'd never heard anything on this channel. Now I know why."),("M_VV","Les Pairs vivent d'un côté, les Impairs de l'autre, et nous, on respire au milieu de la route.¦Evens on one side, Odds on the other. And us, breathing in the middle."),("M_PR","Surtout, ne dites merci à personne, ici. Ca fausserait vingt ans de résultats.¦Don't say thank you. It skews the results."),("M_PE","Gardez bien le reçu. C'est le seul papier honnête de toute la région.¦Keep the receipt. It's the only honest piece of paper around here."),("M_RI","Ca sent drôlement bon, ici ! ... Pourquoi est-ce que le fossoyeur me fait non de la tête ?¦Something smells good! ... Why is the gravedigger shaking his head at me?"),("M_ZE","\"Zéro\", c'était notre code pour \"sans intérêt\". Il va falloir que je corrige la fiche.¦Zero. That was our code for \"of no interest\". I'll correct that."),("M_PA","On avait caché un micro dans cette file. En onze ans, il n'a jamais entendu quelqu'un avancer.¦We had a microphone in this line. In eleven years it never heard anything move."),("M_NC","On ne les écoutait pas, eux. Vasseur disait qu'ils faussaient la moyenne, parce qu'ils ne meurent jamais.¦We never listened to them. Vasseur said they threw off the average: they never die."),("M_BK","Ces gens ont tout gardé et ils n'écoutent rien. Chez nous, c'était exactement l'inverse.¦They kept everything and listened to nothing. It's the opposite of us."), ("M_RL","Carmin lève la tête, il me regarde, et il se remet à écrire. Je sais enfin ce que ça fait, d'être un sujet.¦Carmin is writing. He looks up, looks at me, writes some more. So that's what it feels like."),("M_AV","Ils ne sont que trois ! A les entendre sur le canal, je croyais qu'ils étaient dix.¦There are three of them. On the channel I thought there were ten."),("M_EG","Une cabine où l'on parle, et personne pour répondre. On dirait mon ancien poste.¦A box, and nobody on the other end. That's my old job.") };
 static string Arrive(){ var sb=new StringBuilder("procedure iris_arrive begin\n   variable line := 0;\n   variable bit := 0;\n   if (party_member_obj(obj_pid(self_obj)) != self_obj) then return;\n   if (combat_is_initialized or (tile_distance_objs(self_obj, dude_obj) > 9)) then return;\n"); for(int i=0;i<Sights.Length;i++) sb.Append("   "+(i>0?"else ":"")+"if (cur_map_index == "+Dsl.Numbers[Sights[i].map]+") then begin\n      line := "+(120+i)+";\n      bit := "+(i<11?1<<(10+i):-(1<<(i-11)))+";\n   end\n"); return sb.Replace("end\n   else if","end else if").Append("   if (line == 0) then return;\n   if (bit < 0) then begin   // the maps that came later: the bits of 655 are all taken\n      if ((get_sfall_global_int(\"boirisvu\") bwand (0 - bit)) != 0) then return;\n      set_sfall_global(\"boirisvu\", get_sfall_global_int(\"boirisvu\") bwor (0 - bit));\n   end else begin\n      if ((global_var(655) bwand bit) != 0) then return;\n      set_global_var(655, global_var(655) bwor bit);\n   end\n   float_msg(self_obj, message_str(NAME, line), 0);\nend\n").ToString(); }
 static Talker closure;
 static void Voices(Dictionary<string,D> old){
  foreach(var who in Dsl.Load(old)) if(who.D.Name=="BOCLOT") closure=who; else if(Newest.Contains(who.D.Name)) last.Add(who); else if(Newest2.Contains(who.D.Name)) last2.Add(who); else if(Newest3.Contains(who.D.Name)) last3.Add(who); else if(Newest4.Contains(who.D.Name)) last4.Add(who); else if(Newest5.Contains(who.D.Name)) last5.Add(who); else if(Newest6.Contains(who.D.Name)) last6.Add(who); else if(Newest7.Contains(who.D.Name)) last7.Add(who); else if(Newer.Contains(who.D.Name)) later.Add(who); else Voice(who); }
 /// Talkers added after the first valley: their scripts come after all the others, so that saved games keep their numbers.
 static readonly string[] Newer={"BOPOTEA","BOINFIR","BOBRULE","BOMARCE"}; static readonly List<Talker> later=new List<Talker>();
 /// Characters written after the crowds of Late(): they are registered last of all, so that no script already in a saved game changes its number.
 static readonly string[] Newest={"BOSAS","BOEDMEE","BOOCTAV","BOANICE","BOLEONI","BOCLOVI","BOHECTO","BOHERMI","BOHONOR","BOURSUL","BOPLACI","BONARCI","BOGEDEO","BOYSOLD","BORECLA","BOINSTR","BORECRU"}; static readonly List<Talker> last=new List<Talker>(), last2=new List<Talker>(), last4=new List<Talker>(); static readonly string[] Newest4={"BOCASIM"}; static readonly string[] Newest5={"BOACCUE"}; static readonly List<Talker> last5=new List<Talker>(); static readonly string[] Newest6={"BODISQU"}; static readonly List<Talker> last6=new List<Talker>(); static readonly string[] Newest7={"BOVIOLE","BOLOLAA"}; static readonly List<Talker> last7=new List<Talker>();
 /// Talkers that came after the Relay: registered after its map script and its crowds, for good.
 /// Talkers that came after the door of the armoury (registered after it, for good).
 static readonly string[] Newest3={"BOHORAC","BOCLEME","BOTIBER","BOGASTO","BOGINET","BOMAIRE"}; static readonly List<Talker> last3=new List<Talker>();
 static readonly string[] Newest2={"BOONESI","BOLEONA","BOCARMI","BOROSAL","BOPERPE"};
 /// The bunker has fallen to the Roadcutters.
 static string Fall=>"("+Dsl.Sg("RELAIS")+" == 6 or "+Dsl.Sg("RELAIS")+" == 7 or "+Dsl.Sg("RELAIS")+" >= 10)";
 /// The men of the vault, at Harmony. Map variable 3: 2 they come and one of them speaks, 1 they fire, 3 they have gone home. "bocloti_" is the end of the minute they grant.
 static string Closure()=>@"
procedure bo_state begin
   if ((map_var(3) == 1) or (map_var(3) == 2)) then set_obj_visibility(self_obj, 0);
   else set_obj_visibility(self_obj, 1);
end
procedure map_enter_p_proc begin
   call bo_state;
end
procedure damage_p_proc begin
   if ((map_var(3) == 2) and (source_obj == dude_obj)) then set_map_var(3, 1);
end
procedure critter_p_proc begin
   if (combat_is_initialized) then return;
   if ((map_var(3) == 1) or (map_var(3) == 2)) then begin
      if (local_var(0) == 0) then begin
         set_local_var(0, 1);
         call bo_state;
      end
   end
   if (map_var(3) == 1) then begin
      if (local_var(0) == 1) then begin
         set_local_var(0, 2);
         float_msg(self_obj, message_str(NAME, 113 + (tile_num(self_obj) % 3)), 2);
      end
      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);
      else if (anim_busy(self_obj) == 0) then animate_move_obj_to_tile(self_obj, tile_num(dude_obj), 0);
   end
   else if (map_var(3) == 2) then begin
      if ({C} == 2) then begin
         set_sfall_global(""{K}"", 3);
         set_sfall_global(""bocloti_"", (game_time / 10) + 60);
      end
      else if ({C} == 3) then begin
         if ((game_time / 10) > get_sfall_global_int(""bocloti_"")) then set_map_var(3, 1);
      end
      else if ({C} == 0) then begin
         if (get_sfall_global_int(""bocloapp"") == 1) then return;   // l'un d'eux va parler ; c'est son accueil qui pose {K}
         if ((tile_distance_objs(self_obj, dude_obj) < 7) and obj_can_see_obj(self_obj, dude_obj)) then begin
            set_sfall_global(""bocloapp"", 1);
            dialogue_system_enter;
         end
         else if (anim_busy(self_obj) == 0) then animate_move_obj_to_tile(self_obj, tile_num(dude_obj), 0);
      end
   end
   else if ((map_var(3) == 3) and (local_var(0) != 3)) then begin
      set_local_var(0, 3);
      if ({C} != 9) then begin
         set_sfall_global(""{K}"", 9);
         gfade_out(400);
         call bo_state;
         gfade_in(400);
      end
      else call bo_state;
   end
end
".Replace("\r","").Replace("{C}",Dsl.Sg("CLOTUR")).Replace("{K}",Dsl.Key("CLOTUR"));
 /// People who once stood where their words made no sense: in a game already begun they go to their new place when the map is entered (old x, y; new x, y).
 static readonly Dictionary<string,(int e,int x,int y,int nx,int ny)[]> Moved=new Dictionary<string,(int,int,int,int,int)[]>{ ["BOMARCE"]=new[]{(0,92,71,117,112)}, ["BODOLOR"]=new[]{(0,97,99,100,106)}, ["BOLEONA"]=new[]{(0,106,111,101,116)}, ["BOFORTE"]=new[]{(1,119,95,117,92),(1,123,95,123,92),(1,92,98,97,92),(1,97,99,103,92),(2,96,98,97,92),(2,97,99,103,92),(2,111,97,117,92)}, ["BOGEDEO"]=new[]{(0,84,94,80,92)}, ["BOARMUR"]=new[]{(1,106,86,107,79)} };
 /// Which way they look when the map is entered: the faithful face the Box, Horace turns his back on it, Tibere carries his bowl to it (0 to 5, from the upper right, clockwise).
 static readonly Dictionary<string,int> Facing=new Dictionary<string,int>{ ["BOHORAC"]=2, ["BOTIBER"]=4 };
 /// The old moves first, then the post of today.
 public static string Before(string n)=>Moved.TryGetValue(n.ToUpperInvariant(),out var all)?string.Concat(all.Select(p=>"   if ((elevation(self_obj) == "+p.e+") and (tile_num(self_obj) == "+BuildingGeometry.Tile(p.x,p.y)+")) then move_to(self_obj, "+BuildingGeometry.Tile(p.nx,p.ny)+", "+p.e+");\n")):"";
 static string Moves(string n,string extra){ string go=""; if(Moved.TryGetValue(n,out var all)) go=string.Concat(all.Select(p=>"   if ((elevation(self_obj) == "+p.e+") and (tile_num(self_obj) == "+BuildingGeometry.Tile(p.x,p.y)+")) then move_to(self_obj, "+BuildingGeometry.Tile(p.nx,p.ny)+", "+p.e+");\n")); if(Facing.TryGetValue(n,out int f)) go+="   anim(self_obj, 1000, "+f+");\n"; if(go.Length==0) return extra; const string at="procedure map_enter_p_proc begin\n"; int i=extra.IndexOf(at); return i<0?extra+"\n"+at+go+"end\n":extra.Insert(i+at.Length,go); }
 static void Voice(Talker who){ { var d=who.D; string n=d.Name,extra="",shown=who.Shown.StartsWith("Console")||who.Shown.StartsWith("Interphone")||who.Shown.StartsWith("Ascenseur")?null:who.Shown; Func<string,string> change=null; string p9=Var(P9);
   switch(who.Kind){
    case "none": extra=Machine+(n=="BOASCEN"?Level(VaultBuild.Lift):n=="BOLIFT2"?Step(Level(Quarters.Lift)):n=="BOSAS"?"// Le terminal deverrouille et ouvre la grande porte.\nprocedure timed_event_p_proc begin\n   variable door;\n   if (fixed_param == 54) then begin\n      door := tile_contains_pid_obj("+H(103,97)+", 0, 33554605);\n      if (door != 0) then begin\n         obj_unlock(door);\n         obj_open(door);\n      end\n   end\nend\n":n=="BOINTER"?"// Le verrou ouvert, on descend aussi depuis l'interphone : la trappe peut manquer dans une vieille sauvegarde.\nprocedure timed_event_p_proc begin\n   if (fixed_param == 53) then load_map("+Dsl.Numbers["M_AB"]+", 0);\nend\n":""); break;
    case "goes": extra=n=="BOPOTEA"?Acts(6,"global_var(639) == 2 or global_var(639) == 3 or global_var(639) == 6","global_var(639) == 4","   if (global_var(639) < 2) then set_global_var(639, 5);\n",fights:false,onlyEnter:true)+Leave:Acts(6,n=="BOURSUL"?Dsl.Sg("URSULE")+" >= 2":n=="BONARCI"?Dsl.Sg("TOMBE")+" == 2":n=="BOBLAIS"?"global_var(653) == 3 or global_var(653) == 5":"global_var(648) == 3",null,onlyEnter:true)+Leave; break;
    case "slaver": extra=Acts(5,"global_var(651) >= 2",null,"   if (global_var(651) < 2) then set_global_var(651, 3);\n",onlyEnter:true)+Leave; break;
    case "fort": extra=n=="BOBRULE"?Acts(7,"global_var(638) == 4",Fall,onlyEnter:true):n=="BORECRU"?Acts(7,null,Fall,more:"   // A recruit trains: a punch or a kick at the air, now and then, while nobody fights.\n   if ((combat_is_initialized == 0) and (map_var(7) == 0) and (elevation(self_obj) == elevation(dude_obj)) and (anim_busy(self_obj) == 0)) then begin\n      if (random(1, 30) == 1) then begin\n         reg_anim_func(2, self_obj);\n         reg_anim_func(1, 1);\n         reg_anim_animate(self_obj, 16 + random(0, 1), -1);\n         reg_anim_func(3, 0);\n      end\n   end\n"):Acts(7,null,Fall); if(n=="BOARMUR"){ var g=d.G.Shop; foreach(var (pid,lo,hi) in new[]{(40,2,4),(48,1,2),(29,2,5),(30,2,5),(38,1,4),(39,1,3),(31,1,3),(95,1,3),(2,0,1),(9,0,1),(15,0,1),(17,0,1),(74,1,1),(25,1,3),(144,0,1)}) if(hi>0&&(Dry||T.Db.TryGet(pid,out _))) g.Goods.Add(new ShopGood{Pid=pid,Min=lo,Max=hi}); g.CapsMin=800; g.CapsMax=1800; g.Days=6; } break;
    case "town": extra=n=="BOCASIM"?Ropes("   if ("+Dsl.Sg("CORDES")+" < 2) then set_sfall_global(\""+Dsl.Key("CORDES")+"\", 3);\n"+Dsl.Follow("CORDES")):n=="BOCARMI"?Acts(6,null,null,"   if ("+Dsl.Sg("RELAIS")+" <= 1) then set_sfall_global(\""+Dsl.Key("RELAIS")+"\", 2);\n"+Dsl.Follow("RELAIS")):Defend; if(n=="BOSERAP"){ var g=d.G.Shop; foreach(var (pid,lo,hi) in new[]{(40,2,5),(48,1,3),(41,0,0),(101,1,3),(79,3,8),(284,3,6),(106,3,8),(124,1,4),(125,1,4),(53,1,2),(87,1,2),(47,1,1),(75,1,2),(49,1,2),(30,1,3),(29,1,3)}) if(hi>0) g.Goods.Add(new ShopGood{Pid=pid,Min=lo,Max=hi}); g.CapsMin=500; g.CapsMax=1200; g.Days=5; } break;
    case "clot": extra=Closure(); break;
    case "camp": extra=Defend; break;
    case "vault": extra=n=="BOAUGUS"?Acts(6,null,p9):n=="BOVASSE"?Acts(6,TAKEN+" or (map_var(11) == 1 and not "+DEAD+")",p9,"   if ("+ASSAULT+") then begin\n"+Won+"   end else begin\n      // Vasseur morte, c'est Brandt qu'un assaut devra abattre.\n      set_map_var(11, 1);\n      if ((global_var(685) <= 10) or (global_var(685) == 13) or (global_var(685) == 18)) then set_global_var(685, 16);\n   end\n"):Acts(6,TAKEN,p9,n=="BOBRAND"?"   // Brandt a pris la place de Vasseur : c'est lui qu'il fallait abattre.\n   if ("+ASSAULT+" and map_var(11) == 1) then begin\n"+Won+"   end else begin\n      // Variable 4 : Brandt est mort hors assaut (lue par la carte de l'abri).\n      set_map_var(4, 1);\n      if (global_var(685) == 11) then set_global_var(685, 12);   // plus de chef : le programme s'arrete\n   end\n":""); break;
    case "bos": extra=n=="BOPATRO"?Acts(7,Patrol,null,onlyEnter:true):(n=="BOPALAD"?Find:"")+Acts(7,Squad,null,n=="BOPALAD"?"   if (global_var(672) < 3 and global_var(658) != 2) then set_global_var(672, 6);\n":"","   if ("+Fall+" and (cur_map_index == "+Dsl.Numbers["M_BK"]+") and (elevation(self_obj) != elevation(dude_obj))) then call bo_state;\n"+(n=="BOPALAD"?Var(Storm):""),fights:n=="BOPALAD",onlyEnter:true)+(n=="BOPALAD"?Var(Orders):""); if(n=="BOPALAD") extra=Jailed(extra,99,87); break;
    case "iris": { int l=d.G.LocalVarCount(); d.G.Kept.Clear(); extra=Grow().Replace("{L}",l.ToString())+"// Le moteur ne montre l'icone \"pousser\" que pour un personnage qui a cette procedure ; il fait le deplacement lui-meme.\nprocedure push_p_proc begin\nend\n"+Arrive()+"// Morte pour de bon : ni sa belle fin, ni le balai de Firmin.\nprocedure iris_dead begin\n   set_global_var(688, 7);\n   if (global_var(661) >= 5) then set_global_var(661, 7);\n   else if (global_var(661) > 0) then set_global_var(661, 8);\nend\nprocedure destroy_p_proc begin\n   if (global_var(688) == 3) then call iris_dead;\n   else if ((global_var(688) == 1) or (global_var(688) == 2)) then set_global_var(688, 4);\nend\nprocedure map_enter_p_proc begin\n   call iris_grow;\n   // Elle a rendu son casque : on ne la revoit plus.\n   if ((global_var(688) == 6) and (party_member_obj(obj_pid(self_obj)) != self_obj)) then set_obj_visibility(self_obj, 1);\nend\n"; irisLocal=l; change=s=>{ s=s.Replace("procedure start;","procedure start;\r\nprocedure iris_grow;\r\nprocedure iris_arrive;\r\nprocedure iris_dead;\r\nvariable iris_steps := -1;"); int go=s.IndexOf("fight_after := 0;\r\n   if ("); int second=s.IndexOf("end else if ((local_var(4) < 0))",go); if(go<0||second<0) throw new Exception("iris talk proc"); const string calm="(global_var(685) != 19) and (global_var(685) != 14) and ((global_var(658) != 2) or (global_var(672) >= 3)) and "; s=s.Insert(second+13,calm).Insert(go+25,calm); string at="procedure critter_p_proc begin\r\n"; int i=s.IndexOf(at); if(i<0) throw new Exception("iris critter proc"); return s.Insert(i+at.Length,"   call iris_grow;\r\n   call iris_arrive;\r\n   // Restee dans l'abri, elle ne survit pas au Protocole 9.\r\n   if (("+ASSAULT+" or global_var(685) == 19 or global_var(685) == 14) and (party_member_obj(obj_pid(self_obj)) == self_obj) and (combat_is_initialized == 0) and (cur_map_index == "+Dsl.Numbers["M_AB"]+") and (tile_distance_objs(self_obj, dude_obj) < 12)) then dialogue_system_enter;\r\n   // Partie pour de bon : elle ne prend plus parti, et elle s'en va des qu'on a le dos tourne.\r\n   if ((global_var(688) == 6) and (party_member_obj(obj_pid(self_obj)) != self_obj)) then begin\r\n      if (has_trait(1, self_obj, 6) != 0) then critter_add_trait(self_obj, 1, 6, 0);\r\n      if (tile_distance_objs(self_obj, dude_obj) > 9) then set_obj_visibility(self_obj, 1);\r\n   end\r\n   if ("+p9+" and (global_var(688) != 6) and (party_member_obj(obj_pid(self_obj)) != self_obj) and (not "+DEAD+")) then begin\r\n      // kill_critter n'appelle pas destroy_p_proc.\r\n      if (global_var(688) == 3) then call iris_dead;\r\n      kill_critter(self_obj, 49);\r\n   end\r\n"); }; break; }
    default: throw new Exception(who.Kind); }
   // The guard at the great door speaks first, once, as soon as he sees the player.
   if(n=="BOACCUE"){ const string at="procedure critter_p_proc begin\n"; int i=extra.IndexOf(at); if(i<0) throw new Exception("welcome critter proc"); extra=extra.Insert(i+at.Length,"   if (("+Dsl.Sg("ACCUEI")+" == 0) and (global_var(685) < 12) and (global_var(658) != 2) and (global_var(672) != 3) and (global_var(672) != 8) and (combat_is_initialized == 0) and (elevation(self_obj) == elevation(dude_obj)) and (tile_distance_objs(self_obj, dude_obj) < 8)) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then begin\n         set_sfall_global(\""+Dsl.Key("ACCUEI")+"\", 1);\n         dialogue_system_enter;\n      end\n   end\n"); }
   notes[n]=new Dictionary<int,string>{{110,who.Look}}; if(n=="BOCLOT"){ notes[n][113]=d.G==null?"":"Protocole 9 ! Je suis désolé, c'est purement administratif.¦Protocol 9! Sorry, it's just paperwork."; notes[n][114]="Restez calme, vous ne sentirez rien. C'est écrit dans la notice.¦Stay calm, you won't smell a thing. We have it in writing."; notes[n][115]="Quel est votre nom ? C'est pour la liste.¦Your name? It's for the list."; } if(who.Kind=="iris") for(int i=0;i<Sights.Length;i++) notes[n][120+i]=Sights[i].words; if(who.Kind=="iris") notes[n][111]="Iris prend de l'assurance. D'après elle, c'est ce qu'on appelle la courbe d'apprentissage.¦Iris is gaining confidence. She says it's the learning curve."; if(n=="BOVASSE"||n=="BOBRAND") notes[n][112]="Tous les téléscripteurs s'arrêtent en même temps : l'Abri 47 vient de changer de propriétaire.¦All the teleprinters stop at once. Vault 47 is under new management."; if(who.Look.Length==0) throw new Exception("no look "+n);
   extra=Moves(n,extra);
   Talk(d,shown,extra+Looks(110),change); } }
 static int irisLocal=-1; static readonly Dictionary<string,Dictionary<int,string>> notes=new Dictionary<string,Dictionary<int,string>>();
 /// Where the Brotherhood is: beside the town until its quest ends, then in the vault or digging at Bonne-Entente.
const string Flat="(elevation(self_obj) == 1 and tile_num(self_obj) < 18700)";   // the rooms of site 6
 // A prisoner of site 6 is known by his empty hands, not by his place: Fabien moves people in SHELTER. Taken, he is put back in the flat.
 const string Cell="(elevation(self_obj) == 1 and critter_inven_obj(self_obj, 1) == 0 and critter_inven_obj(self_obj, 2) == 0)";
 static string Jailed(string acts,int x,int y)=>acts.Replace("procedure bo_state begin\n","procedure bo_state begin\n   if (cur_map_index == "+Dsl.Numbers["M_AB"]+" and global_var(672) == 9 and "+Cell+" and tile_num(self_obj) >= 18700) then critter_attempt_placement(self_obj, "+Town.H(x,y)+", 1);\n");
 /// The vault falls when its overseer does.
 const string Won="      set_global_var(672, 8);\n      set_map_var(6, 0);   // l'abri est tombe : ceux qui restent ne se battent plus\n      if (global_var(685) != 14) then set_global_var(685, 19);\n      display_msg(message_str(NAME, 112));\n";
 /// During the assault the paladins fire at every blue suit they see. They are on the side of the player.
 const string Storm="   if ("+ASSAULT+" and cur_map_index == {AB} and map_var(7) == 0) then begin\n      if (has_trait(1, self_obj, 6) != 0) then critter_add_trait(self_obj, 1, 6, 0);\n      // Iris, si elle est la, dit d'abord ce qu'elle en pense.\n      if ((combat_is_initialized == 0) and (elevation(self_obj) == elevation(dude_obj)) and (random(1, 12) == 1) and (party_member_obj({IRIS}) == 0)) then call bo_storm;\n   end\n";
 const string Find="procedure bo_storm begin\n   variable list;\n   variable n;\n   variable who;\n   list := list_as_array(0);\n   n := 0;\n   while (n < len_array(list)) do begin\n      who := get_array(list, n);\n      if ((has_trait(1, who, 6) == 232) and (elevation(who) == elevation(self_obj)) and ((critter_state(who) bwand 1) == 0) and (has_trait(1, who, 666) != 0) and (tile_distance_objs(self_obj, who) < 25)) then begin\n         if (obj_can_see_obj(self_obj, who)) then begin\n            attack_complex(who, 0, 1, 0, 0, 30000, 0, 0);\n            n := len_array(list);\n         end\n      end\n      n := n + 1;\n   end\nend\n";
/// What the paladin orders at the end of a talk: 50 the assault, 51 the squad is gone.
 const string Orders="procedure timed_event_p_proc begin\n   variable list;\n   variable n;\n   variable who;\n   if (fixed_param == 50) then begin\n      load_map({AB}, 0);\n   end else if (fixed_param == 51) then begin\n      gfade_out(400);\n      list := list_as_array(0);\n      n := 0;\n      while (n < len_array(list)) do begin\n         who := get_array(list, n);\n         if ((has_trait(1, who, 6) == 233) and (elevation(who) == elevation(self_obj))) then set_obj_visibility(who, 1);\n         n := n + 1;\n      end\n      gfade_in(400);\n   end\nend\n";
/// Leaves for good, after a black screen.
 const string Leave="procedure timed_event_p_proc begin\n   if (fixed_param == 52) then begin\n      gfade_out(400);\n      set_obj_visibility(self_obj, 1);\n      gfade_in(400);\n   end\nend\n";
 /// Durance and his scribe were out on patrol when the bunker ate the sick brahmin: they are the two survivors, at the forward post.
 static string Squad{ get{ string a="(cur_map_index == "+Dsl.Numbers["M_BK"]+" and global_var(658) != 2",c=Camp; if(!c.Contains(a)) throw new Exception("squad"); const string rest=" and (global_var(672) < 3 or global_var(672) == 5 or global_var(672) == 6 or global_var(672) == 10))"; if(!c.Contains(a+rest)) throw new Exception("squad"); return c.Replace(a+rest,"((cur_map_index == "+Dsl.Numbers["M_AV"]+" and "+Fall+" and global_var(658) != 2 and (global_var(672) < 3 or global_var(672) == 5 or global_var(672) == 6 or global_var(672) == 10)) or (cur_map_index == "+Dsl.Numbers["M_BK"]+" and (not "+Fall+") and global_var(658) != 2"+rest+")"); } }
 static string Survivors(){ var sb=new StringBuilder("   if ("+Fall+" and (get_sfall_global_int(\"bosurviv\") == 0) and (get_sfall_global_int(\"bopalsid\") > 0)) then begin\n      set_sfall_global(\"bosurviv\", 1);\n");
  sb.Append("      if ((global_var(658) != 2) and (global_var(672) < 3 or global_var(672) == 5 or global_var(672) == 10)) then begin\n         bo_foe := create_object_sid("+(1<<24|189)+", "+BuildingGeometry.Tile(108,98)+", 0, get_sfall_global_int(\"bopalsid\"));\n         if (bo_foe != 0) then begin\n            bo_it := create_object_sid(15, 0, 0, -1);\n            add_obj_to_inven(bo_foe, bo_it);\n            wield_obj_critter(bo_foe, bo_it);\n            critter_add_trait(bo_foe, 1, 6, 233);\n            anim(bo_foe, 1000, 2);\n         end\n         bo_foe := create_object_sid("+(1<<24|176)+", "+BuildingGeometry.Tile(111,99)+", 0, get_sfall_global_int(\"boscbsid\"));\n         if (bo_foe != 0) then critter_add_trait(bo_foe, 1, 6, 233);\n      end\n   end\n"); return sb.ToString(); }
 static string Camp=>"not ((cur_map_index == "+Dsl.Numbers["M_BK"]+" and global_var(658) != 2 and (global_var(672) < 3 or global_var(672) == 5 or global_var(672) == 6 or global_var(672) == 10)) or (cur_map_index == "+Dsl.Numbers["M_AB"]+" and (((global_var(672) == 9) and "+Cell+") or (("+TAKEN+" or ("+ASSAULT+")) and not "+Cell+"))) or (cur_map_index == "+Dsl.Numbers["M_BE"]+" and global_var(672) == 4))";

 /// The patrol in Last Bolt: from the day the hatch is found until the Brotherhood has what it wants.
 const string Patrol="global_var(684) < 1 or global_var(658) == 2 or (global_var(672) >= 3 and global_var(672) != 6)";
 /// Someone who only says a line above the head: the first group whose condition holds speaks.
 static void Crowd(string name,string about,string shown,string look,string angry,int hostile,string acts,params (string when,string[] lines)[] groups){ acts=Moves(name,acts); var texts=new List<string>{angry}; var sb=new StringBuilder(); 
  foreach(var g in groups){ int a=100+texts.Count; texts.AddRange(g.lines); int b=100+texts.Count-1; sb.Append(sb.Length>0?"   else ":"   "); if(g.when!=null) sb.Append("if ("+g.when+") then "); sb.Append("line := random("+a+", "+b+");\n"); }
  int at=100+texts.Count; texts.Add(look);
  Raw(name,about,1,shown,"\nprocedure start;\nprocedure talk_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   variable line;\n"+sb+"   if (map_var("+hostile+") == 1) then line := 100;\n   float_msg(self_obj, message_str(NAME, line), 0);\nend\n\n"+acts+Looks(at),texts.ToArray()); }
 static string[] L(params string[] s)=>s;
 static void Crowds(){ string p9=Var(P9);
  Crowd("BORESID","Residents de l'abri","Locataire de l'abri¦Vault resident","Quelqu'un en combinaison bleue, avec l'air de sortir d'une réunion et d'aller à la suivante.¦A Vault resident, in a blue suit, looking like someone late for a meeting.","Appelez la sécurité ! Et apportez-moi le formulaire !¦Security! Somebody! A form!",6,Acts(6,TAKEN+" or (global_var(672) == 9 and "+Flat+" and (tile_num(self_obj) % 200) >= 93 and (tile_num(self_obj) % 200) <= 106)",p9),
   ("global_var(685) == 18",L("Depuis qu'on n'entend plus rien dans les casques, ma femme me parle. J'avais oublié sa voix.¦We can't hear a thing. My wife spoke to me yesterday. I'd forgotten her voice.","Comme on n'entend plus rien, j'ai inventé le rapport de ce matin. J'y ai mis un mariage, et ça m'a fait du bien.¦I made up this morning's report. I put in a wedding. It did me good.")),
   ("global_var(672) == 9 and random(1, 2) == 1",L("Au site 6, ça fait neuf jours qu'ils obéissent sans poser une question. Vasseur a ouvert une bouteille.¦Site 6, day nine: still no questions. Vasseur opened a bottle.","Au niveau 2, les paladins chantent en comptant. On a dû déménager notre chorale.¦They sing while they count, down on level 2. We had to move the choir.")),
   ("global_var(685) < 10 and elevation(self_obj) == 1 and (tile_num(self_obj) < 18700 or tile_num(self_obj) > 23400) and random(1, 3) < 3",L("Vous auriez pu frapper avant d'entrer ! Enfin, chez nous, personne ne frappe, on sait déjà qui arrive.¦You could have knocked. Then again, nobody knocks here. We already know.","Vous êtes chez moi, ici. J'ai seize mètres carrés, dont neuf sont occupés par le règlement.¦This is my home. A hundred and seventy square feet, a hundred of them regulations.","J'avais demandé une fenêtre, alors on m'a peint un ciel. Il est gris, parce que c'est Paulin qui a fourni la peinture.¦I asked for a window. They painted me a sky. It's gray: Paulin supplied the paint.","Mon voisin ronfle toutes les nuits. J'ai gardé les chiffres, si ça vous intéresse.¦My neighbor snores. I've got the figures, if you're interested.","Ma douche est en panne depuis 2219, mais on m'a promis que quelqu'un allait passer.¦My shower's been out of order since 2219. I'm hopeful.")),
   ("global_var(685) < 10 and elevation(self_obj) == 2 and random(1, 3) == 1",L("Mon travail, c'est de surveiller l'écran qui surveille l'autre écran.¦I watch the screen that watches the screen.","Ne touchez à rien ! Moi, en vingt ans, je n'ai jamais touché à rien, et c'est comme ça que je suis devenu chef.¦Don't touch anything. In twenty years I haven't touched a thing. That's how you make supervisor.","Ce bouton-là ? Plus personne ne sait à quoi il sert, alors on le remplace tous les ans, par prudence.¦That button? Nobody remembers. We replace it every year.")),
   ("global_var(685) == 10",L("Finalement, rien n'a changé. Vous n'imaginez pas comme je suis soulagé.¦Nothing has changed. What a relief.","Vous qui montez au village, vous savez ce que Gus a rêvé, cette nuit ? On a eu une coupure juste au meilleur moment.¦You go up to the village, don't you? What did Gus dream about last night? We lost the signal.","C'est vous, <le nouvel^la nouvelle> agent<^e> ? L'ancien était plus gros.¦Are you the new agent? The old one was fatter.")),
   ("global_var(685) == 11",L("Depuis que Brandt dirige l'abri, l'eau chaude est en option.¦Brandt made hot water optional.","On nous paie en actions, maintenant. Des actions de quoi, personne n'a osé le demander.¦They pay us in shares. Shares of what? Nobody dared ask.","Avant, j'étais employé ici. Maintenant, je suis client.¦I've been promoted to customer.")),
   ("global_var(685) == 12 or global_var(685) == 16",L("Mais qu'est-ce qu'on va faire, le lundi, si on n'étudie plus personne ?¦What do you do on Mondays when you're not studying anyone?","J'ai ouvert la porte, j'ai vu le ciel, et j'ai refermé la porte.¦I opened the door. I saw the sky. I closed it again.","J'ai vingt ans d'expérience en boutons. Vous n'embaucheriez pas, par hasard ?¦I have twenty years' experience with buttons. Are you hiring?")),
   ("global_var(685) == 17",L("J'ai parlé dans le micro, et un homme de Vis-à-Vis m'a répondu ! J'ai cherché le formulaire, mais il n'y en a pas pour ça.¦A fellow from Loggerheads answered me. I looked for the form. There isn't one for that.","Quand on a tout diffusé, je me suis entendu parler au fond de leur puits. J'ai une voix affreuse.¦We heard ourselves in their well. I've got a dreadful voice.")),
   ("global_var(689) == 3 and random(1, 3) == 1",L("J'ai trouvé une alliance dans ma part d'iguane. Paulin dit que c'est la fève.¦I found a wedding ring in my iguana. Paulin says it means I'm king for the day.","Après cent soixante ans de gris, le dîner avait enfin du goût. Ma femme en a pleuré. Elle a dit que ça lui rappelait mon oncle.¦A hundred and sixty years of gray, and tonight it had a taste. My wife cried. She said: it reminds me of my uncle.")),
   ("global_var(685) == 13",L("Un de nos sujets m'a demandé comment j'allais. J'ai dû m'asseoir un moment.¦A subject asked me how I was. I had to sit down.","On a fait remplir le questionnaire à une brahmine. Les deux têtes n'étaient pas d'accord, alors on a fait la moyenne.¦We gave the questionnaire to the brahmin. The two heads handed in two forms. We took the average.","Il suffisait donc de payer les gens ? Si on l'avait su plus tôt, on aurait économisé une fortune en rats.¦Paying people... If we'd known sooner, we'd have saved a lot on rats.")),
   ("global_var(672) >= 1 and global_var(672) < 3 and random(1, 3) == 1",L("On capte des chants militaires sur le canal six. Je n'ai jamais rien entendu d'aussi faux.¦We're picking up military songs on channel six. Very off-key.","Il paraît que des chevaliers nous cherchent, là-haut. J'ai repassé ma combinaison, au cas où.¦They say knights are looking for us. I've ironed my suit.")),
   ("global_var(637) == 4 and random(1, 3) == 1",L("Edmée et Octave ont déjeuné à la même table. Le comité a ouvert une enquête.¦Edmée and Octave are having lunch together. The Committee has opened an inquiry.")),
   ("global_var(637) == 6 and random(1, 3) == 1",L("Il paraît que les gens du labo ont obtenu un résultat. Tout le monde les évite, c'est peut-être contagieux.¦I hear level two got a result. Everybody's avoiding them: it might be catching.")),
   ("("+Dsl.Sg("SEPT")+" == 4 and random(1, 2) == 1)",L("Il y a un monsieur qui nous parle, dans le casque. Il nous a dit de prendre notre temps, alors j'ai pris une chaise.¦There's a man talking to us in the headset. He says to take our time. I took a chair.","La voix a dit qu'elle allait revenir. Je ne sais pas qui c'est, mais je l'attends.¦He said: I'll be right back. I don't know who he is. I'm waiting for him.")),
   (Dsl.Sg("RECLAM")+" == 2 and random(1, 3) == 1",L("Toutes nos réclamations sont traitées, donc il n'y a plus de problème. Alors pourquoi est-ce que c'est encore gris ?¦Everything's processed. No more problems. So why is it still gray?")),
   (Dsl.Sg("RECLAM")+" == 3 and random(1, 3) == 1",L("Il fait chaud, et ça sent le papier brûlé. Ma grand-mère s'était plainte du froid en 2190, elle a fini par gagner.¦It's warm. Smells of paper. My grandmother complained about the cold: she won in the end.")),
   (null,L("J'ai perdu une chaussure la semaine dernière, et je n'ose pas demander si c'est une expérience.¦I lost a shoe last week. I don't dare ask if it's an experiment.","Il paraît que dehors, le plafond est très haut.¦They say the ceiling is very high out there.","J'ai voté pour le programme, comme tout le monde. C'était le jour des frites.¦I voted in favor. Like everyone. It was french fry day.","C'est vous, l'étrang<er^ère> ? Ma femme a parié sur vous. Enfin, contre vous.¦You're the outsider? My wife bet on you. Against you, I mean.","Nous ne faisons de mal à personne, vous savez. Nous nous contentons de prendre des notes.¦We don't hurt anyone. We take notes.","Le gris est excellent, aujourd'hui. On dirait presque du beige.¦The gray is excellent today. There's a hint of beige.","Chut, c'est l'heure du village ! Hier soir, Gus a parlé en dormant, tout le monde veut connaître la suite.¦Shh! The village is on. Gus talked in his sleep last night.")));
  Crowd("BOSECUR","Gardes de l'abri","Garde de l'abri¦Vault guard","Un garde de l'abri, qui porte une armure par-dessus sa combinaison. L'armure est comme neuve : elle n'a jamais servi, et lui non plus.¦A Vault guard, armor over the jumpsuit. The armor is brand new, like the courage: never used.","C'est une attaque ! Protocole 4 ! ... C'est lequel, déjà, le 4 ?¦Protocol 4! Which one's 4 again?",6,Acts(6,null,p9+" or ("+TAKEN+" and global_var(658) != 2)").Replace("procedure map_enter_p_proc begin\n   call bo_state;\nend\n","procedure map_enter_p_proc begin\n   call bo_state;\n   // L'abri est pris : a la visite suivante, il ne reste plus un garde debout.\n   if ("+TAKEN+" and (not "+DEAD+")) then kill_critter(self_obj, 48 + (tile_num(self_obj) % 2));\nend\n"),
   ("global_var(685) == 11",L("Vive le dirigeant Brandt ! C'était écrit sur la fiche qu'on m'a donnée.¦Long live Overseer Brandt! It said so on the card.","Je suis chef de la sécurité, maintenant. On l'est tous : distribuer des titres, ça coûte moins cher que de nous nourrir.¦I'm head of security now. We all are. It's cheaper than feeding us.")),
   ("global_var(685) >= 12",L("Personne ne m'a dit d'arrêter de monter la garde. Personne ne m'a dit de continuer non plus.¦Nobody told me to stop. Nobody told me to go on, either.","Je garde la porte par habitude. Je crois qu'elle aussi, elle reste fermée par habitude.¦I guard the door out of habit. So does the door, I think.")),
   ("global_var(672) >= 1 and global_var(672) < 3 and random(1, 2) == 1",L("Des super-armures, là-haut ? C'est curieux, je sens venir une migraine.¦Power armor? Up there? I've got a migraine, all of a sudden.","Eux, ils ont des super-armures. Moi, j'ai toujours été très bon à la course.¦They may have power armor, but I'm an excellent runner.")),
   (null,L("Circulez, il n'y a rien à voir. Enfin, vous pouvez rester, si vous voulez.¦Move along. I mean, if you like.","A nous deux, on a un sifflet et un pistolet. Le sifflet marche très bien.¦We've got a whistle and a pistol. The whistle works.","On m'a dit de garder la porte, mais on ne m'a jamais dit contre qui.¦I guard the door. Against whom, it doesn't say.","On n'accepte pas les goules, ici. Le plus gênant, c'est qu'elles ont toutes un ticket.¦No ghouls allowed. They do have tickets, though. It's awkward.","Le dernier intrus que j'ai arrêté était un rat. Il avait un badge.¦The last intruder was a rat. It had a badge.")));
  Crowd("BOPALA2","Paladins de la Confrerie","Paladin¦Paladin","Un paladin de la Confrérie de l'Acier en super-armure. Il doit peser trois cents kilos, dont quatre-vingts de certitudes.¦A Brotherhood of Steel paladin in power armor. At least six hundred pounds, two hundred of them certainty.","Pour la Confrérie ! Et pour le Manuel !¦For the Brotherhood! And for the Manual!",7,Find+Jailed(Acts(7,Camp,Fall+" and cur_map_index == "+Dsl.Numbers["M_BK"],"",Var(Storm),onlyEnter:true),103,84),
   ("global_var(658) == 2 and global_var(672) < 3",L("Suivez le civil ! D'après le Manuel, ce sont les civils qui passent devant !¦Follow the civilian! The Manual says civilians go first!","Au nom de la paix, tirez !¦In the name of peace, open fire!","Attention aux machines ! Ne tirez que sur les gens !¦Don't hit the machines! Only the people!")),
   ("global_var(672) == 8",L("J'ai fouillé tout l'étage pour trouver leurs armes. Ils n'avaient qu'un sifflet.¦I searched for their weapons. I found a whistle.","Ils avaient des frites, ici ! De vraies FRITES ! On aurait peut-être dû discuter avant de tirer.¦They had french fries here. FRENCH FRIES. Maybe we should have talked first.","La zone est sécurisée. J'ai marché dans quelqu'un.¦Area secured. I stepped in somebody.")),
   ("global_var(672) == 9",L("Aujourd'hui, l'ordre est de marcher en rond. Voilà enfin un commandement qui sait où il va.¦Order of the day: walk in circles. At last, a command that knows where it's going.","La porte de l'appartement ferme de l'extérieur. On m'a dit que c'était à cause des courants d'air.¦The door locks from the outside. It's to keep the drafts out.","Hier, on a compté tous les rivets, et ils nous ont dit de recommencer. C'est bien la preuve que c'est important.¦Yesterday we counted the rivets. They told us to start over. That proves it's important.")),
   ("global_var(672) == 3",L("La zone est sécurisée. Plus personne n'apprendra quoi que ce soit ici.¦Area secured. Nobody will ever learn anything here again.","On a tout mis sous clé. Et ensuite, on a mis la clé sous clé.¦Everything's locked up. So is the key.","Un vieux meuble m'a demandé l'heure, tout à l'heure. Je ne me suis pas arrêté.¦An old piece of furniture asked me the time.")),
   ("global_var(672) == 4",L("Creusez plus profond ! Ils sont malins, ils ont dû s'enterrer !¦Dig deeper! They're clever.","J'ai trouvé une cuillère ! Appelez le scribe !¦I found a spoon! Call the scribe!","Un abri sans porte, sans murs et sans plafond. Pour se cacher, c'est du grand art.¦A Vault with no door, no walls and no ceiling. True mastery.")),
   ("global_var(672) == 5",L("Quatre mille casques légers ! On va pouvoir équiper toute la Confrérie.¦Light helmets... We'll be able to equip the entire Brotherhood.","La mission est terminée, on rentre. Ma mère va être fière de moi.¦We're going home. My mother will be so proud.")),
   (null,L("Civil, éloignez-vous immédiatement de ce grille-pain.¦Civilian, step away from the toaster.","Nous ne réquisitionnons rien du tout. Nous mettons vos affaires à l'abri, définitivement.¦We don't requisition anything. We protect it permanently.","Acier Un à Acier Deux : est-ce que tu as pensé à prendre de l'eau ?¦Steel One to Steel Two: I'm thirsty.","Le Manuel m'interdit de vous répondre. Je vous le dis parce que vous avez l'air gentil<^le>.¦The Manual forbids me to answer you. I'm only telling you because it's you.","N'ayez pas peur, le canon est seulement décoratif. Ah non, attendez, pas celui-ci.¦Don't be afraid, the gun is decorative. No. Wait. Not this one.","Il fait cinquante degrés dans cette armure. Heureusement, l'honneur tient chaud. Enfin, non, justement.¦It's a hundred and twenty degrees in here. Honor keeps you warm.")));
  Crowd("BOREFUG","Refugies de l'abri","Ex-locataire de l'abri¦Vault refugee","Quelqu'un de l'abri, qui regarde le ciel comme on regarde une facture.¦A Vault dweller, looking at the sky the way people look at a bill.","Où est la sécurité ? C'est vous, la sécurité ?¦Where's security? Are you security?",6,Acts(6,"not (global_var(685) == 12 or global_var(685) == 15 or global_var(685) == 16)",null,fights:false),
   ("global_var(689) == 3 and random(1, 3) == 1",L("Au bout de la rue, il y a une dame qui fait exactement le même iguane que le chef Paulin. J'en ai pleuré.¦At the end of the street there's a lady who makes iguana exactly like Chef Paulin's. I cried.")), (null,L("Il fait combien, dehors ? Ah, c'est vrai, c'est ici, dehors.¦What's the temperature outside? Oh. This IS outside.","J'ai demandé à voir le menu, et on m'a donné une pelle.¦I asked for the menu. They gave me a shovel.","Basile nous loue des lits à l'heure. J'essaie de dormir très vite.¦Basile rents us beds. By the hour. I slept very fast.","Le monsieur de la boutique m'a vendu l'ombre de son toit. Je crois que je me suis fait avoir.¦The man at the shop sold me the shade of his roof.","Qui a laissé la lumière allumée, là-haut ?¦Who left the light on up there?","Je connais tous les secrets de ce village, on les a écoutés pendant des années. Bonjour, Gus !¦This village... I know all their secrets. Hello, Gus!")));
  Crowd("BOPAIR","Habitants du cote pair","Paire¦Even","Une habitante du côté pair. Elle porte deux foulards, par principe.¦A woman from the Even side. She wears two scarves, on principle.","Les Impairs attaquent ! Ou alors c'est quelqu'un d'autre !¦The Odds are attacking! Or somebody else!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("J'ai retrouvé ma soeur, d'en face. On a dit du mal de Providence tout l'après-midi, c'était merveilleux.¦I saw my sister again. We said nasty things about Providence all afternoon. It was wonderful.","A bas Providence ! ... Au fait, quelqu'un sait par où c'est ?¦Down with Providence! ... Which way is it, exactly?")),
   ("global_var(685) == 17",L("Les premières lettres venaient d'un abri, on s'est bien fait avoir ! Enfin, on détestait déjà les Impairs avant.¦The letters came from a Vault! We've been fooled! ... Mind you, we already hated the Odds before.","Il y avait quarante-trois personnes qui nous écoutaient, et pas une seule n'a écrit pour dire bravo.¦Forty-three people were listening to us, and not one of them wrote to say well done.")),
   ("global_var(667) == 4",L("Quelqu'un m'a demandé ma maison, alors je la lui ai donnée. Il fait très beau, dehors.¦I gave away my house. Somebody asked for it. It's lovely outside.","On m'a frappée, ce matin, mais c'était fait très amicalement.¦Somebody hit me this morning. It was very friendly.")),
   ("(global_var(685) == 12 or global_var(685) == 14 or global_var(685) == 15 or global_var(685) == 16 or global_var(685) == 19) and random(1, 3) == 1",L("Depuis que l'abri a fermé, on écrit nos lettres de menaces nous-mêmes. C'est beaucoup plus personnel.¦The Vault closed. We write our own threats now. It's more personal.")),
   ("global_var(664) == 3 or global_var(664) == 6",L("On nous a volé nos poules ! C'est signé, ce sont les Impairs !¦They took our chickens! It's obvious who did it: the Odds!","Ils ont tout pris, et en plus ils ont laissé un reçu. Quel mépris !¦They left a receipt. A receipt! What contempt.")),
   ("global_var(669) == 4",L("Une caisse est tombée du ciel, pile au milieu de la route. On a droit à la moitié paire.¦A crate landed right in the middle. We're entitled to the even half.")),
   ("global_var(634) == 3 and random(1, 3) == 1",L("Trois frères impairs ont traversé la route pour nous rejoindre, avec quatre bottes ! On leur a donné la maison vide.¦Three brothers crossed the road. With four boots! We gave them the empty house.")),
   (Dsl.Sg("MILLE")+" == 4 and random(1, 3) == 1",L("Quelqu'un a bu le seau, tout entier. On a dû faire une réunion avec ceux d'en face. Par-dessus la clôture, mais quand même.¦Somebody drank the bucket. The whole bucket. We held a meeting with the ones across the way. Over the fence, but still.")),
   (null,L("On n'a rien contre les goules. On a juste mis une clôture.¦Ghouls? We've got nothing against them. We've got a fence against them.","Les goules et les Impairs, c'est la même chose, sauf que chez les goules, ça se voit.¦Ghouls and Odds, same thing. Except with ghouls you can tell.","2, 4, 6, 8 : il n'y a que des gens bien, de ce côté-ci.¦2, 4, 6, 8. Who do we appreciate? Us.","Un Impair m'a souri, hier. J'ai porté plainte.¦An Odd smiled at me. I filed a complaint.","Ma soeur habite en face. Ca fait six ans que je ne lui parle plus, et elle ne me répond pas non plus.¦My sister lives across the road. We're not speaking. Neither is she.","Chut, ils nous écoutent. Je les entends qui nous écoutent.¦Shh, they're listening to us. I can hear them listening.")));
  Crowd("BOIMPA","Habitants du cote impair","Impair¦Odd","Un habitant du côté impair. Il lui manque un bouton, et il l'a fait exprès.¦A man from the Odd side. He's missing a button. It's deliberate.","Les Pairs attaquent ! Et ils viennent par deux !¦The Evens are attacking! In pairs!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("Finalement, les Pairs sont des gens comme nous. Ils sont juste deux fois plus nombreux.¦Turns out the Evens are people just like us. In duplicate.","On s'est réconciliés, mais on a gardé la clôture. Sinon, on ne saurait plus où se donner rendez-vous.¦We kept the fence. Otherwise we wouldn't know where to meet.")),
   ("global_var(685) == 17",L("Il paraît que c'est un abri qui nous montait les uns contre les autres. Et les Pairs l'ont cru, quels naïfs !¦They say it was the Vault turning us against each other. The Evens believed it! How naive.")),
   ("global_var(667) == 4",L("Le 11 ? Je crois que c'était ma maison, oui. Prenez-la, si ça peut vous faire plaisir.¦Number 11? That was me, I think. Take it, if it makes you happy.","Un monsieur avec des dents en or m'a proposé une promenade. J'y vais demain, il a l'air charmant.¦A gentleman with gold teeth offered to take me for a ride. I'm going tomorrow.")),
   ("(global_var(685) == 12 or global_var(685) == 14 or global_var(685) == 15 or global_var(685) == 16 or global_var(685) == 19) and random(1, 3) == 1",L("L'abri a disparu, et les Pairs sont toujours là. C'est bien la preuve que c'étaient eux, depuis le début.¦The Vault's gone, and the Evens are still here. That proves it was them all along.")),
   ("global_var(664) == 2 or global_var(664) == 6",L("On s'est fait piller, mais ils n'ont pris qu'une poule sur deux ! C'est un message des Pairs !¦Raided! Every other chicken! It's a message from the Evens!")),
   ("global_var(669) == 4",L("La caisse, on la partage équitablement : eux gardent la caisse, et nous, on garde ce qu'il y avait dedans.¦The crate? We're sharing it. They get the crate, we get what's inside.")),
   ("(global_var(634) == 3 or global_var(634) == 4) and random(1, 3) == 1",L("On a perdu trois frères à cause d'une seule botte. Alors je surveille les miennes, et je te surveille aussi.¦We lost three brothers over one boot. I'm watching mine. And I'm watching you too.")),
   (Dsl.Sg("MILLE")+" == 4 and random(1, 3) == 1",L("Pour l'histoire du seau, on a dû se mettre d'accord avec les Pairs. C'était affreux, on ne recommencera pas.¦We came to an agreement with the Evens, about the drunk bucket. It was awful. We won't do it again.")),
   (null,L("Est-ce qu'une goule, ça compte pour un ou pour un demi ? De toute façon, qu'elle reste dehors.¦Does a ghoul count as one or as a half? Either way, it stays outside.","1, 3, 5, 7 : nous, au moins, on ne nous divisera pas.¦1, 3, 5, 7. We will not be divided.","Vous avez vu leur côté de la route ? C'est exactement comme le nôtre, mais en pire.¦Have you seen their side? It's exactly like ours, only worse.","Les Pairs mangent à six heures. SIX heures ! Et ils n'ont même pas honte de le dire.¦The Evens eat dinner at six. SIX. And they brag about it.","Moi, j'habite au 11. C'est deux fois plus impair que le 1.¦I live at number 11. That's twice as odd as number 1.")));
  Crowd("BOPROV","Habitants de Providence","Bienheureuse¦Blessed one","Une habitante de Providence. Elle sent le savon et la bonne conscience.¦A resident of Providence. She smells of soap and a clear conscience.","Le Ciel vous le rendra ! Avec les intérêts !¦Heaven will pay you back! With interest!",6,Acts(6,null,null),
   ("global_var(685) == 17",L("C'est un abri qui nous envoyait les caisses ? Et alors ? Le Ciel a bien le droit de se faire aider.¦So a Vault was sending the crates? What of it? Heaven's allowed to have help.","Des rats de laboratoire, nous ? Peut-être, mais les mieux nourris de la région.¦Laboratory rats, us? Maybe. But the best-fed ones.")),
   ("(global_var(669) >= 3 and ((game_time / 864000) - global_var(657)) >= 2) or (global_var(685) == 12 or global_var(685) == 14 or global_var(685) == 15 or global_var(685) == 16 or global_var(685) == 19)",L("Il n'y a pas eu de caisse dimanche, donc quelqu'un a péché. J'ai commencé une liste.¦No crate on Sunday. Somebody has sinned. I've made a list.","Vous n'auriez pas un peu de savon ? ... Non, oubliez ça, je ne vous ai rien demandé.¦You wouldn't have a little soap? ... Forget it. I never asked.","On m'a parlé d'une chose qui s'appelle \"travailler\". Vous avez déjà essayé, vous ?¦Somebody told me about a thing called \"working\". Have you tried it?")),
   ("global_var(664) == 4",L("On s'est fait piller, nous ! Mais qu'est-ce qu'on a fait pour mériter ça ? ... Non, vraiment, je pose la question.¦Raided! Us! What did we do to deserve this? ... No, really, I'm asking.")),
   (Dsl.Sg("MERITE")+" == 4 and random(1, 3) == 1",L("On a donné cent dollars à quelqu'un parce qu'il avait marché. Mon mari a voulu essayer, je l'ai fait rasseoir.¦A hundred dollars for walking. My husband wants to try. I sat him back down.")),
   (Dsl.Sg("MERITE")+" == 2 and random(1, 3) == 1",L("Le Mérite du mois, à Lazare ! Alors on l'aurait chassé pour rien ? ... Non, on a bien fait. On fait toujours bien.¦Merit to Lazare! The one who coughs! So we drove him out for nothing? ... No. We did right. We always do.")),
   (null,L("Les goules ont eu cent soixante ans pour devenir méritantes, et elles n'ont fait aucun effort.¦The ghouls had a hundred and sixty years to become deserving. They made no effort at all.","Je n'ai rien contre les goules. Regardez ma statue préférée : elle non plus, elle n'a pas de nez.¦I've got nothing against ghouls. My favorite statue doesn't have a nose either.","Vous êtes pauvre ? Est-ce que vous avez déjà essayé de ne pas l'être ?¦Are you poor? Have you tried not being poor?","J'ai reçu trois savons, dimanche. Je n'en méritais que deux, mais je ne discute pas.¦I got three bars of soap. I deserved two, but I'm not one to argue.","Ne touchez pas à la statue. C'est le Mérite. Il a froid tout nu, mais il tient bon.¦Don't touch the statue. It's Merit. He's cold, but he's holding on.","Personne n'est malade, ici. En tout cas, plus personne ne l'est.¦Nobody's ever sick here. Not anymore.","On donne beaucoup, à Providence. Surtout des conseils.¦We give a lot. Mostly advice.")));
  Crowd("BOIMPR","Les Imprevus","Imprévu¦Contingency","Quelqu'un qui pille sur commande, dans une armure bien entretenue. Un badge est épinglé dessus, avec sa photo.¦Somebody who raids to order, in well-kept armor. There's a badge pinned to it, with a photo.","Ce n'était pas du tout prévu au planning, ça !¦This wasn't on the schedule!",6,Acts(6,null,null),
   ("global_var(664) == 5",L("Je suis garde de jour, maintenant. C'est le même métier que pillard, mais les gens me disent bonjour.¦Day guard. It's like being a raider, but people say hello.","Une dame m'a offert une tarte. Une vraie TARTE. Je ne sais pas du tout ce qu'on fait, dans ces cas-là.¦Somebody gave me a pie. A PIE. I don't know what to do with it.")),
   ("global_var(665) == 6",L("On a rendu toutes les poules, une par une. A force, je connais leurs prénoms.¦We gave the chickens back. One by one. I know their names now.","Vous voulez passer ? Allez-y. Vous voulez mon fusil aussi ? Prenez-le, il est lourd.¦You want to go through? Go through. You want my gun? It's heavy anyway.")),
   ("global_var(639) == 4 and global_var(648) != 3 and random(1, 3) == 1",L("Le petit Colin a réussi son examen, on lui a fait un gâteau. Il en est resté une part : celle du monsieur du poteau.¦The kid passed his exam. We baked a cake. There was one slice left over: the other fellow's.")),
   ("global_var(639) == 6 and random(1, 3) == 1",L("Le poteau est vide, mais il est toujours au planning. La capitaine cherche quelqu'un pour ce soir, et elle regarde la file.¦The post is empty, and it's on the schedule. The captain says somebody has to be on it by tonight. She's looking at the line.")),
   ("global_var(639) == 3 and random(1, 3) == 1",L("On a fini par trouver Morel, et il nous a montré la maison de quelqu'un d'autre. On ne s'en sortira jamais.¦We found Morel. He showed us a third man's house. We'll never get to the bottom of this.")),
   ("global_var(664) != 5 and (global_var(685) == 12 or global_var(685) == 14 or global_var(685) == 15 or global_var(685) == 16 or global_var(685) == 19) and random(1, 2) == 1",L("On n'a plus de planning. Ce matin, j'ai pillé quelqu'un sans même savoir pourquoi, et j'ai eu honte.¦No more schedule. This morning I robbed somebody without knowing why. I was ashamed.","L'abri nous a dit de nous débrouiller tout seuls. Alors on a brûlé une grange, et c'était la nôtre.¦They told us: \"You're on your own.\" So we burned down a barn. It was ours.")),
   ("global_var(665) == 2",L("On est en grève ! ... Au fait, qu'est-ce qu'on est censés faire, pendant une grève ?¦Strike! Strike! ... What do you do during a strike?","Pas de salaire, pas de pillage. Je m'ennuie tellement que j'ai rangé les munitions par taille.¦No pay, no pillage. I'm bored. I've sorted the ammunition by size.")),
   (Dsl.Sg("URSULE")+" == 4 and random(1, 2) == 1",L("Y a plus de file, ils passent tous à côté de la barrière. On leur fait signe, et ils nous répondent.¦The line's gone. They walk around. We wave, they wave back.")),
   (null,L("On ne pille pas les goules. Elles nous disent merci et elles recousent nos boutons, c'est trop humiliant.¦We don't raid the ghouls. They say thank you and sew our buttons back on. It's humiliating.","J'ai signé pour la violence, moi. Et je passe mes journées à remplir des reçus.¦I signed up for the violence. Mostly I write receipts.","Mon père pillait pour manger. Moi, je pille pour remplir la case.¦My father raided to eat. I raid to check the box.","Gardez bien votre reçu sur vous. Le dernier l'avait oublié chez lui : on y est allés avec lui, et on est revenus sans lui.¦Got your receipt? Keep it on you. The last fellow left his at home: we went there with him, and came back without.","Sur le formulaire, il y a une case pour le nombre de témoins. On écrit zéro, et ensuite on s'en assure.¦There's a box for \"witnesses\" on the form. We always put zero. Then we make sure.")));
  Voice(closure);   // un script qui parle, a la place de la foule du meme nom : le numero ne change pas
 }
  static void Crowds2(){
  Crowd("BOPATR2","Patrouille de la Confrerie","Paladin¦Paladin","Un paladin en patrouille. Il surveille une poule.¦A paladin on patrol. He is watching a chicken.","Pour la Confrérie ! Et pour le Manuel !¦For the Brotherhood! And for the Manual!",7,Acts(7,Patrol,null,onlyEnter:true),
   (null,L("Civil, éloignez-vous de ce réveil.¦Civilian, step away from the alarm clock.","Un vieil homme ne voulait pas lâcher sa radio. Alors on les protège tous les deux : elle est dans une caisse, et lui aussi.¦An old man wouldn't let go of his radio. We're protecting them both now: it's in a crate, and so is he.","On ne tire jamais en premier sur un civil. Le Manuel dit bien qu'il faut tirer en même temps que lui.¦We never shoot first at a civilian. The Manual says: at the same time.","Je n'ai pas le droit de parler à un civil, ni de viser en parlant. Alors dites-moi ce que vous préférez.¦I'm not allowed to talk to civilians, or to aim while I talk. Pick one.","Le bunker me manque. Au moins, là-bas, il n'y a pas de ciel.¦I miss the bunker. There's no sky in the bunker.")));
  Crowd("BOFORTE","Freres du bunker","Garde du bunker¦Bunker guard","Une armure de la Confrérie de l'Acier, avec quelqu'un dedans. Elle longe le mur, pour ne pas user le sol.¦A suit of Brotherhood of Steel armor, with somebody inside. It walks close to the wall, so as not to wear out the floor.","Des intrus ! Réveillez l'Ancien ! Mais doucement !¦Intruder! Wake the Elder! Gently!",7,Acts(7,null,Fall),
   ("("+Dsl.Sg("DOCTR")+" == 1 and random(1, 2) == 1)",L("Je suis monté à la surface. Il y a du vent, là-haut ! Personne ne m'avait prévenu, pour le vent.¦I went up. There's wind. Nobody ever told me about the wind.","On a prêté la pièce 88 à une dame du village, et elle nous l'a rendue, toute propre. On ne savait pas que ça pouvait arriver.¦We lent number 88 to a lady. She brought it back. Clean. We didn't know that happened.")),
   ("("+Dsl.Sg("DOCTR")+" == 2 and random(1, 2) == 1)",L("Une fenêtre ? Quelle fenêtre ? Je n'ai jamais prononcé le mot fenêtre.¦Window? What window? I never said window.","On a soudé la trappe de secours, pour notre sécurité. Depuis, je dors à côté de l'ascenseur.¦They welded the emergency hatch. For our safety. I sleep by the elevator now.")),
   ("("+Dsl.Sg("ACCRE")+" == 1 and random(1, 2) == 1)",L("C'est vous, le civil du vote ? Moi, je suis pour les Fenêtres. Ne le répétez pas à Berthe.¦You're the civilian they're voting on? I'm a window, myself. Don't tell Berthe.","Aldric a affiché votre portrait au mur, et il est très ressemblant. Derrière vous, il a dessiné la sortie.¦Aldric put up your picture. It's a good likeness. He drew the exit behind you.","Ne me demandez pas de voter pour vous, je ne vote pas. Je suis marié avec quelqu'un des Portes.¦Don't ask for my vote. I don't vote. I'm married to a Door. To somebody from the Doors, I mean.")),
   ("global_var(672) == 5 and random(1, 3) < 3",L("J'ai reçu mon casque léger. Il a une drôle de forme conique, et l'élastique serre un peu.¦I got my light helmet. It's conical. The elastic's a bit tight.","Il paraît que Durance dort avec le sien.¦Durance sleeps with his on.")),
   ("global_var(672) == 9 and random(1, 2) == 1",L("On n'a plus aucune nouvelle de Durance. Il doit bien s'amuser.¦No word from Durance. He must be having a good time.","Durance a envoyé un rapport qui disait : \"Rivets comptés.\" L'Ancien l'a fait encadrer.¦Durance sent a report: \"Rivets counted.\" The Elder had it framed.")),
   ("(global_var(672) == 3 or global_var(672) == 8) and random(1, 2) == 1",L("On a un abri tout entier ! On va enfin pouvoir ranger les choses qui nous servaient à ranger.¦We've got a Vault! At last, somewhere to store the storage.","On a récupéré vingt mille caisses de formulaires. L'Ancien en pleure de joie.¦Twenty thousand crates of forms. The Elder is weeping for joy.")),
   ("global_var(638) == 2 and random(1, 4) == 1",L("On est mardi. Le Conseil a voté, et aujourd'hui, les hommes en armure noire existent.¦It's Tuesday. They exist.","L'Ancien Taillefer s'est remis à parler ! Il a la voix de quelqu'un de beaucoup plus jeune. Il faut croire que la mort, ça repose.¦Elder Taillefer spoke again. He sounds a lot younger. That's death for you, it's very restful.")),
   ("global_var(638) == 1 and random(1, 4) == 1",L("J'ai vu passer une machine volante au-dessus du poste. Dans le rapport, je l'ai notée comme oiseau.¦I saw a machine fly over the post. I wrote it down as a bird.")),
   ("global_var(648) == 3 and random(1, 4) == 1",L("Le petit Colin m'a confisqué ma gourde \"pour ma sécurité\". Il apprend si vite !¦Young Colin stole my flask. He said: \"For your safety.\" He learns so fast.")),
   (Dsl.Sg("GRILLE")+" == 3 and random(1, 3) == 1",L("Je me suis porté volontaire pour évaluer la pièce 4012. Je le serai encore demain, au petit déjeuner, pour la science.¦I volunteer for the evaluation of item 4012. Tomorrow too. For science.")),
   (Dsl.Sg("GRILLE")+" == 4 and random(1, 3) == 1",L("On a mangé pendant trente ans à côté d'une bombe. Et dire qu'on se plaignait du pain froid.¦Thirty years eating next to a bomb. And we complained about cold bread.")),
   (Dsl.Sg("ENTRA")+" == 2 and random(1, 3) == 1",L("Il paraît que dehors, l'ennemi rend les coups. Personne ne nous l'avait dit, et ça change tout le manuel.¦They say that outside, the enemy hits back. Nobody ever told us. That changes the whole manual.")),
   (null,L("On m'avait promis une armure pour mes quarante ans. J'en ai soixante et un.¦They promised me a suit of armor when I turned forty. I'm sixty-one.","Une goule nous a rapporté un tournevis qu'on avait perdu. On a gardé le tournevis, et on a lavé la porte.¦A ghoul came by to return a screwdriver we'd lost. We kept the screwdriver, and we washed the door.","Mon travail, c'est de cirer les fusils laser. Il faut bien que quelqu'un le fasse.¦I polish lasers. It's a living.","Le Manuel contient douze mille règles. On suit surtout celle qui parle des chaussures.¦The Manual has twelve thousand rules. Mostly we follow the one about shoes.","J'ai touché une ampoule, une fois. Elle était encore tiède. Vous ne le répéterez pas ?¦I touched a light bulb once. It was warm. Don't tell anyone.","Ici, on protège l'humanité. Vous savez où elle est, au fait ?¦We protect mankind here. Where is it, by the way?","On a une salle entière remplie de grille-pain. Ce qu'on n'a pas, c'est du pain.¦There's a whole room of toasters. We don't have any bread.")));
  Crowd("BOCOLI2","Colin au bunker","Initié Colin¦Initiate Colin","C'est le petit Colin, quelque part au fond de l'armure.¦It's Colin. Somewhere inside the armor.","Papa !¦Dad!",7,Acts(7,"global_var(648) != 3",null),
   (null,L("J'ai une armure, une vraie ! Je ne vois rien du tout, mais j'ai une armure !¦I've got armor! I can't see a thing, but I've got armor!","J'ai confisqué une cuillère à un vieux monsieur, et tout le monde m'a félicité.¦I confiscated an old man's spoon. Everyone congratulated me.","C'est exactement comme piller, sauf qu'après on range tout.¦It's like raiding, except you tidy up afterwards.")));
  Crowd("BORIVE","Habitants des Rivets","Ouvrier¦Worker","Un ouvrier de l'usine. Il lui manque un doigt, et il a l'air d'en être fier.¦A factory worker. He's missing a finger, and he's proud of it.","A l'assassin ! Et touchez pas aux outils !¦Murder! Don't touch the tools!",6,Acts(6,null,null),
   ("global_var(654) == 3 and random(1, 2) == 1",L("On sait très bien ce qu'il y a dans les brochettes. Au début, ça nous a choqués, et puis elle a mis de la sauce.¦We know about the kebabs. We were shocked at first. Then she added sauce.","Ca sentait bon, et on m'a dit que c'était mon beau-frère. C'est la première fois qu'il me rend service.¦My brother-in-law made me hungry. First time he's ever done me a favor.")),
   ("global_var(677) == 1 and random(1, 2) == 1",L("Mon frère a arrêté le Jet. Depuis que l'eau du puits a changé, il a tout arrêté, même de se lever le matin.¦My brother quit Jet. Since the water got better he's quit everything. Even getting up.")),
   ("global_var(653) == 4 and random(1, 2) == 1",L("On y voit clair la nuit, avec cette goule au milieu de la rue. C'était mieux avant : hier, j'ai vu ma femme.¦You can see at night now. I liked it better before: I saw my wife.","Notre lampadaire m'a dit bonjour, ce matin. J'ai pas répondu, on sait jamais.¦The lamp said hello to me. I didn't answer, you never know.","Je perds mes cheveux, depuis qu'on y voit clair. Je les perdais peut-être déjà avant, mais je le voyais pas.¦I've been losing my hair since we got the light. Maybe I was losing it before, but I couldn't see it.","Le bébé des voisins luit un peu, dans le noir. C'est pratique pour le changer la nuit.¦The neighbors' baby glows a little. It's handy for changing him.")),
   ("global_var(653) == 3 and random(1, 2) == 1",L("Il fait tellement noir depuis que la goule est partie qu'hier soir, je me suis volé moi-même.¦It's been dark since the ghoul left. I robbed my own house last night.")),
   ("global_var(635) == 3 and random(1, 3) == 1",L("Clovis, le nouveau, a encore ses dix doigts. On a ouvert les paris, et moi, j'ai mis sur jeudi.¦The new fellow, Clovis, still has all ten fingers. There's a pool going. I've got Thursday.")),
   ("global_var(635) == 2 and random(1, 3) == 1",L("Y a quelqu'un dans la baraque de Raymond, et il porte ses bottes. Ca fait un drôle d'effet. Raymond, lui, ça lui fait plus rien.¦Somebody's living in Raymond's shack. In Raymond's boots. Feels funny. Doesn't bother Raymond anymore.")),
   (Dsl.Sg("SEAU")+" == 2 and random(1, 3) == 1",L("La pompe remarche, il lui manquait juste un écrou. Rosalie dit que c'est un hasard. C'est elle qui vend les seaux.¦Pump's working again. One nut was missing. Rosalie says it's a coincidence. She's selling buckets.")),
   (Dsl.Sg("SEAU")+" >= 3 and random(1, 3) == 1",L("L'eau a encore monté. Je parle pas du puits, je parle du prix.¦Water's gone up again. Not in the well. On the slate.")),
   (null,L("Les goules nous volent notre travail. Bon, c'était un travail dont personne voulait, mais elles nous le volent quand même.¦The ghouls are stealing our work. Fine, nobody wanted to do it. But they're stealing it.","Je suis pas raciste, moi. J'ai un ami qui a déjà vu une goule.¦I'm not prejudiced. I've got a friend who saw one once.","Je fais des clous douze heures par jour. La nuit, pour changer, je rêve de vis.¦Twelve hours a day making nails. At night I dream of screws.","J'ai laissé un doigt dans la presse. Odile l'a retenu sur ma paye.¦I lost a finger in the press. Odile docked it from my wages.","On a de la chance d'avoir du travail. Enfin, c'est ce que dit Odile.¦We're lucky to have work. That's what Odile says.","Mon toit fuit, mais c'est pas grave, il pleut jamais.¦My house leaks. But not today. It never rains.","Un radscorpion est entré chez les voisins. On attend qu'il ressorte pour aller récupérer les chaises.¦A radscorpion got into the neighbors' place. We're waiting for it to come out so we can get the chairs.")));
  Crowd("BONEUF","Habitants de Neuf-Cents","Goule bien élevée¦Well-mannered ghoul","Une goule qui tond avec soin un gazon imaginaire.¦A ghoul, mowing an imaginary lawn.","Et voilà, encore des visiteurs qui viennent nous tirer dessus.¦There we go. Visitors again.",6,Acts(6,null,null),
   ("global_var(640) == 2 and random(1, 2) == 1",L("On a quarante-trois lits pour soixante, alors on dort à tour de rôle. Enfin, ceux d'entre nous qui dorment encore.¦Forty-three beds for sixty. We sleep in shifts. Those of us who still sleep.","La porte de l'abri pèse treize tonnes, et on la laisse toujours ouverte. On sait trop ce que c'est, d'attendre devant.¦The door weighs thirteen tons. We left it open. We know how it feels.")),
   ("global_var(640) == 3 and random(1, 2) == 1",L("On a dû racheter nos places dans l'abri. Mais cette fois, <le vendeur^la vendeuse> avait l'air honnête.¦We bought our places back. This time the <salesman^saleswoman> looked honest.")),
   ("global_var(640) == 4 and random(1, 2) == 1",L("On a porté des tartes aux gens de l'abri. Personne n'en a repris, mais ils étaient très bien élevés.¦We took them the pies. Nobody had seconds. They were very well brought up.")),
   ("global_var(640) == 5 and random(1, 2) == 1",L("L'abri nous fait remplir des questionnaires. \"Comment allez-vous ?\" En cent soixante ans, personne ne nous l'avait demandé.¦I answer questions now. \"How are you feeling?\" Nobody'd asked me that in a hundred and sixty years.")),
   ("global_var(640) == 6 and random(1, 2) == 1",L("Des gens en armure ont pris l'abri. On leur a montré nos reçus, et ils les ont gardés pour leurs archives.¦People in armor took the Vault. We showed them our receipts. They kept them, for the archives. A hundred and sixty-four years we'd held on to those.")),
   ("global_var(653) == 5 and random(1, 3) == 1",L("Monsieur Blaise luit toute la nuit. On ne lui dit rien, bien sûr. On a simplement mis des rideaux.¦Mister Blaise glows. We've got nothing against it. We've put up curtains.")),
   ("global_var(721) != 0 and random(1, 4) == 1",L("On n'entend plus nos voisins du nord. Je suis allée leur porter une tarte, et il n'y avait plus personne pour la refuser.¦The neighbors up north have gone quiet. I took them a pie. There was nobody left to not eat it.")),
   ("global_var(643) == 5 and random(1, 2) == 1",L("On a reçu une lettre d'excuses ! On l'a relue tous ensemble à voix haute, et on a beaucoup ri, à cause des fautes.¦We got an apology! We read it out loud. We laughed a lot, because of the spelling.")),
   ("global_var(643) == 4 and random(1, 2) == 1",L("Officiellement, nous ne sommes plus là. Mais bonjour quand même.¦Officially, we're not here anymore. Hello anyway.")),
   ("global_var(636) == 3 and random(1, 3) == 1",L("Hector et Hermine ont divorcé, alors on a fait une fête pour chacun. Il y avait deux gâteaux, avec la même recette.¦Hector and Hermine got divorced. We threw them a party. Separately. Two cakes, same recipe.")),
   ("global_var(636) == 5 and random(1, 3) == 1",L("Il paraît que d'après les registres, on est tous morts en 2077. Quand je l'ai dit à ma femme, elle a dit que ça expliquait beaucoup de choses.¦They say we all died in 2077. I told my wife. She said: \"That explains a lot.\"")),
   (null,L("Avant la guerre, il y avait un centre commercial, ici. On manquait déjà de tout.¦Before the war there was a shopping mall here. We ran out of everything then, too.","J'ai repeint la clôture pour la cent quarante-deuxième fois. Il faut bien tenir son rang.¦I've repainted the fence. That's the hundred and forty-second time. One has standards.","Un petit garçon est venu nous jeter des pierres. Je les ai ramassées et je les lui ai rapportées, et il s'est mis à pleurer.¦A little boy came and threw rocks at us. I brought him his rocks back. He was crying.","Les gens disent que nous sentons mauvais. Pourtant, je me lave tous les jours, et j'en perds un peu à chaque fois.¦They say we smell. I wash every day. I lose a little each time.","Vault-Tec, c'était une maison sérieuse. La brochure était en couleurs.¦Vault-Tec was a very serious company. The brochure was in color.","Ne m'en veuillez pas si je reste debout. Quand je m'assois, je n'arrive plus à me relever.¦Don't get up on my account. If I sit back down, I won't be getting up.","Les goules de Gecko sont sûrement des gens très bien. Mais enfin, on ne les inviterait pas à dîner.¦The ghouls from Gecko? Lovely people, I'm sure. We wouldn't have them in the house.","Ne touchez pas à la clôture, Peaudouce, je viens de la nettoyer.¦Don't touch the fence, smoothskin. It's clean.","Des esclavagistes nous ont achetés, une fois. Comme on perdait des morceaux, ils ont demandé un remboursement.¦There are slavers north of here. They tried us once. We kept losing pieces. They wanted a refund.","On fait un barbecue, dimanche. On ne mange plus beaucoup, mais on aime toujours l'odeur de la fumée.¦Barbecue on Sunday. We don't eat anymore, but we like the smoke.")));
  Crowd("BOBLAI2","Blaise a Neuf-Cents","Blaise¦Blaise","C'est Blaise, le vendeur de Vault-Tec. Il porte une écharpe qui lui monte très haut sur le cou.¦Blaise. He's wearing a very high scarf.","Pas le cou, s'il vous plaît, pas le cou !¦Not the neck!",6,Acts(6,"global_var(653) != 5",null),
   (null,L("Ils ne sont plus que soixante, mais ils ont gardé les reçus des autres. J'ai dû dire \"non\" neuf cents fois, dans l'ordre.¦There are only sixty of them left, but they kept the others' receipts. I said no nine hundred times. In order.","Ils ont commencé par me pendre, et ensuite ils m'ont servi le café. C'est une clientèle en or.¦They hanged me, then they served me coffee. Wonderful customers.","Hier, j'ai vendu à Hubert une place dans un abri qui n'existe pas. Il le savait. Il voulait le reçu, pour le plaisir.¦I sold Hubert a spot yesterday. In nothing at all. He wanted the receipt, for old times' sake.")));
  Crowd("BOMALO2","Homme de Malor","Esclavagiste¦Slaver","Un homme de main. Le tatouage de la Guilde, sur son front, est tout neuf. La marque de corde, sur son cou, ne l'est pas.¦A henchman. On his forehead, the Guild tattoo is brand new. On his neck, the rope mark isn't.","Malor ! Viens vite, on est en train de perdre de l'argent !¦Malor! We're losing money!",5,Acts(5,"global_var(651) >= 2",null,onlyEnter:true),
   (null,L("Malor dit que je suis son associé. Il a payé deux cents dollars pour ça, mais ce n'est pas moi qui les ai reçus.¦Malor says I'm his partner. He paid two hundred dollars for me. Not to me.","Ne leur donnez pas à manger. Sinon, chacun demande si l'autre a eu la même chose, et ça dure des heures.¦Don't feed them. They ask if the other one got the same.")));
  Crowd("BOZERO","Habitants du Zero","Sans-numéro¦Unnumbered","Quelqu'un qui n'a pas voulu choisir son camp. Les deux camps lui ont donné des bosses.¦Someone who refused to choose. Both sides chose some bruises for them.","Je n'ai rien dit ! C'est toujours pour ça qu'on me tape dessus !¦I didn't say anything! That's the whole trouble!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("Ils se sont réconciliés, en face. Ils sont venus nous l'annoncer en nous jetant des pierres tous ensemble.¦They've made up. They come and tell us so by throwing stones together.")),
   ("global_var(651) >= 2 and random(1, 2) == 1",L("L'associé de Malor est repassé tout à l'heure. Il a de très belles dents, maintenant.¦Malor's partner came back through. He's got lovely teeth now.","Depuis que Malor est parti, les gens ne savent plus quoi faire de leur beau-frère.¦Malor's gone. Now people don't know what to do with their brothers-in-law.")),
   ("global_var(634) == 4 and random(1, 3) == 1",L("Trois frères pieds nus sont arrivés. Ils voulaient savoir si zéro, c'est pair ou impair. On leur a dit qu'ici, ce n'est rien, et que c'est très bien comme ça.¦Three barefoot brothers turned up. They want to know if zero is even. We told them: here it's nothing, and that suits us fine.")),
   (Dsl.Sg("COMPTE")+" == 4 and random(1, 3) == 1",L("Le chien a voté, et on respecte son choix. Il a plus de dents que nous tous réunis.¦The dog voted. We respect that. He's got more teeth than the lot of us.")),
   (Dsl.Sg("COMPTE")+" == 3 and random(1, 3) == 1",L("On n'est plus que six. Personne ne demande où est passé Anatole. On regarde la cage de Malor, et on se tait.¦There's six of us. Nobody asks where Anatole is. We look at the cage, and we don't ask.")),
   ("("+Dsl.Sg("CORDES")+" == 4)",L("Il y avait deux personnes, au fond. Maintenant, il n'y a plus que le fond.¦There were two people at the back. Now there's just a back.","Gédéon a encore mis deux assiettes de trop, hier soir. Personne n'a rien dit, et on les a lavées avec les autres.¦Gédéon laid two plates too many yesterday. Nobody said a word. We washed them too.")),
   ("("+Dsl.Sg("CORDES")+" == 2 and random(1, 2) == 1)",L("On mange tous à la même table, maintenant. On est un peu serrés, mais c'est bien d'être serrés.¦We all eat at the same table. It's cramped. Cramped is good.")),
   (null,L("J'ai dit que les deux côtés avaient un peu raison. Alors chaque côté m'a cassé un bras.¦I said both sides had a point. Both sides broke one of my arms.","J'habitais au numéro 8 et demi. Personne n'en voulait, ni les uns ni les autres.¦I used to live at eight and a half. Nobody wanted it.","Ici, on ne juge personne. On n'en a pas les moyens.¦We don't judge anyone here. We can't afford to.","Fermez bien votre porte, la nuit. C'est l'heure où les gens d'en face font leurs livraisons.¦Lock your door at night. The folks across the way deliver.")));
  Crowd("BOPASE","File des Pas-Encore","Pas-encore¦Not-yet","Quelqu'un qui fait la queue, avec beaucoup d'espoir, ou alors un caillou dans la chaussure.¦Someone standing in line. They look hopeful, or they have a stone in their shoe.","Tapez plutôt sur un autre ! Moi, j'ai ma place à garder !¦Hit somebody else! I'll lose my place!",6,Acts(6,null,null),
   ("global_var(650) == 3",L("La Réserve est ouverte, et maintenant on n'a plus rien à espérer. Merci bien.¦Everything's been opened, and now there's nothing left to hope for. Thanks a lot.","Avant, on n'avait rien non plus, mais au moins on ne le savait pas.¦We used to have nothing, but we didn't know it.")),
   (Dsl.Sg("TROIS")+" == 3 and random(1, 3) == 1",L("La file a avancé d'un pas ! Quand je l'ai dit à ma femme, elle m'a demandé si j'avais bu.¦We moved up a step. I told my wife. She asked if I'd been drinking.")),
   (Dsl.Sg("TROIS")+" == 4 and random(1, 3) == 1",L("Le numéro 3 ne bouge pas, il ne se plaint pas. C'est le plus sérieux d'entre nous.¦Number 3 doesn't move. He's the most serious of us all.")),
   (null,L("Eh, ne poussez pas ! ... Personne ne pousse ? C'est dommage, ça aurait voulu dire que ça avançait.¦Don't push! ... Nobody's pushing? Pity, it'd mean we were moving.","Cette place, je l'ai héritée de mon père. Un jour, elle sera à mon fils.¦I inherited this spot from my father.","A Providence, ils disent qu'on n'a qu'à traverser la colline. Et quand on la traverse, ils nous répondent : pas encore.¦In Providence they say all we have to do is cross the hill. We cross it. They say: not yet.","Moi, je ne me plains jamais. Il paraît que ça fait perdre des points.¦I'm not complaining. It would cost me points.")));
 }
  /// What came after the first valley, at the end of the list of scripts.
 /// A locked container. The engine gives the Lockpick skill nothing to do by itself: without these two procedures nobody could ever open it.
 /// Locked once, the first time the map is entered: what the player picks stays picked. A critical failure jams the lock, and the engine frees it the next day.
 static string Locked(int malus,string crowbar="")=>"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure use_skill_on_p_proc;\nprocedure use_obj_on_p_proc;\nprocedure pick_it(variable bonus);\n"+(crowbar.Length==0?"":"procedure description_p_proc;\n")+"\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if (local_var(0) == 0) then begin\n      set_local_var(0, 1);\n      obj_lock(self_obj);\n   end\nend\n\nprocedure pick_it(variable bonus) begin\n   variable roll;\n   roll := roll_vs_skill(dude_obj, 9, "+malus+" + bonus);\n   if (is_success(roll)) then begin\n      obj_unlock(self_obj);\n      give_exp_points(50);\n      display_msg(message_str(NAME, 100));\n   end else if (is_critical(roll)) then begin\n      jam_lock(self_obj);\n      display_msg(message_str(NAME, 102));\n   end else display_msg(message_str(NAME, 101));\nend\n\nprocedure use_skill_on_p_proc begin\n   if ((action_being_used == 9) and obj_is_locked(self_obj)) then begin\n      script_overrides;\n      call pick_it(0);\n   end\nend\n\nprocedure use_obj_on_p_proc begin\n   variable tool;\n   tool := obj_pid(obj_being_used_with);\n   if (obj_is_locked(self_obj)) then begin\n      if (tool == 84) then begin\n         script_overrides;\n         call pick_it(20);\n      end else if (tool == 410) then begin\n         script_overrides;\n         call pick_it(40);\n      end"+(crowbar.Length==0?"":" else if (tool == 20) then begin\n         script_overrides;\n"+crowbar+"      end")+"\n   end\nend\n";
 static readonly string[] LockTexts={"Tu entends un déclic : la serrure est ouverte.¦You hear a click: the lock is open.","La serrure résiste.¦The lock holds.","Ton outil s'est coincé dans la serrure. Elle est bloquée, et il faudra revenir demain.¦Your tool is stuck in the lock. It's jammed, and you'll have to come back tomorrow."};
 static void Late(){ foreach(var who in later) Voice(who); later.Clear();
  Crowd("BOFILE","File du Peage","Dans la file¦In line","Quelqu'un qui attend son tour pour se faire piller, avec la monnaie toute prête.¦Somebody waiting their turn to be robbed. They've got the exact change ready.","Mais je vais perdre ma place dans la file !¦What about my place in line?",6,Acts(6,null,null,fights:false),
   ("global_var(664) == 5",L("Avant, c'était du vol. Maintenant, c'est un péage. C'est le même prix, mais j'ai le droit de me plaindre.¦It used to be robbery. Now it's a tax. Same price, but I'm allowed to complain.")),
   ("global_var(665) == 6",L("Je leur ai tendu ma bourse, et ils m'en ont donné une deuxième ! Je ne sais plus quoi penser des gens.¦I held out my wallet. They gave me a second one. I don't know what to think of people anymore.")),
   ("global_var(665) == 2 and random(1, 2) == 1",L("J'ai marché trois jours pour venir me faire piller, et quand j'arrive, ils sont en grève.¦They're on strike. I walked three days to get robbed, and they're on strike.")),
   ("global_var(639) == 4 and random(1, 2) == 1",L("Quand ils ont tiré, on a tous regardé nos chaussures. Et après, la file a avancé d'une place.¦We all looked at our feet. Afterwards, the line moved up by one.")),
   ("global_var(639) == 1 and random(1, 3) == 1",L("Le monsieur du poteau avait reçu trois rappels. Moi, je paie toujours au premier.¦The post? Three reminders. I pay on the first one. Leaves room for the others.")),
   (null,L("Je suis venu me faire piller. J'ai pris ma journée exprès.¦I've come to get robbed. I took the day off.","Mon frère a voulu passer sans ticket. Il est là-bas, sous les pneus, et comme ça il me garde ma place.¦My brother tried to get through without a number. He's over there, under the tires. He's holding my place.","Je descends des peaux de Klamath. Entre les cinquante dollars d'ici et les cinquante de la Fosse, à l'arrivée, c'est moi qui leur en dois.¦I'm bringing hides down from Klamath. Fifty dollars here, fifty in the Den. By the time I arrive, I'm the one who owes money.","La dernière fois, ils avaient été très bien, rapides et polis. On sent tout de suite les gens qui aiment leur métier.¦Last time they were very good. Quick, polite. You can always tell people who love their work.")));
  const string OVER="(global_var(685) == 12 or global_var(685) == 15 or global_var(685) == 16)";
  Crowd("BOHABIT","Hommes de Dernier Boulon","Habitant¦Townsman","Un habitant du village. Il attend que quelqu'un d'autre s'en occupe.¦A townsman. He's waiting for somebody else to take care of it.","Appelez Gus ! ... Non, tout compte fait, appelez quelqu'un d'autre !¦Get Gus! ... No, get somebody!",6,Stroll(true),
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
  Crowd("BOPARK","Gardien du parking","Gardien du parking¦Parking attendant","Un pillard assis sur une pile de pneus. Il garde les voitures, et il a déjà ajouté la tienne au compte.¦A raider sitting on a stack of tires. He watches the cars. He counts them, yours included.","Touche pas aux voitures !¦Hands off the cars!",6,Acts(6,null,null),
   ("global_var(639) <= 1 and random(1, 3) == 1",L("Le propriétaire de la dernière voiture ? Il est attaché au poteau. Mais sa voiture va très bien.¦The last car? Its owner's at the post. The car's doing fine.")),
   (null,L("C'est dix dollars la place, ou onze si vous voulez retrouver la voiture en revenant.¦Ten dollars a spot. Eleven if you want to find it again.","On surveille votre voiture. On ne la quitte pas des yeux, on n'a que ça à faire.¦We keep an eye on your car. It's all we do.","Vous êtes à pied ? Alors c'est cinq dollars, pour la place que vous n'occupez pas.¦On foot? Then it's five dollars. For the spot you're not taking.","Celle-là, elle est là depuis deux ans. Le monsieur est parti chercher de la monnaie.¦That one? Been here two years. The gentleman went to get change.")));
  // Dogs and chickens: they come and go around the spot where they were put.
  // Dogs bark when spoken to, brahmin low, geckos hiss: 100 to 103, 104 to 106, 107 to 109.
  Raw("BOBETE","Chiens",1,null,"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure timed_event_p_proc;\nprocedure talk_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   script_overrides;\n   if (obj_pid(self_obj) == "+(1<<24|9)+") then begin\n      play_sfx(\"dogbark2\");\n      float_msg(self_obj, message_str(NAME, random(100, 103)), 0);\n   end else if (obj_pid(self_obj) == "+(1<<24|10)+") then float_msg(self_obj, message_str(NAME, random(104, 106)), 0);\n   else float_msg(self_obj, message_str(NAME, random(107, 109)), 0);\nend\n\n"+Wander,
   "Ouaf ! Ouaf !¦Woof! Woof!","Ouaf ouaf ouaf !¦Arf arf arf!","Wouf ?¦Woof?","[Il remue la queue.]¦[It wags its tail.]","Meuh.¦Moo.","Meeeuh. [En stéréo.]¦Mooo. [In stereo.]","[Une tête te regarde. L'autre continue de mâcher.]¦[One head looks at you. The other keeps chewing.]","Ssssss.¦Hssssss.","Grrrrk.¦Grrrrk.","[Il te montre ses dents.]¦[It shows you its teeth.]");
  // The turrets of the bunker. Their prototype brings the script of another map, which looks for texts that are not there: ours says nothing, and fires when the Brotherhood does.
  Raw("BOTOUR","Tourelles du bunker",0,"Tourelle¦Gun turret","\nprocedure start;\nprocedure talk_p_proc;\nprocedure critter_p_proc;\nprocedure damage_p_proc;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 101));\nend\n\nprocedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(7, 1);\nend\n\nprocedure critter_p_proc begin\n   if "+Fall+" then begin\n      if ((critter_state(self_obj) bwand 1) == 0) then kill_critter(self_obj, 48);\n   end\n   if (map_var(7) == 1) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n"+Looks(100),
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
   (Fall,L("Les nouveaux nous prennent la même brahmine que les anciens. Mais eux, ils la mangent devant nous. C'est moins hypocrite.¦The new lot take the same brahmin. But they eat it in front of us. Less hypocritical.","Ils ont laissé les tourelles en marche, et maintenant elles tirent sur les caravanes. Du coup, les marchandises arrivent toutes seules.¦They left the turrets running. They shoot at the caravans now. Handy: self-delivering.")),
   (Dsl.Sg("RELAIS")+" == 8 and random(1, 3) == 1",L("Les caravanes repassent enfin. Le tribut, lui, n'a pas baissé. Il paraît que c'est ça, la paix.¦The caravans are back. They left the tribute at the same price. That's peace for you.")),
   (Dsl.Sg("PUITS")+" >= 2 and random(1, 3) == 1",L("On a de l'eau ! Les frères du bunker sont montés voir la pompe. Ils ont dit que c'était \"intéressant\", et ils sont redescendus.¦We've got water. The brothers came up to look. They said: \"Interesting.\" And went back down.")),
   (null,L("On leur donne une brahmine et dix geckos tous les mois. En trente ans, leurs tourelles ont tiré une seule fois, et c'était sur notre âne.¦One brahmin a month. Ten geckos. In thirty years they've fired once. At the donkey.","Mon fils veut entrer dans la Confrérie. Je lui ai répondu qu'il y était déjà : il est au menu.¦My boy wants to join the Brotherhood. I told him: you're already in it, you're on the menu.","Souriez, s'il vous plaît. Les tourelles nous regardent.¦Smile. The turrets are watching.","La Confrérie nous protège des pillards. Seulement les pillards, eux, ils ne se servaient qu'une fois par an.¦They protect us from raiders. Raiders only take once a year.")));
  Crowd("BOCOUPE","Les Coupe-Route","Coupe-Route¦Roadcutter","Quelqu'un qui pille les caravanes, bien armé. Un morceau de super-armure est rivé sur son épaule, pour faire peur.¦Somebody who robs caravans, and well armed. A piece of power armor has been riveted to one shoulder, to scare people.","Coupez-le !¦Cut him!",6,Acts(6,null,null),
   (Dsl.Sg("RELAIS")+" == 3",L("On va tenir un péage, avec des reçus ! Le chef dit que ça sera l'occasion d'apprendre à écrire.¦A tollhouse. With receipts. Boss says we're going to learn to write.")),
   ("("+Dsl.Sg("RELAIS")+" == 2) or ("+Dsl.Sg("RELAIS")+" == 8)",L("Carmin est mort, et personne n'ose ouvrir son carnet. On a trop peur de voir dans quelle colonne il nous avait mis.¦Carmin's dead, and nobody dares open his notebook. We're too scared of seeing which column he had us in.","On est encore là, oui. Personne ne nous a dit où aller. D'habitude, c'était écrit.¦Yes, we're still here. Nobody told us where to go. It used to be written down.")),
   (null,L("Sur toutes les caisses, c'est marqué \"Ne pas utiliser\". On n'aime pas qu'on nous donne des ordres.¦The crates say \"Do not use\". We're against labels.","Les gars du bunker ne sortent jamais voir ce qui arrive à leurs caravanes. C'est aussi facile que de piller un facteur.¦The bunker boys never come out. Like robbing a mailman.","Carmin note tout dans son carnet, même ce qu'on mange. Surtout ce qu'on mange, d'ailleurs.¦Carmin writes everything down. Even what we eat. Mostly what we eat.")));
  Crowd("BOCOUP2","Coupe-Route au bunker","Coupe-Route¦Roadcutter","Un pillard, assis sur une tourelle. Elle tourne encore un peu, par habitude.¦A raider sitting on a turret. It still turns a little, out of habit.","Coupez-le !¦Cut him!",6,Acts(6,"not "+Fall,null,onlyEnter:true),
   (null,L("En bas, on a trouvé quatre cents joints. Personne ne sait ce que c'est, alors on en a goûté un.¦Downstairs there's four hundred gaskets. No idea what they are. We ate one.","Ils avaient un grille-pain, et ils l'avaient mis sous scellés ! Ces gens étaient des sauvages.¦They had a toaster under seal. Under seal! Savages.","Mardi, on est entrés dans le bunker en marchant. Il n'y avait déjà plus personne pour courir.¦Tuesday we walked in. Nobody ran. Them neither.")));
  foreach(var who in last2) Voice(who); last2.Clear();
  // The door of the bunker's armoury: locked, and the brothers do not like it touched. One warning, then the whole bunker.
  Raw("BOARMDR","Porte de l'armurerie du bunker",1,"Porte de l'armurerie¦Armory door","\nprocedure start;\nprocedure description_p_proc;\nprocedure map_enter_p_proc;\nprocedure use_p_proc;\nprocedure use_skill_on_p_proc;\n\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if "+Fall+" then obj_unlock(self_obj);\n   else if (local_var(0) < 3) then obj_lock(self_obj);\nend\n\nprocedure use_p_proc begin\n   if (obj_is_locked(self_obj)) then begin\n      script_overrides;\n      if (local_var(0) == 0) then begin\n         set_local_var(0, 1);\n         display_msg(message_str(NAME, 101));\n      end else begin\n         set_local_var(0, 2);\n         set_map_var(7, 1);\n         display_msg(message_str(NAME, 102));\n      end\n   end\nend\n\nprocedure use_skill_on_p_proc begin\n   if (obj_is_locked(self_obj)) then begin\n      script_overrides;\n      set_map_var(7, 1);\n      if ((action_being_used == 9) and is_success(roll_vs_skill(dude_obj, 9, -40))) then begin\n         set_local_var(0, 3);\n         obj_unlock(self_obj);\n         display_msg(message_str(NAME, 103));\n      end else display_msg(message_str(NAME, 102));\n   end\nend\n"+Looks(100),"La porte de l'armurerie. Elle a trois serrures, deux gardes, et un écriteau : \"Les armes sont comptées. Les visiteurs aussi.\"¦The armory door. Three locks, two guards, one sign: \"The weapons are counted. So are the visitors.\"","C'est verrouillé. Les deux gardes lèvent leurs armes d'un même geste. \"Reculez, civil. C'est le seul avertissement que prévoit le règlement.\"¦Locked. Both guards raise their weapons as one. \"Step back, civilian. That is the only warning the regulations provide.\"","\"Contact sur la porte !\" Les gardes t'avaient prévenu<^e> : le règlement ne prévoyait qu'un seul avertissement.¦\"Contact on the door!\" The regulations only provided for one warning.","La troisième serrure cède. Devant toi, il y a trente ans d'armes bien graissées qui n'ont jamais servi. Derrière toi, il y a tout le bunker.¦The third lock gives. Behind it, thirty years of greased weapons that have never been fired. Behind you, the whole bunker.");
  Raw("BOCOFFR","Casier verrouille de l'armurerie",1,null,Locked(-30),LockTexts);
  Crowd("BOCARAV","Caravaniers du Tribut","Caravanier¦Caravaneer","Un caravanier. Il compte ses caisses, il te regarde, et il recompte ses caisses.¦A caravaneer. He counts his crates, then you, then his crates again.","Aux wagons !¦To the wagons!",6,Acts(6,null,null,destroy:"   if (("+Dsl.Sg("EMBUS")+" >= 1) and (source_obj != dude_obj)) then set_sfall_global(\""+Dsl.Key("MORTS")+"\", "+Dsl.Sg("MORTS")+" + 1);\n"),
   (Fall,L("Toute la Confrérie est morte ? On livre quand même. Les clients changent, mais la route reste la même.¦Brotherhood's dead? We still deliver. The customer changes, the road stays.")),
   ("("+Dsl.Sg("EMBUS")+" >= 1 and "+Dsl.Sg("RELAIS")+" != 8)",L("Ils nous ont tiré dessus pour vous atteindre, vous ! La prochaine fois, allez vous fâcher avec des gens plus loin !¦They came through us to get to you! Next time, make enemies somewhere else!")),
   ("("+Dsl.Sg("TOMBE")+" == 3 and random(1, 2) == 1)",L("J'ai des combinaisons bleues à quarante dollars, avec un numéro dans le dos. Celle du 14 est presque neuve, il y a juste un peu de terre.¦Blue jumpsuits, forty dollars. Numbered. Number 14's nearly new. Just a little dirt on it.")),
   (null,L("On livre à la Confrérie, et elle nous paie en protection. La protection, on ne l'a jamais vue. Les frais, si.¦We deliver to the Brotherhood. They pay in protection. Never seen the protection. Seen the price.","On est partis avec trois wagons, et les Coupe-Route en ont gardé un. Ils appellent ça un péage.¦Three wagons when we left. The Roadcutters kept one. They call it a toll.","La brahmine de gauche boite, et celle de droite aussi. Finalement, ça s'équilibre.¦The left brahmin limps. So does the right one. It evens out.","Touche pas aux caisses. Le dernier qui a essayé voyage avec nous, il est dans la troisième.¦Hands off the crates. The last one who touched is in the third.")));
  // Church-City: a stone church, tents, a well, and ten people who pray to a blue police box.
  MapScript("EGLISE","Carte de Church-City",0,"\nprocedure start;\nprocedure map_enter_p_proc;\nprocedure map_update_p_proc;\nprocedure day_light;\n\nprocedure start begin\nend\n\nprocedure map_enter_p_proc begin\n   if (map_first_run) then display_msg(mstr(100));\n   Check_Create_Car("+Gates.Car("EGLISE")+", 0)\n   call day_light;\nend\n\nprocedure map_update_p_proc begin\n   call day_light;\nend\n\nprocedure day_light begin\n   if (dude_elevation == 0) then begin\n      Lighting;\n   end else set_light_level(100);\nend\n","Church-City : une vieille abbaye noire, un puits, et des tentes tout autour. A travers un vitrail cassé, on aperçoit quelque chose de bleu.¦Church-City. An old black abbey, tents all around it, a well. Through a broken window, something blue.",NoVoice);
  Crowd("BOZELOT","Fideles de Church-City","Fidèle de la Cabine¦Faithful of the Box","Quelqu'un qui attend depuis très longtemps, et qui a l'air d'en être heureux.¦Somebody waiting. For a long time, and with a smile.","Il reviendra ! Et quand il reviendra, il te trouvera !¦He'll be back! He'll find you!",6,Acts(6,null,null),
   ("("+Dsl.Sg("CABINE")+" == 3)",L("Il paraît qu'il y a une piscine, à l'intérieur ! Je ne sais pas nager, mais j'y crois.¦There's a swimming pool. Inside. I can't swim, but I believe.")),
   ("("+Dsl.Sg("CABINE")+" == 2 and random(1, 2) == 1)",L("C'est plus petit dedans que dehors. Vous comprenez ? Il s'est fait tout petit, exprès pour nous.¦Smaller inside. He made himself small, for us.")),
   ("("+Dsl.Sg("DOCTEU")+" == 2 and random(1, 2) == 1)",L("Bonjour, Docteur ! ... Pardonnez-nous si on vous regarde. On n'a pas l'habitude de vous voir dehors.¦Doctor! ... Sorry. You're still outside. Takes some getting used to.")),
   ("("+Dsl.Sg("SEPT")+" == 3)",L("La Cabine a parlé ! Elle a dit \"bonjour\". On ne sait pas encore ce que ça veut dire, mais on l'étudie.¦It spoke! The Box! It said: hello. We don't know what it means. We're studying it.","La voix de la Cabine est celle d'une dame. On ne s'y attendait pas du tout, il a fallu changer les prières.¦It's a lady. We weren't expecting that. We've changed the prayers.")),
   ("("+Dsl.Sg("SEPT")+" == 4 and random(1, 2) == 1)",L("Quelqu'un nous écoute, dans la Cabine, pour de vrai ! Hier, on l'a entendu renifler.¦Somebody's listening to us. For real. Yesterday we heard a sniffle.")),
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
      give_exp_points(250);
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
         give_exp_points(400);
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
         give_exp_points(300);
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
         give_exp_points(300);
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
         give_exp_points(400);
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
  Crowd("BOSCRIV","Scribes du bunker","Scribe¦Scribe","Une robe de la Confrérie, avec de l'encre jusqu'aux coudes.¦A Brotherhood robe, with ink up to the elbows.","Pas les archives ! Tapez ailleurs !¦Not the archives! Hit something else!",7,Acts(7,null,Fall),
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
   if ((action_being_used == 9) and (global_var({CAGE}) < 2)) then begin
      script_overrides;
      display_msg(message_str(NAME, 102));
   end
end

procedure description_p_proc begin
   script_overrides;
   if (global_var({CAGE}) >= 2) then display_msg(message_str(NAME, 103));
   else display_msg(message_str(NAME, 100));
end
".Replace("{CAGE}",Dsl.G["CAGE"].ToString()),"Le portail de la cage. Il est fermé par un cadenas, et Malor porte la clé autour du cou.¦The gate of the pen. It's padlocked, and Malor wears the key around his neck.","Le cadenas tient bon. C'est Malor qui a la clé.¦The padlock holds. Malor has the key.","Au premier grincement, Malor se retourne et te regarde, sans un mot. Il va falloir régler ça avec lui.¦At the first squeak Malor turns around and looks at you, without a word. You'll have to settle this with him.","Le portail de la cage. Le cadenas pend, ouvert.¦The gate of the pen. The padlock hangs open.");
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
   "La porte du bunker est fermée. L'initié tient la clé contre lui et fait non de la tête, l'air vraiment désolé.¦The bunker door is locked. The initiate holds the key against his chest and shakes his head, looking genuinely sorry.","Ce n'est pas la serrure, le problème. Ce sont les quatre tourelles qui regardent tes mains.¦The lock isn't the problem. The four turrets watching your hands are.");
  Crowd("BORECAL","Les recales","Candidat recalé¦Failed candidate","Quelqu'un qui a répondu au hasard, devant un coffre. Depuis, il n'a plus de voix, et beaucoup de temps.¦Somebody who guessed, in front of a chest. He has had no voice ever since, and a lot of time.","...¦...",3,"procedure critter_p_proc begin\n   if ("+Dsl.Sg("EPREUV")+" == 3) then begin\n      if (obj_can_see_obj(self_obj, dude_obj) and (combat_is_initialized == 0)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n",
   (null,L("[Il écrit à la craie, sur une ardoise : LE DISQUE.]¦[He writes in chalk, on a slate: THE DISK.]")));
  foreach(var who in last7) Voice(who); last7.Clear();
 }
 /// Walks a few steps now and then, never far from where it started (local variable 0).
 const string Wander="procedure map_enter_p_proc begin\n   add_timer_event(self_obj, 10 * random(3, 15), 1);\nend\nprocedure timed_event_p_proc begin\n   if ((elevation(self_obj) == elevation(dude_obj)) and (combat_is_initialized == 0) and ((critter_state(self_obj) bwand 1) == 0)) then begin\n      if (local_var(0) == 0) then set_local_var(0, tile_num(self_obj));\n      reg_anim_func(2, self_obj);\n      reg_anim_func(1, 1);\n      if (tile_distance(tile_num(self_obj), local_var(0)) > 2) then reg_anim_obj_move_to_tile(self_obj, local_var(0), -1);\n      else reg_anim_obj_move_to_tile(self_obj, tile_num_in_direction(tile_num(self_obj), random(0, 5), random(1, 2)), -1);\n      reg_anim_func(3, 0);\n   end\n   add_timer_event(self_obj, 10 * random(8, 30), 1);\nend\n";
 static string Stroll(bool fights)=>(fights?"":Wander)+"procedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(6, 1);\nend\n"+(fights?"procedure critter_p_proc begin\n   if (map_var(6) == 1) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n":"");
 static void Things(){
  Raw("BOTRAPP","Trappe de l'abri",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

// GVAR 684 : 0 inconnue, 1 a explorer, 2 ouverte, 3 Basile sait.
procedure use_p_proc begin
   if (global_var(684) < 2) then begin
      script_overrides;
      if (global_var(684) == 0) then set_global_var(684, 1);
      display_msg(message_str(NAME, 101));
   end
end

procedure use_skill_on_p_proc begin
   if (global_var(684) < 2) then begin
      if ((action_being_used == 9) or (action_being_used == 13)) then begin
         script_overrides;
         if (is_success(roll_vs_skill(dude_obj, action_being_used, -30))) then begin
            set_global_var(684, 2);
            give_exp_points(150);
            display_msg(message_str(NAME, 102));
         end else display_msg(message_str(NAME, 103));
      end
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","Un puits cerclé d'acier bleu et jaune, avec une échelle. Sur le bord, le numéro 47 a été gratté, repeint, puis gratté de nouveau.¦A shaft ringed with blue and yellow steel, with a ladder. On the rim, the number 47 has been scratched off, painted back, and scratched off again.","Une grille ferme le puits, et elle est verrouillée de l'intérieur. Il y a un interphone, contre la paroi.¦A grate closes the shaft, locked from the inside. There's an intercom on the wall.","La serrure cède, avec un petit bruit vexé.¦The lock gives way with an offended little click.","La serrure tient bon. En dessous, quelqu'un tousse discrètement.¦The lock holds. Somebody below coughs discreetly.");
  Raw("BOPUITS","Puits du village",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_obj_on_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   if (global_var(677) == 1) then display_msg(message_str(NAME, 102));
   else display_msg(message_str(NAME, 101));
end

// La fiole du docteur Corbin.
procedure use_obj_on_p_proc begin
   variable what;
   what := obj_being_used_with;
   if (obj_pid(what) == {FIOLE}) then begin
      script_overrides;
      rm_obj_from_inven(dude_obj, what);
      destroy_object(what);
      set_global_var(677, 1);
      if (global_var(686) < 2) then set_global_var(686, 2);
      set_global_var(0, global_var(0) - 50);
      display_msg(message_str(NAME, 103));
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
   if ((global_var(686) == 1) and (get_sfall_global_int(""bocapteu"") == 0)) then display_msg(message_str(NAME, 104));
end

// Le capteur de Corbin, au fond du puits : on le bricole ici, et Corbin y croit ensuite.
procedure use_skill_on_p_proc begin
   variable today;
   if ((action_being_used == 13) and (global_var(686) == 1) and (get_sfall_global_int(""bocapteu"") == 0)) then begin
      script_overrides;
      today := game_time / 864000;
      if (get_sfall_global_int(""bocaptjo"") == today + 1) then display_msg(message_str(NAME, 107));
      else if (is_success(roll_vs_skill(dude_obj, 13, -10))) then begin
         set_sfall_global(""bocapteu"", 1);
         display_msg(message_str(NAME, 105));
      end
      else begin
         set_sfall_global(""bocaptjo"", today + 1);
         display_msg(message_str(NAME, 106));
      end
   end
end
".Replace("{FIOLE}",Dsl.Items["FIOLE"].ToString()),"Le puits de Dernier Boulon. Quelqu'un a gravé \"Bonne eau\" sur la margelle, et quelqu'un d'autre a ajouté \"Bof\".¦Last Bolt's well. Someone has carved \"Good water\" on the rim. Someone else has carved \"Meh\".","L'eau est fraîche. Elle laisse un arrière-goût de métal, et une drôle de bonne humeur.¦The water is cool, with an aftertaste of metal and good cheer.","Tu bois. Tout va bien, et tout ira toujours bien. Tu te demandes pourquoi tu étais en colère, et bientôt tu ne te le demandes même plus.¦You drink. Everything is fine. Everything will always be fine. You wonder why you were angry, then why you were wondering.","Tu vides la fiole dans le puits. L'eau devient bleue pendant une seconde, puis redevient de l'eau. Un oiseau se pose sur la margelle, et il oublie de repartir.¦You empty the vial. The water turns blue for a second, then turns back into water. A bird lands on the rim and forgets to leave.","Au fond, sous l'eau, une petite lumière rouge clignote. Ce doit être le capteur dont Corbin a parlé. En s'y connaissant un peu en réparation, on pourrait lui faire dire autre chose.¦At the bottom, under the water, a little red light is blinking. That must be the sensor Corbin mentioned. Somebody with a knack for repairs could make it say something else.","Tu remontes le capteur au bout de sa chaîne, tu croises deux fils, et la lumière passe au vert. Corbin croira que la fiole est dans le puits.¦You haul the sensor up on its chain and cross two wires, and the light turns green. Corbin will believe the vial is in the well.","Le capteur te glisse des mains et retombe au fond. La lumière est toujours rouge. L'eau est trop trouble, maintenant : tu réessaieras demain.¦The sensor slips out of your hands and drops back to the bottom. The light is still red. The water's too muddy now: try again tomorrow.","L'eau est encore trouble. Il faut attendre demain.¦The water is still muddy. Wait until tomorrow.");
  Raw("BOARCHI","Armoire des archives",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_skill_on_p_proc;
procedure description_p_proc;

procedure start begin
end

// Variable de carte 8 : l'armoire est ouverte.
procedure use_p_proc begin
   if (map_var(8) == 0) then begin
      if (obj_is_carrying_obj_pid(dude_obj, {CLE}) > 0) then begin
         set_map_var(8, 1);
         set_global_var(670, 1);
         display_msg(message_str(NAME, 102));
      end else begin
         script_overrides;
         display_msg(message_str(NAME, 101));
      end
   end
end

procedure use_skill_on_p_proc begin
   if ((map_var(8) == 0) and (action_being_used == 9)) then begin
      script_overrides;
      if (is_success(roll_vs_skill(dude_obj, 9, -20))) then begin
         set_map_var(8, 1);
         set_global_var(670, 1);
         give_exp_points(100);
         display_msg(message_str(NAME, 102));
      end else display_msg(message_str(NAME, 103));
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
".Replace("{CLE}",Dsl.Items["CLE"].ToString()),"Une armoire fermée à clé. L'étiquette dit : \"Il n'y a rien ici. Merci de ne pas insister.\"¦A locked cabinet. The label says: \"Nothing. Please don't insist.\"","C'est fermé à clé.¦It's locked.","L'armoire s'ouvre. A l'intérieur, il y a beaucoup de poussière et un seul dossier.¦The cabinet opens. There's a lot of dust and a single file.","Le crochet glisse. Cette serrure en a vu d'autres.¦The pick slips. This lock has seen worse.");
  Raw("BOCALEN","Planning des Imprevus",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Le planning : \"Lundi, Dernier Boulon (rats). Mardi, Vis-à-Vis côté impair, payé par le côté pair. Mercredi, l'inverse. Jeudi, réunion. Vendredi, incendie (reporté, pluie).\"¦The schedule: \"Monday, Last Bolt (rats). Tuesday, Loggerheads, Odd side, paid by the Even side. Wednesday, vice versa. Thursday, meeting. Friday, fire (postponed, rain).\"");
  Raw("BOAFFIC","Affiches de Vis-a-Vis",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if (tile_num(self_obj) < 20800) then display_msg(message_str(NAME, 100));\n   else display_msg(message_str(NAME, 101));\nend\n","Côté pair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\"¦Even side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\"","Côté impair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\" C'est la même écriture.¦Odd side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\" The handwriting is the same.");
  Raw("BOCHAPO","Caisses de chapeaux",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Des caisses, jusqu'au plafond : \"Vault-Tec. Chapeaux de fête coniques, x 4 000\".¦Crates, up to the ceiling: \"Vault-Tec. Conical party hats, x 4,000\".");
  Raw("BOCROIX","Tombes de Bonne-Entente",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 7)));\nend\n","\"Berthe. Elle chantait faux et fort.\"¦\"Bertha. She sang loud, and off-key.\"","\"Petit Paul. Il avait trouvé le micro.\"¦\"Little Paul. He was the one who found the microphone.\"","\"Ignace. Me devait douze dollars. C'est oublié.\"¦\"Ignatius. Owed me twelve dollars. Forgiven.\"","\"Clémence. Faisait le pain.\"¦\"Clemence. Made the bread.\"","\"Le vieux Tom. Il laissait sa porte ouverte.\"¦\"Old Tom. Never locked his door.\"","\"Léonie et Jules. On n'a pas voulu les séparer.\"¦\"Leonie and Jules. Didn't seem right to part them.\"","\"Augustine. M'appelait son ami.\"¦\"Augustine. Used to call me her friend.\"");
  Raw("BOTROU","Trous des Rivets",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if ((global_var(654) == 5) or (global_var(654) == 3)) then display_msg(message_str(NAME, 103));\n   else display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 3)));\nend\n","\"Raymond. Parti trop tôt.\" Le trou est vide. Raymond est parti deux fois.¦\"Raymond. Gone too soon.\" The hole is empty. Raymond left twice.","\"Ici repose Tobias.\" Non.¦\"Here lies Tobias.\" No, he doesn't.","\"A notre mère, pour toujours.\" Il y a des traces de brouette.¦\"To our mother, forever.\" There are wheelbarrow tracks.","La terre est bien tassée. Il y a vraiment quelqu'un dessous, et Anselme a l'air content.¦The earth is packed down. There's somebody under it, and Anselme looks pleased.");
  Raw("BOTOMBE","Tombes de Bonne-Entente",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_obj_on_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 101));
end

procedure use_obj_on_p_proc begin
   script_overrides;
   if (obj_pid(obj_being_used_with) == 289) then begin
      set_global_var(0, global_var(0) - 5);
      display_msg(message_str(NAME, 102));
   end else display_msg(message_str(NAME, 101));
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","La terre est tassée avec soin. Quelqu'un vient y balayer les feuilles.¦The earth has been carefully packed down. Somebody comes here to sweep the leaves.","Tu regardes la tombe. Elle ne te demande aucun service, ce qui est rare, par ici.¦You look at the grave. It asks nothing of you, which is rare.","Tu donnes deux coups de pelle. En dessous, il y a exactement ce à quoi tu pensais. Tu rebouches le trou en sifflotant, pour te donner une contenance.¦You dig for a minute. Underneath is exactly what you thought. You fill the hole back in and whistle a little, to look natural.");
 }
 /// A map script on the headers of the Restoration Project.
 /// Anselme's wheelbarrow and the broken pump. A new game has them on the map; a street already visited gets them once from the map script, whose script numbers come from gl_boulon.
 static readonly (int x,int y) BarrowAt=(92,52), PumpAt=(111,128);
 /// Mister Pradel, whom Ginette points at: one of the nameless ghouls at the back of the bar becomes him in a town already visited.
 static readonly (int x,int y,int pid) PradelAt=(121,86,159);
 /// The two ladies of the bars, for a game where the bar was already seen.
 public static readonly (int x,int y,int pid) VioletteAt=(136,83,66), LolaAt=(124,112,93);
 static string Lady(string flag,string sid,(int x,int y,int pid) a,string art=null)=>"   if (get_sfall_global_int(\""+flag+"\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\""+flag+"\", 1);\n      else if (get_sfall_global_int(\""+sid+"\") > 0) then begin\n         set_sfall_global(\""+flag+"\", 1);\n         if (create_object_sid("+(1<<24|a.pid)+", "+BuildingGeometry.Tile(a.x,a.y)+", 0, get_sfall_global_int(\""+sid+"\")) == 0) then debug_msg(\"no lady\");\n         if (tile_contains_pid_obj("+BuildingGeometry.Tile(a.x,a.y)+", 0, "+(1<<24|a.pid)+") != 0) then critter_add_trait(tile_contains_pid_obj("+BuildingGeometry.Tile(a.x,a.y)+", 0, "+(1<<24|a.pid)+"), 1, 6, 234);\n"+(art==null||Make.Dry?"":"         if (tile_contains_pid_obj("+BuildingGeometry.Tile(a.x,a.y)+", 0, "+(1<<24|a.pid)+") != 0) then art_change_fid_num(tile_contains_pid_obj("+BuildingGeometry.Tile(a.x,a.y)+", 0, "+(1<<24|a.pid)+"), "+ArtOf(art)+");\n")+"      end\n   end\n";
 static string Regular(){ int t=BuildingGeometry.Tile(PradelAt.x,PradelAt.y); string pid=(1<<24|PradelAt.pid).ToString(), at="tile_contains_pid_obj("+t+", 0, "+pid+")"; return "   if (get_sfall_global_int(\"bopradfa\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\"bopradfa\", 1);\n      else if (get_sfall_global_int(\"boprasid\") > 0) then begin\n         set_sfall_global(\"bopradfa\", 1);\n         if ("+at+" != 0) then destroy_object("+at+");\n         if (create_object_sid("+pid+", "+t+", 0, get_sfall_global_int(\"boprasid\")) == 0) then debug_msg(\"no Pradel\");\n         if ("+at+" != 0) then critter_add_trait("+at+", 1, 6, 234);\n      end\n   end\n"; }
 /// A gate for a pen that had a hole in its fence, in a place already visited.
 static string PenGate(string flag,int x,int y,string sid)=>"   if (get_sfall_global_int(\""+flag+"\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\""+flag+"\", 1);\n      else if ("+sid+" != 0) then begin\n         set_sfall_global(\""+flag+"\", 1);\n         if (create_object_sid("+(2<<24|77)+", "+BuildingGeometry.Tile(x,y)+", 0, "+sid+") == 0) then debug_msg(\"no gate\");\n      end\n   end\n";
 /// Furniture that hid a door, moved in a place already visited, with the unseen blocks it stands on (level, scenery, old x, y, new x, y, blocks from its hex). The step in x is even, so the hexes keep their shape.
 static readonly (int,int)[] Shelf={(1,1),(-1,1),(-1,0),(1,0),(2,0),(-2,0),(-2,-1),(3,0)};
 static readonly Dictionary<string,(int e,int pid,int x,int y,int nx,int ny,(int x,int y)[] blocks)[]> Shifts=new Dictionary<string,(int,int,int,int,int,int,(int,int)[])[]>{
  ["BUNKER"]=new[]{(1,11,122,106,124,106,new[]{(1,-2),(-1,-2),(0,-1),(1,-1),(-1,-1)}),(1,190,81,105,75,113,new[]{(-2,0),(-1,1),(0,1),(-3,1),(-2,1)}),(1,2320,98,106,104,106,Shelf),(2,2320,81,106,85,106,Shelf),(2,2320,75,106,73,111,Shelf)},
  ["NEUFCENT"]=new[]{(0,402,124,73,130,73,new (int,int)[0])}, ["RIVETS"]=new (int,int,int,int,int,int,(int,int)[])[0], ["BOULON2"]=new (int,int,int,int,int,int,(int,int)[])[0] };
 static readonly (int pid,int x,int y)[] Presses={(588,116,92),(588,108,92),(589,118,93),(589,110,93)};
 /// The furniture of postes.txt, for a game where the map was already seen.
 static string Posted(string map){ var all=Stage.All.Where(p=>p.Map==map&&p.Pid>0).ToList(); if(all.Count==0) return ""; string flag="\"bopst"+map.Substring(0,3).ToLowerInvariant()+"\""; var sb=new StringBuilder("   if (get_sfall_global_int("+flag+") == 0) then begin\n      set_sfall_global("+flag+", 1);\n      if (not map_first_run) then begin\n"); foreach(var p in all.Where(p=>p.Cut)){ int from=BuildingGeometry.Tile(p.X,p.Y); string at=from+", "+p.E+", "+p.Pid; sb.Append("         if (tile_contains_pid_obj("+at+") != 0) then begin\n"); if(p.Shift) sb.Append("            move_to(tile_contains_pid_obj("+at+"), "+BuildingGeometry.Tile(p.Nx,p.Ny)+", "+p.E+");\n"); else sb.Append("            destroy_object(tile_contains_pid_obj("+at+"));\n");
   if(p.Pid>>24==2){ foreach(int h in Hexes(p.Pid&0xffffff,from)) foreach(int b in new[]{67,344}) sb.Append("            if (tile_contains_pid_obj("+h+", "+p.E+", "+(2<<24|b)+") != 0) then destroy_object(tile_contains_pid_obj("+h+", "+p.E+", "+(2<<24|b)+"));\n"); if(p.Shift) foreach(int h in Hexes(p.Pid&0xffffff,BuildingGeometry.Tile(p.Nx,p.Ny))) sb.Append("            if (create_object_sid("+(2<<24|67)+", "+h+", "+p.E+", -1) == 0) then debug_msg(\"no object\");\n"); } sb.Append("         end\n"); }
  foreach(var p in all.Where(p=>p.Off&&!p.Cut)){ string at=BuildingGeometry.Tile(p.X,p.Y)+", "+p.E+", "+p.Pid; sb.Append("         if (tile_contains_pid_obj("+at+") != 0) then destroy_object(tile_contains_pid_obj("+at+"));\n"); } foreach(var p in all.Where(p=>!p.Off&&!p.Shift)) New(sb,p.Pid,p.E,p.X,p.Y,p.Flat); return sb+"      end\n   end\n"; }
 static string Tidy(string map){ if(!Shifts.TryGetValue(map,out var all)) return ""; string flag="\"botid"+map.Substring(0,3).ToLowerInvariant()+"\""; var sb=new StringBuilder("   if (get_sfall_global_int("+flag+") == 0) then begin\n      set_sfall_global("+flag+", 1);\n      if (not map_first_run) then begin\n");
  void Go(int pid,int e,int x,int y,int nx,int ny){ string o="tile_contains_pid_obj("+BuildingGeometry.Tile(x,y)+", "+e+", "+(2<<24|pid)+")"; sb.Append("         if ("+o+" != 0) then move_to("+o+", "+BuildingGeometry.Tile(nx,ny)+", "+e+");\n"); }
  void Gone(int pid,int e,int x,int y){ string o="tile_contains_pid_obj("+BuildingGeometry.Tile(x,y)+", "+e+", "+(2<<24|pid)+")"; sb.Append("         if ("+o+" != 0) then destroy_object("+o+");\n"); }
  void Whole(int pid,int e,int x,int y){ Gone(pid,e,x,y); foreach(int h in Hexes(pid,BuildingGeometry.Tile(x,y))) Gone(67,e,BuildingGeometry.Hx(h),BuildingGeometry.Hy(h)); }
  if(map=="BUNKER"){ foreach(int e in new[]{1,2}) foreach(int x in new[]{93,110}) Gone(160,e,x,74); Whole(11,1,97,74); Whole(404,2,101,106); Whole(585,2,118,116); Whole(1651,2,127,117); New(sb,11,2,105,106,false); foreach(var (pid,x,y) in Quarters.Engines) New(sb,pid,2,x,y,false); }
  if(map=="RIVETS"){ Whole(220,0,86,117); } if(map=="BOULON2"){ foreach(var (p,x,y) in Presses){ string at="tile_contains_pid_obj("+BuildingGeometry.Tile(x,y)+", 0, "+(2<<24|p)+")"; sb.Append("         if ("+at+" != 0) then begin\n            destroy_object("+at+");\n            if (create_object_sid("+(2<<24|p)+", "+BuildingGeometry.Tile(x,y)+", 0, get_sfall_global_int(\"bopresid\")) == 0) then debug_msg(\"no press\");\n         end\n"); } Whole(572,0,129,91); Gone(2324,0,129,91); Whole(398,0,130,86); }
  foreach(var z in all){ Go(z.pid,z.e,z.x,z.y,z.nx,z.ny); foreach(var (bx,by) in z.blocks) Go(67,z.e,z.x+bx,z.y+by,z.nx+bx,z.ny+by); } if(map=="BUNKER") foreach(var (e,list,flat) in new[]{(1,Quarters.LiftOne,false),(1,Quarters.LiftOneFlat,true),(2,Quarters.LiftTwo,false),(2,Quarters.LiftTwoFlat,true)}) foreach(var (pid,x,y) in list) New(sb,pid,e,x,y,flat);
  if(map=="BUNKER") foreach(var (e,pid,x,y) in new[]{(1,65,97,117),(2,63,121,113)}){ string o="tile_contains_pid_obj("+BuildingGeometry.Tile(x,y)+", "+e+", "+(1<<24|pid)+")"; sb.Append("         if (("+o+" != 0) and (get_sfall_global_int(\"boscrsid\") > 0)) then set_script("+o+", get_sfall_global_int(\"boscrsid\"));\n"); }
  return sb+"      end\n   end\n"; }
 /// A piece of furniture made by the map script, with the blocks the editor would lay round it.
 static void New(StringBuilder sb,int pid,int e,int x,int y,bool flat){ int t=BuildingGeometry.Tile(x,y); string Make1(int p,int h)=>"         if (create_object_sid("+(p>>24==0?2<<24|p:p)+", "+h+", "+e+", -1) == 0) then debug_msg(\"no object\");\n"; sb.Append(Make1(pid,t));
  if(!flat) foreach(int h in Hexes(pid,t)) if(BuildingGeometry.Hy(h)>72) sb.Append(Make1(67,h)); }
 static List<int> Hexes(int pid,int t){ if(Dry||!T.Db.TryGet(2<<24|pid,out var p)) return new List<int>(); if(bare==null) bare=T.Map("DESERT3.MAP"); return SceneryBlockers.Hexes(MapObjectFactory.CreateFromProto(bare,p,t,0,0,false),T.Db,T.Art,out _).Distinct().ToList(); }
 static FalloutMap bare;
 public static readonly (int x,int y) ChestAt=(131,84);
 /// The chest of the trial, for a game where Harmony was already seen.
 static string Chest(string flag,int x,int y)=>"   if (get_sfall_global_int(\""+flag+"\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\""+flag+"\", 1);\n      else if (get_sfall_global_int(\"bocofsid\") > 0) then begin\n         set_sfall_global(\""+flag+"\", 1);\n         if (create_object_sid(128, "+BuildingGeometry.Tile(x,y)+", 0, get_sfall_global_int(\"bocofsid\")) == 0) then debug_msg(\"no chest\");\n      end\n   end\n";
 /// The bunker: whoever already had business inside keeps the door; the door gets its script in an older game; with the disk in hand, the failed candidates are waiting on the way.
 static string Trial(){ string e=Dsl.Sg("EPREUV"),d=(2<<24|18).ToString(); int door=BuildingGeometry.Tile(99,95); var sb=new StringBuilder("   if (("+e+" < 4) and ((global_var(644) > 0) or (global_var(645) > 0) or (global_var(638) > 0) or ("+Dsl.Sg("ACCRE")+" > 0) or ("+Dsl.Sg("GRILLE")+" > 0) or ("+Dsl.Sg("ENTRA")+" > 0) or (global_var(694) == 5) or (global_var(672) == 8))) then set_sfall_global(\""+Dsl.Key("EPREUV")+"\", 4);\n");
  sb.Append("   if (get_sfall_global_int(\"bodoobun\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\"bodoobun\", 1);\n      else if (get_sfall_global_int(\"bodoosid\") > 0) then begin\n         set_sfall_global(\"bodoobun\", 1);\n         if (tile_contains_pid_obj("+door+", 0, "+d+") != 0) then destroy_object(tile_contains_pid_obj("+door+", 0, "+d+"));\n         if (create_object_sid("+d+", "+door+", 0, get_sfall_global_int(\"bodoosid\")) == 0) then debug_msg(\"no door\");\n      end\n   end\n");
  // Their strength follows the player's level: a fight at any point of the game.
  sb.Append("   if (("+e+" == 3) and (get_sfall_global_int(\"borecbun\") == 0) and (get_sfall_global_int(\"borecsid\") > 0)) then begin\n      set_sfall_global(\"borecbun\", 1);\n"); foreach(var (x,y,gun,ammo) in new[]{(64,106,23,35),(66,110,94,0),(70,107,23,35),(68,113,115,0)}) sb.Append("      bo_foe := create_object_sid("+(1<<24|47)+", "+BuildingGeometry.Tile(x,y)+", 0, get_sfall_global_int(\"borecsid\"));\n      if (bo_foe != 0) then call bo_arm("+gun+");\n"); sb.Append("   end\n"); return sb.ToString(); }
 const string Armed="variable bo_foe;\nprocedure bo_arm(variable gun) begin\n   variable it;\n   variable hp;\n   hp := 40 + (9 * get_pc_stat(1));\n   set_critter_extra_stat(bo_foe, 7, hp);\n   critter_heal(bo_foe, hp + 200);\n   set_critter_extra_stat(bo_foe, 8, get_pc_stat(1) / 6);\n   it := create_object_sid(gun, 0, 0, -1);\n   add_obj_to_inven(bo_foe, it);\n   wield_obj_critter(bo_foe, it);\n   critter_add_trait(bo_foe, 1, 6, 237);\nend\n";
 static string Street(){ int b=BuildingGeometry.Tile(BarrowAt.x,BarrowAt.y), p=BuildingGeometry.Tile(PumpAt.x,PumpAt.y); string pid=(2<<24|368).ToString(); return "   if (get_sfall_global_int(\"borivfai\") == 0) then begin\n      if (map_first_run) then set_sfall_global(\"borivfai\", 1);\n      else if (get_sfall_global_int(\"bobrosid\") > 0) then begin\n         set_sfall_global(\"borivfai\", 1);\n         if (tile_contains_pid_obj("+b+", 0, "+pid+") != 0) then destroy_object(tile_contains_pid_obj("+b+", 0, "+pid+"));\n         if (create_object_sid("+pid+", "+b+", 0, get_sfall_global_int(\"bobrosid\")) == 0) then debug_msg(\"no barrow\");\n         if (create_object_sid("+(2<<24|904)+", "+p+", 0, get_sfall_global_int(\"bopomsid\")) == 0) then debug_msg(\"no pump\");\n      end\n   end\n"; }
 /// Scenery the game only lets you look at: a click never reaches its script unless the prototype carries the "use" flag (0x800). Given at run time, so that a map already visited gets it too.
 /// The flag belongs to the prototype, not to one object: it is given for the map one enters and taken back for the others, so that the same scenery elsewhere stays what it was.
 public static readonly Dictionary<string,int[]> HandsOf=new Dictionary<string,int[]>{ ["ABRI47"]=new[]{55,56,171,173,421,553}, ["BOULON2"]=new[]{171,197,383,588,589,656}, ["RIVETS"]=new[]{368,383,904}, ["PROVID"]=new[]{450,1820}, ["BUNKER"]=new[]{18,38,77,383}, ["ZERO"]=new[]{77,450}, ["VISAVIS"]=new[]{383}, ["RELAIS"]=new[]{383}, ["EGLISE"]=new[]{383}, ["NEUFCENT"]=new[]{450}, ["PASENC"]=new[]{450}, ["BONENT"]=new[]{450} };
 public static readonly HashSet<int> Hands=new HashSet<int>(HandsOf.Values.SelectMany(z=>z)); static readonly int[] OnlyLooked={38,55,56,171,173,368,383,450,588,589,553,656,904};
 public static string Usable(string pad,string map){ HandsOf.TryGetValue(map,out var here); here=here??new int[0]; string P(int n)=>(2<<24|n).ToString(); return string.Concat(here.Select(n=>pad+"set_proto_data("+P(n)+", 24, get_proto_data("+P(n)+", 24) bwor 2048);\n"))+string.Concat(OnlyLooked.Where(n=>!here.Contains(n)).Select(n=>pad+"set_proto_data("+P(n)+", 24, get_proto_data("+P(n)+", 24) bwand (bwnot 2048));\n")); }
 /// Every well answers when it is used. In a place already visited the old one is replaced, once, by one that has the script.
 static readonly Dictionary<string,(int x,int y,int pid)> Wells=new Dictionary<string,(int,int,int)>{ ["RIVETS"]=(118,132,383), ["VISAVIS"]=(132,103,383), ["RELAIS"]=(100,110,383), ["BUNKER"]=(102,120,383), ["EGLISE"]=(86,120,383), ["NEUFCENT"]=(134,106,450), ["PROVID"]=(95,94,450), ["PASENC"]=(86,112,450), ["BONENT"]=(110,117,450), ["ZERO"]=(76,136,450) };
 /// The well of the Zero is caught in its rocks: one hex of unseen blocks is opened on its left.
 public static readonly (int x,int y) WellDoor=(75,136);
 static string Drink(string map){ if(!Wells.TryGetValue(map,out var w)) return ""; int t=BuildingGeometry.Tile(w.x,w.y); string pid=(2<<24|w.pid).ToString(), sid="get_sfall_global_int(\"bopui"+(map=="ZERO"?"zid":"sid")+"\")", open=""; if(map=="ZERO"){ int g=BuildingGeometry.Tile(WellDoor.x,WellDoor.y); foreach(int k in new[]{67,67,67,344,344}) open+="         if (tile_contains_pid_obj("+g+", 0, "+(2<<24|k)+") != 0) then destroy_object(tile_contains_pid_obj("+g+", 0, "+(2<<24|k)+"));\n"; } string flag="\"bowel"+map.Substring(0,3).ToLowerInvariant()+"\"", at="tile_contains_pid_obj("+t+", 0, "+pid+")"; return "   if (get_sfall_global_int("+flag+") == 0) then begin\n      if (map_first_run) then set_sfall_global("+flag+", 1);\n      else if (("+sid+" > 0) and ("+at+" != 0)) then begin\n         set_sfall_global("+flag+", 1);\n         destroy_object("+at+");\n"+open+"         if (create_object_sid("+pid+", "+t+", 0, "+sid+") == 0) then debug_msg(\"no well\");\n      end\n   end\n"; }
 static (float x0,float y0,float x1,float y1) Box(MapObject o){ var f=T.Art.GetObjectFrame(o.Fid,o.Rotation,0); MapScenePainter.HexCenter(o.Tile,out float x,out float y); if(f==null) return (x,y,x,y); return (x-f.Width/2f,y-f.Height,x+f.Width/2f,y); }
 /// Whatever hides a door on the screen: a picture that stands in front of it and covers more than a quarter of its width and height.
 public static void DoorsSeen(FalloutMap m,string name){ for(int e=0;e<3;e++) foreach(var d in m.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))){ var D=Box(d); foreach(var o in m.Objects[e].Where(o=>o!=d&&o.Tile>=0&&(o.Pid>>24==0||o.Pid>>24==2)&&!BuildingTemplate.IsDoor(T.Db,o.Pid)&&!BuildingTemplate.IsBlocker(T.Db,o.Pid))){ var b=Box(o); if(b.y1<=D.y1||b.y1>D.y1+110) continue; float w=Math.Min(b.x1,D.x1)-Math.Max(b.x0,D.x0),h=Math.Min(b.y1,D.y1)-Math.Max(b.y0,D.y0); float dw=D.x1-D.x0,dh=D.y1-D.y0; if(dw<=0||dh<=0||w<dw*.25f||h<dh*.3f) continue;
   Console.WriteLine($"PORTE CACHEE {name} {e} porte {BuildingGeometry.Hx(d.Tile)},{BuildingGeometry.Hy(d.Tile)} : {o.Pid>>24}:{o.Pid&0xffffff} {Town.Art(o)} @{BuildingGeometry.Hx(o.Tile)},{BuildingGeometry.Hy(o.Tile)} largeur {100*w/dw:0} % hauteur {100*h/dh:0} %"); } } }
 /// The player must be able to stand next to a thing to use it: a free hex beside it, in ground large enough to be the walkable part of the level.
 public static bool Touch(FalloutMap m,int e,int tile){ var b=CaveCheck.Blocked(m,e,T.Db); foreach(var o in m.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); if(e==m.EnteringElevation){ var w=CaveCheck.Walk(m.EnteringTile,b); return HexLattice.Ring1(tile).Any(w.Contains); } return HexLattice.Ring1(tile).Any(t=>!b.Contains(t)&&CaveCheck.Walk(t,b).Count>150); }
 /// Every piece of scenery whose script answers to "use" must be one the player can click.
 public static void CheckUsable(FalloutMap m,string name){ foreach(var list in m.Objects) foreach(var o in list.Where(o=>o.Pid>>24==2&&o.ScriptIndex>=0)){
   string f="work/game/scripts_src/"+T.Db.ScriptNames[o.ScriptIndex].Split('.')[0].Trim()+".ssl"; if(!File.Exists(Paths.Full(f))||!File.ReadAllText(Paths.Full(f)).Contains("use_p_proc begin")||!T.Db.TryGet(o.Pid,out var p)) continue;
   byte[] raw=T.Vfs.ReadFile("proto/scenery/"+p.FileName); if((raw[26]&8)==0&&!(HandsOf.TryGetValue(name.ToUpperInvariant(),out var h)&&h.Contains(o.Pid&0xffffff))||!Touch(m,m.Objects.ToList().IndexOf(list),o.Tile)) Say("!!! PAS UTILISABLE "+name+" "+(o.Pid&0xffffff)+" "+f); } }
 static void MapScript(string name,string about,int locals,string body,params string[] texts){ body=body.Replace("\r",""); if(name=="BUNKER"){ int up=body.IndexOf("procedure map_enter_p_proc begin\n"); if(up<0) throw new Exception("bunker map script"); body=body.Insert(up,Armed); } if(body.Contains("procedure map_enter_p_proc begin\n")) body=body.Replace("procedure map_enter_p_proc begin\n","procedure map_enter_p_proc begin\n"+Dsl.FollowAll()+Fame.Enter(name)+Usable("   ",name)+Posted(name)+Drink(name)+(name=="RIVETS"?Street()+Lady("bololafa","bololsid",LolaAt):name=="NEUFCENT"?Regular()+Lady("boviolfa","boviosid",VioletteAt,Ghoul.Name):name=="ZERO"?PenGate("bogatzer",104,124,"get_sfall_global_int(\"boporsid\")"):name=="BUNKER"?(Trial()+PenGate("bogatbun",86,118,"-1")):name=="BONENT"?Chest("bocofbon",ChestAt.x,ChestAt.y):"")+Tidy(name)); else Say("NO map_enter in "+name); int me=Register(name,about,locals,null); Compile(name,("/* "+name+" - "+about+". Se compile avec les en-tetes du Restoration Project. */\n#define SCRIPT_REALNAME \""+name.ToLowerInvariant()+"\"\n#include \""+RpuHeaders+"/define.h\"\n#include \""+RpuHeaders+"/updatmap.h\"\n#define NAME ("+(me+1)+")   // ligne dans scripts.lst\n#include \""+RpuHeaders+"/command.h\"\n"+body).Replace("\r","").Replace("\n","\r\n")); var md=DialogueDocument.CreateNew(name+".MSG"); md.Entries.Clear(); for(int i=0;i<texts.Length;i++) md.Entries.Add(new DialogueEntry{Id=100+i,Text=texts[i]}); Text(name,md); }
/// The endings have no voice: without subtitles they are only pictures. Said once, when a story has just ended.
 public const string NoVoice="Les fins de cette histoire n'ont pas de voix. Pour pouvoir les lire à la fin du jeu, active les sous-titres dans les préférences.¦This story's endings have no voices. To read them when the game ends, turn on subtitles in the preferences.";
 public const string Once="   if ((global_var(685) >= 10) and (global_var(647) == 0)) then begin\n      set_global_var(647, 1);\n      if (get_ini_setting(\"fallout2.cfg|preferences|subtitles\") == 0) then display_msg(mstr(101));\n   end\n"+World;
 /// The vault no longer sends anything, and the errands of the dead are over: said at the door of every map.
 /// The men with the rope: they come to the Zero two days after Gedeon has made his count, and leave when they are talked, cut or bitten out of it.
 static string NoRope=>"(("+Dsl.Sg("COMPTE")+" < 2) or ("+Dsl.Sg("CORDES")+" == 2) or ("+Dsl.Sg("CORDES")+" == 4) or (((game_time / 864000) - "+Dsl.Sg("JEUDI")+") < 2))";
 static string Ropes(string destroy)=>Acts(4,NoRope,null,destroy,"   if ("+NoRope+") then call bo_state;\n");
 const string World="   if ((global_var(685) == 12) or (global_var(685) == 14) or (global_var(685) == 15) or (global_var(685) == 16) or (global_var(685) == 19)) then begin\n      if ((global_var(669) >= 1) and (global_var(669) < 5)) then begin\n         set_global_var(669, 5);\n         set_global_var(657, game_time / 864000);\n      end\n   end\n   if ((global_var(685) == 14) or (global_var(672) == 3) or (global_var(672) == 8)) then begin\n      if (global_var(686) == 2) then set_global_var(686, 4);\n      if (global_var(687) == 1) then set_global_var(687, 4);\n      if (global_var(689) == 1) then set_global_var(689, 2);\n      if ((global_var(640) == 2) or (global_var(640) == 3) or (global_var(640) == 5)) then set_global_var(640, 6);\n   end\n   if ((global_var(685) == 14) or (global_var(685) == 19)) then begin\n      if ((global_var(690) == 1) or (global_var(690) == 2)) then set_global_var(690, 4);\n      if ((global_var(662) == 1) or (global_var(662) == 2)) then set_global_var(662, 5);\n      if ((global_var(688) == 1) or (global_var(688) == 2)) then set_global_var(688, 4);\n      if (global_var(663) == 1) then set_global_var(663, 5);\n   end\n   if ((global_var(685) == 14) or (global_var(685) == 15) or (global_var(685) == 19)) then begin\n      if (((global_var(668) == 1) or (global_var(668) == 2)) and ((global_var(691) < 2) or (global_var(691) == 4))) then set_global_var(668, 6);\n      if (global_var(691) == 1) then set_global_var(691, 4);\n   end\n";
 static void MapScripts(){
  MapScript("ABRI47","Carte de l'Abri 47",0,@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure day_light;
procedure welcome;

procedure start begin
end

// Une partie ou l'abri est deja visite garde ses anciens gardes : celui qui est le plus pres de la grande porte recoit le script d'accueil (sfall).
procedure welcome begin
   variable list;
   variable n;
   variable who;
   variable best := 0;
   variable near := 16;
   variable sid;
   sid := get_sfall_global_int(""boaccsid"");   // son numero dans scripts.lst, donne par gl_boulon
   if (sid == 0) then return;
   if ((get_sfall_global_int(""boaccue2"") == 1) or (map_first_run)) then begin
      set_sfall_global(""boaccue2"", 1);
      return;
   end
   set_sfall_global(""boaccue2"", 1);
   list := list_as_array(0);
   n := 0;
   while (n < len_array(list)) do begin
      who := get_array(list, n);
      if ((obj_pid(who) == 16777287) and (elevation(who) == 0) and ((critter_state(who) bwand 1) == 0)) then begin
         if (get_script(who) == sid) then near := 0;
         else if (tile_distance(tile_num(who), 17695) < near) then begin
            near := tile_distance(tile_num(who), 17695);
            best := who;
         end
      end
      n := n + 1;
   end
   if ((near > 0) and (best != 0)) then set_script(best, sid);
end

procedure day_light begin
   if ((global_var(685) == 14) or (global_var(672) == 3) or (global_var(672) == 8) or ((map_var(10) == 1) and (dude_elevation == 2))) then set_light_level(45);
   else set_light_level(100);
   // Des que l'on connait la grande porte, l'abri est une entree du plan de Dernier Boulon.
   mark_area_known(1, cur_map_index, 1);
end

procedure map_enter_p_proc begin
   if (map_first_run) then display_msg(mstr(100));
   if (global_var(684) < 2) then set_global_var(684, 2);
   call welcome;
   if (global_var(685) == 14) then display_msg(mstr(101));
   else if (global_var(672) == 3) then display_msg(mstr(102));
   else if (global_var(672) == 8) then display_msg(mstr(103));
   else if (global_var(658) == 2) then begin
      // L'assaut : tout l'abri est contre nous.
      if (map_var(6) == 0) then display_msg(mstr(104));
      set_map_var(6, 1);
      // Vasseur ecartee ou morte, et Brandt mort : plus personne a abattre, l'abri tombe tout de suite.
      if ((map_var(11) == 1) and (map_var(4) == 1)) then begin
         set_global_var(672, 8);
         set_global_var(685, 19);
         set_map_var(6, 0);
      end
   end
   call day_light;
"+Once.Replace("101","105")+@"end

procedure map_update_p_proc begin
   call day_light;
end
","Ca sent la cire, le café et le secret bien gardé. Une affiche dit : \"Souriez, ce n'est pas vous, l'expérience.\"¦It smells of floor wax, coffee and well-kept secrets. A poster says: \"Smile, you are not the experiment.\"","Il n'y a plus un bruit, et tout est parfaitement rangé. Dans la cafétéria, quarante-trois plateaux attendent.¦The silence is very tidy. In the cafeteria, forty-three trays are waiting.","Il y a des caisses, des étiquettes et des scellés partout. La Confrérie a tout sauvé, sauf l'ambiance.¦Crates, labels, seals. The Brotherhood has saved everything but the atmosphere.","Quelqu'un a passé la serpillière, mais il en a oublié.¦Someone has mopped the floor. Not all of it.","Par politesse, Durance frappe trois coups à la grande porte.¦Durance knocks three times on the great door. Out of courtesy.",NoVoice);
  void Outside(string name,string title,int car,string text)=>MapScript(name,"Carte de "+title,0,@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure day_light;

procedure start begin
end

procedure map_enter_p_proc begin
   if (map_first_run) then display_msg(mstr(100));
   Check_Create_Car("+car+@", 0)
   call day_light;
"+Once+@"end

procedure map_update_p_proc begin
   call day_light;
end

procedure day_light begin
   if (dude_elevation == 0) then begin
      Lighting;
   end else set_light_level(100);
end
",text,NoVoice);
  Outside("BONENT","Bonne-Entente",Gates.Car("BONENT"),"Bonne-Entente. Tu vois des maisons bien propres et une longue table où l'on a posé soixante-deux tasses. Et puis, dans un petit enclos, il y a les tombes.¦Harmony. Tidy houses, a long table, sixty-two cups. And, inside a little fence, one grave for each family.");
  Outside("VISAVIS","Vis-a-Vis",Gates.Car("VISAVIS"),"Vis-à-Vis. Une clôture court au milieu de la route, et des deux côtés, ce sont les mêmes maisons, dans le même ordre. Quelqu'un crie quelque chose, et en face, quelqu'un lui répond.¦Loggerheads. A road, a fence down the middle of the road, and the same houses on both sides, in the same order. Somebody shouts. Across the way, somebody shouts back.");
  Outside("PROVID","Providence",Gates.Car("PROVID"),"Providence. Ca sent le savon. Il y a une statue du Mérite, une salle du Mérite, une place du Mérite, et à l'entrée, un homme qui tousse tout seul.¦Providence. It smells of soap. A statue of Merit, a hall of Merit, a square of Merit, and by the entrance, a man coughing.");
  Outside("RIVETS","les Rivets",Gates.Car("RIVETS"),"Les Rivets, derrière Dernier Boulon. C'est une rue de maisons d'ouvriers, avec une bonne odeur de grillade. Au bout, il y a un cimetière, et beaucoup de trous.¦The Rivets, behind Last Bolt. One street, workers' houses, a nice smell of grilled meat and, at the far end, a graveyard with a lot of holes.");
  Outside("NEUFCENT","Neuf-Cents",Gates.Car("NEUFCENT"),"Neuf-Cents. Avec ses trottoirs et ses boîtes aux lettres, on se croirait avant la guerre, tant qu'on ne regarde ni les murs ni les visages. A l'entrée, quelqu'un a peint \"DEHORS\", et quelqu'un d'autre a ajouté \"s'il vous plaît\".¦Nine Hundred. Streets in a loop, sidewalks, mailboxes. It could be before the war, if you don't look at the walls or the faces. By the entrance somebody has painted: \"GET OUT\". Somebody else has added: \"please\".");
  Outside("ZERO","le Zero",Gates.Car("ZERO"),"Le Zéro. La route s'arrête ici, et la clôture aussi. C'est là qu'habitent ceux qui n'ont pas voulu choisir un côté. Les deux côtés viennent leur jeter des pierres, chacun son tour.¦The Zero. The road stops here, and so does the fence. This is where the people who wouldn't pick a side live. Both sides throw stones at them, taking turns.");
  Outside("PASENC","les Pas-Encore",Gates.Car("PASENC"),"Les Pas-Encore, derrière la colline de Providence. Des gens attendent en file devant une porte fermée. Le troisième a l'air particulièrement patient.¦The Not-Yets, behind Providence's hill. People are standing in line at a door. The third one looks very patient.");
  Outside("BUNKER","Bunker de la Confrerie",Gates.Car("BUNKER"),"Une cabane en béton, un panneau STOP, et quatre tourelles qui te suivent du canon. On entend ronronner quelque chose sous terre. Quelqu'un a balayé le désert devant la porte.¦A concrete hut, a fence, a STOP sign, four turrets that follow you with their barrels. A humming from below. Somebody has swept the desert in front of the door.");
  Outside("PEAGE","Peage",Gates.Car("PEAGE"),"Une barrière, deux tentes et une file d'attente. Le panneau dit : \"Pillage. Prenez un ticket.\"¦A barrier, two tents, a line. A sign says: \"Pillaging. Please take a number.\"");
 }
 // ---- the Pip-Boy's holodisks and the endings of the game, with SHELTER's story book
 static void Disks(){
  var disks=new List<(int gvar,int name,int text,string title,string[] words)>(); void Disk(int gvar,int name,int text,string title,params string[] words)=>disks.Add((gvar,name,text,title,words));
  Disk(Dsl.G["HLOG"],470,22000,"Bonne-Entente¦Harmony","Observateur : M. Site : Bonne-Entente. Jour 12. Soixante et un sujets, un puits, une chorale. Mes consignes : ne rien leur retirer, ne rien leur donner, ne rien leur dire. Seulement noter.¦Observer: M. Site: Harmony. Day 12. Sixty-one subjects, one well, one choir. My orders: take nothing from them, give them nothing, tell them nothing. Just take notes.","Jour 340. Rien à signaler. Un couple s'est disputé, puis a dansé.¦Day 340. Nothing to report. A couple had a fight, then danced.","Jour 2 402. Ils ont creusé un deuxième puits. Le premier suffisait. C'est au cas où quelqu'un passerait. La dirigeante demande si je leur ai parlé. Elle dit que ces chiffres sont gênants pour les autres sites.¦Day 2,402. They dug a second well. The first one was enough. It's in case somebody comes by. The Overseer asks if I told them anything. She says these figures are embarrassing for the other sites.","Jour 2 870. Un enfant a trouvé un micro dans l'épouvantail. Ils ne sont pas en colère. Ils ont posé un mot devant : \"Avez-vous besoin de quelque chose ?\"¦Day 2,870. A child found a microphone in the scarecrow. They aren't angry. They left a note in front of it: \"Is there anything you need?\"","Jour 2 871. J'ai signalé le mot. C'est la règle.¦Day 2,871. I reported the note. Those are the rules.","Jour 2 873. Réponse de l'abri : \"Echantillon non représentatif. Clôture.\" Et, à part, pour moi : \"Cette nuit, dormez dehors.\"¦Day 2,873. Reply from the Vault: \"Sample not representative. Closure.\" And separately, for me: \"Tonight, sleep outside.\"","Jour 2 874. Voici leurs noms.¦Day 2,874. These are their names.","(Suivent soixante et un noms, écrits avec soin.)¦(Sixty-one names follow, written with care.)");
  Disk(Dsl.G["HDOS"],471,22400,"Dossier de Vasseur¦Vasseur's file","24 octobre 2077. Le siège ne répond pas. C'est sans doute le week-end.¦October 24, 2077. Headquarters isn't answering. It must be the weekend.","2 janvier 2078. Le siège ne répond pas. Le premier dirigeant propose de ne pas en parler. Adopté à l'unanimité, par lui.¦January 2, 2078. Headquarters isn't answering. The first Overseer proposes not to mention it. Carried unanimously, by him.","2137. Troisième dirigeant. J'ai trouvé ces notes en cherchant du papier. Je les remets où elles étaient. Il faudra commander du papier.¦2137. Third Overseer. I found these notes while looking for paper. I'm putting them back where they were. We must order some paper.","2215. Vasseur. J'ai trouvé les notes. S'ils savent, ils s'arrêteront. S'ils s'arrêtent, ils réfléchiront à ce qu'ils ont fait. J'ai changé la serrure.¦2215. Vasseur. I found the notes. If they know, they'll stop. If they stop, they'll think about what they've done. I've changed the lock.","2241. Quelqu'un est entré à pied à Dernier Boulon. Personne ne l'avait prévu. J'ai relu ma phrase trois fois. Je crois que je suis contente.¦2241. An outsider has walked into Last Bolt. Nobody planned it. I read that sentence over three times. I think I'm glad.");
  var ends=new List<(int gvar,int value,int art,string voice,string words)>(); void End(int gvar,int value,int art,string voice,string words)=>ends.Add((gvar,value,art,voice,words));
  End(685,10,324,"bo_ag","Dernier Boulon resta le village le plus heureux de la région, et personne ne sut jamais pourquoi.\n<Un agent^Une agente> passait chaque semaine toucher sa paye. <Il^Elle> ne buvait jamais l'eau du puits.¦Last Bolt remained the happiest village in the region, and nobody ever knew why.\nAn agent came by every week to collect <his^her> pay. <He^She> never drank the water from the well.");
  End(685,11,325,"bo_br","Brandt et Associés devint la première entreprise prospère des terres désolées. Son eau rendait les gens heureux de la payer.\nAu bout de dix ans, ils n'avaient plus rien, et ils disaient encore merci.¦Brandt and Partners became the first thriving company in the wasteland. Its water made people happy to pay for it.\nAfter ten years they had nothing left, and they were still saying thank you.");
  End(685,12,463,"bo_st","Les quarante-trois habitants de l'Abri 47 apprirent à tenir une pelle. Les ampoules furent nombreuses, et pour une fois, personne ne les compta.\nIls présentèrent leurs excuses au village, un par un. Le village les accepta, puis leur loua les chaises.¦The forty-three dwellers of Vault 47 learned to hold a shovel. There were many blisters, and for once, nobody counted them.\nThey apologized to the village, one by one. The village accepted, then charged them for the chairs.");
  End(685,13,446,"bo_pa","Le programme Bon Voisin continua, avec des volontaires, des contrats et une prime de fin d'année.\nOn y découvrit que les gens se conduisent mieux quand on leur demande leur avis. Le rapport fut aussitôt classé : personne ne l'avait demandé.¦The Good Neighbor Program went on, with volunteers, contracts and a Christmas bonus.\nIt discovered that people behave better when you ask for their opinion. The report was promptly filed away: nobody had asked for it.");
  End(685,14,469,"bo_p9","Personne ne referma l'Abri 47. Le village y descendit pour le savon et les baignoires, et laissa les plateaux, les badges, les formulaires.\nSur le dernier, en face de \"Des objections ?\", personne n'avait rien coché.¦Nobody ever shut Vault 47 again. The village went down for the soap and the bathtubs, and left the trays, the badges, the forms.\nOn the last one, next to \"Any objections?\", nobody had checked anything.");
  End(685,15,454,"bo_ac","La Confrérie de l'Acier mit en sûreté tout le savoir de l'Abri 47, derrière une porte, derrière une autre porte.\nElle avait juré de le rendre au monde le jour où il en aurait besoin. Ce jour-là, on chercha longtemps la clé.¦The Brotherhood of Steel locked all of Vault 47's knowledge away behind a door, behind another door.\nIt had sworn to give it back the day the world needed it. That day, they spent a long time looking for the key.");
  End(685,16,469,"bo_va","La dirigeante Vasseur avait prédit que les gens du dehors finissaient toujours par tirer.\nSa dernière courbe s'arrête ce jour-là. C'est la seule de tout l'abri qui se soit révélée exacte.¦Overseer Vasseur had predicted that outsiders always end up shooting.\nHer last chart stops on that day. It is the only one in the whole Vault that ever proved accurate.");
  End(685,17,323,"bo_bi","Les trois villages écoutèrent le bilan jusqu'au bout. Puis chacun demanda pourquoi c'était l'autre qui avait reçu les caisses.\nL'année suivante, Dernier Boulon creusa un deuxième puits. On ne sait pas pourquoi. Plus personne ne l'observait.¦The three villages listened to the findings to the very end. Then each one asked why it was the others who had been getting the crates.\nThe following year, Last Bolt dug a second well. Nobody knows why. There was no longer anyone watching.");
  End(685,18,325,"bo_co","L'Abri 47 n'entendit plus jamais personne. La dirigeante Vasseur continua d'écrire des rapports, qu'elle inventait. Ce sont les seuls où les gens étaient heureux.\nLa Confrérie rangea le Coeur dans un coffre. Il y bat toujours. Il n'a rien à signaler.¦Vault 47 never heard anyone again. Overseer Vasseur went on writing reports, which she made up. They are the only ones in which people were happy.\nThe Brotherhood put the Core in a safe. It is still beating. It has nothing to report.");
  End(685,19,469,"bo_as","L'Abri 47 fut libéré en une matinée. La Confrérie de l'Acier en garda les machines, les archives et la recette des frites.\nLe rapport d'opération tient en une ligne : \"Aucune perte.\" Personne n'a demandé de qui l'on parlait.¦Vault 47 was liberated in a single morning. The Brotherhood of Steel kept the machines, the archives and the recipe for the french fries.\nThe after-action report is one line long: \"No losses.\" Nobody asked whose.");
  End(672,9,454,"bo_s6","Les paladins du site 6 comptèrent les rivets, oublièrent le résultat, et recommencèrent. Ils ne posèrent jamais de question.\nUn jour, plus aucun ordre ne vint. Ils décidèrent que c'en était un aussi, et ils restèrent.¦The paladins of Site 6 counted the rivets, forgot the total, and started over. They never asked a question.\nOne day, the orders stopped coming. They decided that this was an order too, and they stayed.");
  End(688,6,442,"bo_i4","Iris Delmas laissa son casque sur une chaise et partit à pied, sans carnet.\nOn dit qu'elle ne parle plus beaucoup. Mais quand quelqu'un respire à côté d'elle, elle compte.¦Iris Delmas left her headset on a chair and walked away, without a notebook.\nThey say she doesn't talk much anymore. But when somebody breathes beside her, she counts.");
  End(669,3,446,"bo_ma","A Dernier Boulon, les caisses arrivaient chaque dimanche. Au bout d'un an, on leur construisit un autel.\nAu bout de deux ans, un mur.¦In Last Bolt, the crates came every Sunday. After a year, they built an altar for them.\nAfter two years, a wall.");
  End(669,4,441,"bo_mv","Chaque dimanche, une caisse de savon tombait au milieu de la route de Vis-à-Vis. On traça un trait sur la caisse, puis sur chaque savon.\nPersonne ne se lava jamais. Il aurait fallu commencer par un côté.¦Every Sunday, a crate of soap landed in the middle of the road in Loggerheads. They drew a line down the crate, then down each bar of soap.\nNobody ever washed. They'd have had to start with one side.");
  End(669,5,445,"bo_pr","Providence apprit à planter des choux. C'était long, c'était sale, et cela ne tombait pas du ciel.\nOn y raconte encore l'âge d'or, et <l'étranger ingrat^l'étrangère ingrate> qui l'a cassé.¦Providence learned to plant cabbages. It was slow, it was dirty, and it didn't fall from the sky.\nThey still tell of the golden age there, and of the ungrateful stranger who broke it.");
  End(667,3,441,"bo_vv","Vis-à-Vis et Providence se détestèrent longtemps, avec application.\nCe fut la plus longue période de paix qu'aient connue les Pairs et les Impairs.¦Loggerheads and Providence hated each other for a long time, and worked hard at it.\nIt was the longest peace the Evens and the Odds had ever known.");
  End(667,4,441,"bo_v4","A Vis-à-Vis, il n'y eut plus jamais une dispute. Ni une clôture, ni une poule, ni, au bout d'un an, un habitant.\nCeux qui passent disent que c'est l'endroit le plus paisible de la région. On y entend le vent, et parfois une cage.¦In Loggerheads there was never another quarrel. Nor a fence, nor a chicken, nor, after a year, a soul.\nThose who pass through say it's the most peaceful spot in the region. You can hear the wind there, and now and then a cage.");
  End(677,1,445,"bo_ea","A Dernier Boulon, plus personne ne se plaignit de l'eau, du toit, ni des pillards.\nL'usine s'arrêta au printemps. On en fut très satisfait.¦In Last Bolt, nobody ever complained again about the water, the roof or the raiders.\nThe factory stopped in the spring. Everyone was very satisfied.");
  End(664,5,326,"bo_pe","Les Imprévus devinrent la première police de la région. Ils continuèrent de demander cinquante dollars à la barrière.\nMais désormais, on appelait cela un impôt, et les gens faisaient la queue.¦The Contingencies became the region's first police force. They went on charging fifty dollars at the barrier.\nBut now it was called a tax, and people lined up to pay it.");
  End(672,4,445,"bo_cr","La Confrérie de l'Acier creusa à Bonne-Entente pendant onze ans.\nElle y trouva une cuillère, soixante et un corps et, vers la fin, un léger doute.¦The Brotherhood of Steel dug at Harmony for eleven years.\nIt found one spoon, sixty-one bodies and, towards the end, a slight doubt.");
  End(672,5,320,"bo_ch","Les quatre mille casques coniformes furent remis aux paladins de la Confrérie, au cours d'une cérémonie très digne.\nIls les portèrent au combat. Jamais l'ennemi ne sut s'il devait fuir ou apporter un gâteau.¦The four thousand coniform helmets were presented to the Brotherhood's paladins in a very dignified ceremony.\nThey wore them into battle. The enemy never knew whether to run or bring a cake.");
  End(688,3,442,"bo_ir","Iris Delmas parcourut les terres désolées avec un carnet. Elle demandait aux gens comment ils allaient et, première scientifique, elle attendait la réponse.\nElle remplit neuf cents pages. Personne ne lui demanda jamais d'en couper une seule.¦Iris Delmas wandered the wasteland with a notebook. She asked people how they were and, in a scientific first, she waited for the answer.\nShe filled nine hundred pages. Nobody ever asked her to cut a single one.");
  End(688,7,442,"bo_i7","Au registre de l'Abri 47, tous ceux qui partaient avaient droit à la même ligne : \"Chute dans l'escalier.\" Pour Iris Delmas, elle n'avait que quelques semaines d'avance.\nOn retrouva son carnet. La dernière page était une question, avec de la place pour la réponse.¦In Vault 47's register, everyone who left got the same line: \"Fell down the stairs.\" For Iris Delmas, it was only a few weeks early.\nThey found her notebook. The last page was a question, with room left for the answer.");
  End(661,6,442,"bo_i6","Chaque automne, elle revenait balayer une boutique de briques, de gauche à droite. Le marchand lisait les neuf pages à voix haute, le soir.\nIl n'a jamais dit qu'il lui pardonnait. Il a demandé la suite.¦Every autumn she came back to sweep a brick shop, from left to right. In the evenings, the merchant read the nine pages aloud.\nHe never said he forgave her. He asked for the sequel.");
  End(661,2,442,"bo_i2","Iris avait envoyé les neuf pages. Elle n'eut jamais de réponse.\nElle comprit, à la longue, que c'en était une. Le soir, à voix basse, elle comptait jusqu'à ce que l'enfant rie.¦Iris had sent the nine pages. She never got a reply.\nIn time she understood that this was one. At night, under her breath, she counted until the child laughed.");
  End(661,5,442,"bo_i5","Iris avait envoyé les neuf pages. Le marchand les lisait tous les soirs, et attendait qu'on vienne lui lire la dixième.\nIl avait acheté un deuxième balai. Il disait que c'était une affaire.¦Iris had sent the nine pages. The merchant read them every evening, and waited for somebody to come and read him the tenth.\nHe had bought a second broom. He said it was a bargain.");
  End(661,3,442,"bo_i3","Dans le carnet, la page quatre resta blanche, avec seulement une date et un nom de boutique.\nIris disait que c'était mieux ainsi, pour lui. Elle l'avait appris en bas.¦In the notebook, page four stayed blank, with only a date and the name of a shop.\nIris said it was better that way, for him. She had learned that down below.");
  End(654,3,441,"bo_ig","Bertille fit fortune avec ses brochettes. On venait de Redding pour y goûter, et on y restait, parfois.\nAnselme fut enterré un lundi. On en dit le plus grand bien, le mardi.¦Bertille made a fortune with her kebabs. People came from Redding to try them, and some of them stayed.\nAnselme was buried on a Monday. Everybody spoke very highly of him on the Tuesday.");
  End(653,4,446,"bo_go","Blaise éclaira la rue des Rivets pendant soixante ans. Le jour où il s'éteignit, on s'aperçut que personne ne connaissait son nom.\nSur la plaque, on grava : \"Lampe\".¦Blaise lit up the Rivets for sixty years. The day he went out, they realized nobody knew his name.\nOn the plaque they carved: \"Lamp\".");
  End(643,5,463,"bo_nc","Neuf-Cents reçut une lettre d'excuses de toute la vallée. On en corrigea les fautes, puis on l'encadra.\nLes voisins vinrent même à la fête. Ils restèrent près de la porte, et ils ne touchèrent pas à la tarte.¦Nine Hundred received a letter of apology from the whole valley. They corrected the spelling, then they framed it.\nThe neighbors even came to the party. They stayed near the door, and they didn't touch the pie.");
  End(643,4,469,"bo_n2","Officiellement, il n'y eut plus jamais de goules dans la vallée. Les pompes tombèrent en panne l'une après l'autre.\nLa nuit, quelqu'un venait les réparer. Au matin, chacun remerciait le Ciel, ou un cousin.¦Officially, there were never any ghouls in the valley again. The pumps broke down, one after another.\nAt night, somebody came and fixed them. In the morning, everyone thanked Heaven, or a cousin.");
  End(640,2,463,"bo_l2","Les goules de Neuf-Cents entrèrent à l'Abri 47 avec cent soixante-quatre ans de retard, dans l'ordre, en s'essuyant les pieds.\nElles laissèrent la porte ouverte. Sur ses treize tonnes, elles accrochèrent un mot : \"Entrez.\" Personne ne vint jamais, mais personne ne fut refusé.¦The ghouls of Nine Hundred walked into Vault 47 a hundred and sixty-four years late, in order, wiping their feet.\nThey left the door open. On its thirteen tons they hung a note that said welcome. Nobody ever came, but nobody was ever turned away.");
  End(640,3,324,"bo_l3","L'Abri 47 fut vendu deux fois. La deuxième, <le vendeur^la vendeuse> garda aussi la boîte.\nLes goules entrèrent, leur reçu neuf à la main. La porte était déjà ouverte. Elles trouvèrent le service bien meilleur que la première fois.¦Vault 47 was sold twice. The second time, the <salesman^saleswoman> kept the tin box too.\nThe ghouls walked in, brand new receipts in hand. The door was already open. They found the service much improved since the last time.");
  End(640,4,469,"bo_l4","Quarante-trois tartes furent descendues à l'Abri 47, une par une, par des gens qui n'y étaient jamais entrés.\nIls trouvèrent leurs lits occupés. Ils tirèrent les couvertures, éteignirent la lumière, et rentrèrent chez eux.¦Forty-three pies were carried down into Vault 47, one at a time, by people who had never been let in.\nThey found their beds taken. They pulled up the blankets, turned out the light, and went home.");
  End(640,5,463,"bo_l5","Les volontaires de Neuf-Cents remplirent des formulaires pendant trois siècles. Ce fut l'étude la plus longue de l'histoire.\nSa conclusion tient en une ligne : \"Les gens vont mieux quand on leur ouvre.\" Elle attend toujours la signature du siège.¦The volunteers of Nine Hundred filled out forms for three centuries. It was the longest study in history.\nIts conclusion is one line long: \"People do better when you let them in.\" It is still waiting for headquarters to sign.");
  End(638,2,454,"bo_so","Le Conseil des Anciens vota que les hommes en armure noire existaient, le mardi.\nIls revinrent un jeudi.¦The Council of Elders voted that the men in black armor existed, on Tuesdays.\nThey came back on a Thursday.");
  End(641,3,446,"bo_44","Monsieur Quarante-Quatre continua de céder le passage à tout le monde.\nMais il ne disait plus rien, et les gens trouvaient cela impoli.¦Mister Forty-Four went on letting everyone go first.\nBut he no longer said a word, and people thought it rude.");
  End(650,3,445,"bo_fi","Aux Pas-Encore, une nouvelle file se forma dès le lendemain. Personne ne savait où elle menait.\nElle s'allonge toujours. On dit que les derniers arrivés sont les plus confiants.¦In the Not-Yets, a new line formed the very next day. Nobody knew where it led.\nIt is still growing. They say the latest arrivals are the most hopeful.");
  End(645,4,454,"bo_gr","Au bunker, l'odeur du pain grillé ne partit jamais. En dix ans, quatorze frères sur quatorze avaient goûté.\nAucun ne l'avoua aux autres. La Confrérie de l'Acier avait enfin un secret.¦The smell of toast never left the bunker. Within ten years, fourteen brothers out of fourteen had tasted it.\nNot one of them told the others. The Brotherhood of Steel finally had a secret.");
  End(495,2,445,"bo_t2","Au Tribut, on continua de sourire vers les tourelles.\nUn enfant demanda un jour pourquoi. Personne ne savait plus. On lui apprit à le faire en plus large.¦In Tribute they went on smiling at the turrets.\nOne day a child asked why. Nobody could remember. They taught him to do it wider.");
  End(495,3,454,"bo_t3","La brahmine théorique vécut très vieille. Elle eut des veaux, théoriques eux aussi.\nEn dix ans, le bunker posséda le plus grand troupeau de Californie, et mourut presque de faim.¦The theoretical brahmin lived to a great age. She had calves, also theoretical.\nWithin ten years the bunker owned the largest herd in California, and very nearly starved.");
  End(694,3,326,"bo_r3","Les caravanes repassèrent par le Relais. On y trouva le carnet de Carmin.\nTout y était juste, au dollar près. Le Tribut le garde : c'est le seul livre de comptes honnête de la vallée.¦The caravans came through the Relay again. Somebody found Carmin's notebook there.\nIt was right to the dollar. Tribute keeps it: it's the only honest ledger in the valley.");
  End(694,4,326,"bo_r4","Les Coupe-Route et les Imprévus se partagèrent le Péage. Les uns coupaient, les autres faisaient le reçu.\nLes voyageurs payèrent double, et reconnurent que c'était mieux organisé.¦The Roadcutters and the Contingencies shared the Tollhouse. One lot did the cutting, the other wrote the receipt.\nTravelers paid twice, and agreed it was better organized.");
  End(694,5,326,"bo_r5","Quatorze armures restèrent debout dans le bunker, chacune à son poste. Personne ne vint les relever.\nLes Coupe-Route tenaient enfin quatre cents joints neufs. Ils n'ouvrirent jamais le manuel : il disait de ne pas les utiliser.¦Fourteen suits of armor stayed standing in the bunker, each at its post. Nobody came to relieve them.\nThe Roadcutters finally had four hundred new gaskets. They never opened the manual: it said not to use them.");
  End(514,2,441,"bo_z2","Au Zéro, on cessa de compter les habitants. On comptait les assiettes, c'était plus simple.\nIl en manquait toujours une. On en déduisit que quelqu'un allait venir.¦At the Zero they stopped counting people. They counted plates, which was simpler.\nThere was always one short. They took it to mean somebody was coming.");
  End(514,3,469,"bo_z3","Le Zéro enterra trois hommes et garda la corde. Elle servit au linge.\nDes deux côtés de la clôture, on se mit à dire que ces gens-là étaient dangereux. Ils n'eurent plus jamais de visite.¦The Zero buried three men and kept the rope. It did for the laundry.\nOn both sides of the fence people began to say that lot were dangerous. They never had another visitor.");
  End(514,4,469,"bo_z4","Au printemps, les hommes à la corde revinrent au Zéro. Puis à l'automne.\nGédéon arriva enfin à un nombre facile à retenir. C'était celui du village.¦In the spring the men with the rope came back to the Zero. Then in the fall.\nGédéon finally reached a number that was easy to remember. It was the village's name.");
  End(727,2,446,"bo_m2","A Providence, la mode du bouton arraché dura trois hivers. On y attrapa beaucoup de rhumes, avec générosité.\nDe l'autre côté du mur, les pauvres étaient boutonnés jusqu'au menton.¦In Providence the fashion for torn-off buttons lasted three winters. People caught a great many colds, generously.\nOn the other side of the wall, the poor were buttoned up to the chin.");
  End(727,3,446,"bo_m3","La veste gouverna Providence pendant onze ans. Ce fut le meilleur maire que la ville ait connu.\nLes mites finirent par la renverser.¦The jacket governed Providence for eleven years. It was the best mayor the town ever had.\nIn the end it was overthrown by moths.");
  End(727,5,446,"bo_m5","Le bouton de Vis-à-Vis présida longtemps aux destinées de Providence. Personne ne le sut, sauf un homme maigre.\nIl mourut heureux, en manteau, avec cinq boutons et un secret.¦The button from Loggerheads long presided over Providence's fortunes. Nobody knew, except one thin man.\nHe died happy, in his coat, with five buttons and a secret.");
  End(515,2,445,"bo_s2","Aux Rivets, l'eau resta gratuite. On en gaspilla tellement qu'il fallut creuser un deuxième puits.\nRosalie loua la pelle.¦In the Rivets the water stayed free. They wasted so much of it that a second well had to be dug.\nRosalie rented out the shovel.");
  End(515,4,445,"bo_s4","Aux Rivets, le seau passa à trois dollars, puis à cinq. On disait que c'était la sécheresse.\nIl plut beaucoup, cette année-là.¦In the Rivets the bucket went to three dollars, then five. They blamed the drought.\nIt rained a great deal that year.");
  End(695,2,463,"bo_e2","Soeur Clémence mesura quarante-deux villes. Toutes étaient plus petites que ce qu'elles disaient.\nA Church-City, on priait toujours, mais on avait mis une chaise dans la Cabine. Pour lui, s'il était fatigué.¦Sister Clémence measured forty-two towns. Every one was smaller than it claimed.\nIn Church-City they still prayed, but they had put a chair in the Box. For him, in case he was tired.");
  End(695,3,463,"bo_e3","La Cabine de Church-City eut bientôt une piscine, un verger et un théâtre. On venait de Redding pour ne pas les voir.\nUn matin, on entendit un bruit. Quand les fidèles se retournèrent, il n'y avait plus que l'herbe, aplatie en carré.¦Before long the Box at Church-City had a swimming pool, an orchard and a theater. People came from Redding not to see them.\nOne morning there was a noise. When the faithful turned around there was only the grass, pressed flat in a square.");
  End(374,3,463,"bo_e7","Le site 7 obéit pendant trente ans. La dirigeante leur parlait le soir, d'abord pour l'étude.\nLe dernier rapport ne contient aucune mesure. Il commence par : \"Aujourd'hui, ils m'ont demandé si j'allais bien.\"¦Site 7 obeyed for thirty years. The Overseer spoke to them in the evenings, at first for the study.\nThe last report contains no measurements. It begins: \"Today they asked me if I was all right.\"");
  End(374,4,463,"bo_e8","Tous les soirs, frère Horace parla à des gens qu'il ne connaissait pas, sous une colline qu'il n'avait jamais vue.\nIl disait : je reviens. En bas, quelqu'un répondait toujours, sans appuyer sur le bouton.¦Every evening Brother Horace spoke to people he didn't know, under a hill he had never seen.\nHe'd say: I'll be right back. Down below somebody always answered, without pressing the button.");
  End(375,3,454,"bo_f1","On retrouva dans tout le nord des pompes, des lampes et un moulin, chacun avec une petite fiche : \"Prêté\".\nEn quarante ans, trois objets ne revinrent pas. On les nota comme perdus, puis quelqu'un barra le mot et mit : donnés.¦All over the north people came across pumps, lamps and a windmill, each with a little card: \"On loan\".\nIn forty years, three things were never returned. They were marked as lost, until somebody crossed the word out and wrote: given.");
  End(375,4,454,"bo_f2","Le bunker ferma si bien que personne ne sut jamais quand il s'était arrêté.\nBeaucoup plus tard, on força la porte. Tout était en ordre, graissé, étiqueté. Il ne manquait rien, sauf quelqu'un.¦The bunker shut itself up so well that nobody ever knew when it had stopped.\nMuch later the door was forced. Everything was in order, oiled, labeled. Nothing was missing, except somebody.");
  End(672,10,454,"bo_du","Le paladin Durance frappa aux portes pendant dix-neuf ans. Il répara quatre éviers, mal, et une charrette, bien.\nA sa mort, on mit son casque sur la margelle d'un puits. Les enfants s'en servent pour boire.¦Paladin Durance knocked on doors for nineteen years. He fixed four sinks, badly, and one cart, well.\nWhen he died they set his helmet on the rim of a well. Children drink from it.");
  End(640,7,463,"bo_l7","Bonne-Entente compta de nouveau soixante et un habitants. On ne repeignit aucun nom sur les portes : on en ajouta un second, dessous.\nLe lundi, Moïse changeait les draps. Il mourut un mardi, dans une maison pleine.¦Harmony had sixty-one residents again. No name was painted over on any door: a second one was added underneath.\nOn Mondays Moses changed the sheets. He died on a Tuesday, in a full house.");
  End(651,2,441,"bo_od","Odette et Denis habitèrent deux maisons, de part et d'autre de la route, avec les fenêtres en face.\nLe soir, l'un éteignait sa lampe, et l'autre attendait un peu avant d'en faire autant.¦Odette and Denis lived in two houses on either side of the road, with their windows facing.\nIn the evening one would put out the lamp, and the other would wait a little before doing the same.");
  // Both languages share the lists, so the numbers of the disks are set first.
  Both(en=>{ var ids=DialogueDocument.Read("pipboy.msg",Fs.ReadFile("text/english/game/pipboy.msg")).Entries.Select(e=>e.Id).ToHashSet(); foreach(var d in disks) if(ids.Contains(d.name)||Enumerable.Range(d.text,300).Any(ids.Contains)) throw new Exception("pipboy lines taken"); });
  Lists("pipboy",disks.SelectMany(d=>new[]{(d.name,d.title),(d.text,"**END-DISK**¦**END-DISK**")}).ToDictionary(z=>z.Item1,z=>z.Item2)); GameList.Append(Fs,"data/holodisk.txt",new[]{"","# Dernier Boulon"}.Concat(disks.Select(d=>d.gvar+", "+d.name+", "+d.text)).ToList());
  Both(en=>{ var book=StoryBook.Load(Fs); string W(string z)=>en?Two(z).en:Two(z).fr;
   foreach(var d in disks) book.Disks.First(q=>q.Gvar==d.gvar).Words=string.Join("\n\n",d.words.Select(W));
   int at=book.Slides.FindIndex(z=>z.Gvar==409); foreach(var e in ends){ var one=book.Slides.Find(q=>q.Voice==e.voice); if(one==null) book.Slides.Insert(at++,one=new EndingSlide{Gvar=e.gvar,Value=e.value,Art=e.art,Voice=e.voice}); one.Words=W(e.words); }
   // The heroine's endings: the game looks for them in another folder, and shows nothing when they are not there.
   var men=ends.ToDictionary(e=>e.voice,e=>W(e.words)); woman=true; foreach(var e in ends) book.Slides.Find(q=>q.Voice==e.voice).Words=W(e.words); woman=false; book.Save(Fs);
   foreach(var e in ends) GameList.Write(Fs,"text/english/cuts_female/"+e.voice+".txt",Fs.ReadFile("text/english/cuts/"+e.voice+".txt"),false,false); foreach(var e in ends) book.Slides.Find(q=>q.Voice==e.voice).Words=men[e.voice];
   foreach(string p in book.Problems(0,new EndingPictures(Fs))) if(book.Slides.Any(z=>z.Voice.StartsWith("bo_")&&p.StartsWith("Ending "+(book.Slides.IndexOf(z)+1)+":"))||p.Contains("Bonne")||p.Contains("Harmony")||p.Contains("Vasseur")) Say("story: "+p); foreach(string f in book.Save(Fs)) Say("  "+f); foreach(var d in disks) if(StoryBook.Load(Fs).Disks.First(q=>q.Gvar==d.gvar) is var h&&(h.TextId!=d.text||h.NameId!=d.name)) throw new Exception("disk moved"); }); }
}
public static partial class Make {
 static void LinkOut(MapObject from,int map,int hex,int level,int turn=3){ if(!MapLink.TryRead(from,Db,20,out var l)) throw new Exception("no link"); l.Map=map; l.Hex=hex; l.Level=level; l.Turn=turn; l.Write(from,20); }
 static int Sex(int pid){ if(!T.Db.TryGet(pid,out var pr)) return -1; byte[] raw=Fs.ReadFile("proto/critters/"+pr.FileName); const int k=46*4; return raw[k]<<24|raw[k+1]<<16|raw[k+2]<<8|raw[k+3]; }
 /// Gives a critter its picture, and the prototype of the same sex beside its own when the picture is of the other one: the engine takes the sex from there.
 public static MapObject Dressed(MapObject o,string art)=>Look(o,art); public static int Picture(string art)=>Dry?1:ArtOf(art)&0xFFF;
 static MapObject Look(MapObject o,string art){ o.Fid=(o.Fid&~0xFFF)|(ArtOf(art)&0xFFF); int want=art[1]=='f'?1:art[1]=='m'?0:-1; if(want<0||Sex(o.Pid)==want) return o; T.Db.TryGet(o.Pid,out var was);
  foreach(int pid in new[]{o.Pid+1,o.Pid-1}) if(T.Db.TryGet(pid,out var pr)&&Sex(pid)==want&&pr.Name==was.Name){ o.Pid=pid; return o; }
  Say("SEXE "+(o.Pid&0xffffff)+" "+was.Name+" avec le dessin "+art); return o; }
 static int Next(FalloutMap m,int e,int from,MapObject o){ var w=Free(m,e,from); return Enumerable.Range(1,4).SelectMany(r=>HexLattice.Disc(o.Tile,r)).Where(x=>x!=o.Tile).OrderByDescending(x=>BuildingGeometry.Hy(x)).First(w.Contains); }
 /// People and things of the new story, on the three maps.
 static void Extra(Town t,int s0,int g,int[] number,Town v,Town b){ const int TEAM=231,ABRI=232,ACIER=233; var m=t.M;
  // ---- the town: hatch, intercom, well, trader, refugees and the Brotherhood's camp
  t.E=2; int at=Near(m,2,g,122,68); int hx=BuildingGeometry.Hx(at), hy=BuildingGeometry.Hy(at); var trap=t.S(197,hx,hy,0,false); m.AttachObjectScript(trap,Index["BOTRAPP"]);
  // in the open, with no rock over it and a light beside it: the cave used to bury it under its boulders
  foreach(var o in m.Objects[2].Where(o=>o!=trap&&(o.Pid>>24)==2&&o.ScriptIndex<0&&Math.Abs(BuildingGeometry.Hx(o.Tile)-hx)<=3&&Math.Abs(BuildingGeometry.Hy(o.Tile)-hy)<=3).ToList()) m.RemoveObject(o); t.S(141,hx+1,hy,0,false); at=Near(m,2,g,130,66); var box=t.S(57,1,1); m.RemoveObject(box); box=t.S(171,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at),0,false); m.AttachObjectScript(box,Index["BOINTER"]); t.S(141,128,65,0,false);
  t.E=0; var well=t.S(383,80,94); m.AttachObjectScript(well,Index["BOPUITS"]); foreach(var (p,x,y) in Presses) m.AttachObjectScript(m.Objects[0].First(o=>o.Pid==(2<<24|p)&&o.Tile==BuildingGeometry.Tile(x,y)),Index["BOPRESS"]);
  Hold(t,Person(t,0,s0,58,77,111,1,TEAM,"BOFERDI"),4);
  foreach(var (x,y,art) in new[]{(98,130,"nmvalt"),(94,131,"nfvalt"),(102,122,"nmvalt"),(80,124,"nfvalt"),(107,107,"nmvalt")}) Look(Person(t,0,s0,65,x,y,(x+y)%6,TEAM,"BOREFUG"),art);
  t.S(612,96,64,0,false); t.S(401,92,60); t.S(402,94,59); t.S(178,90,62); t.S(323,84,62);
  void Steel(Town w,int e,int from,int x,int y,int rot,int gun,string script,int pid=190){ var o=Person(w,e,from,pid,x,y,rot,ACIER,script); o.Data[5]=22; if(script=="BOPALAD") o.Data[8]=150; if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,2); } }
  void Monk(Town w,int e,int from,int x,int y){ Look(Person(w,e,from,63,x,y,3,ACIER,"BOSCRIB"),"harobe"); }
  Steel(t,0,s0,97,68,3,15,"BOPATRO",189); Steel(t,0,s0,104,72,4,115,"BOPATR2"); Steel(t,0,s0,88,72,3,15,"BOPATR2");
  // ---- the vault
  var a=v.M; int s=a.EnteringTile, q=VaultBuild.Lift[1], l=VaultBuild.Lift[2]; MapObject In(int e,int x,int y,int rot,int pid,string script,string art){ return Look(Person(v,e,e==0?s:e==1?q:l,pid,x,y,rot,ABRI,script),art); }
  In(0,117,65,3,68,"BOSOLEN","nfvalt"); Hold(v,In(0,120,75,4,134,"BOBRAND","hmcmbt"),8);
  // the guards wear combat or metal armor over the Vault suit: the door and its corridor first
  foreach(var (x,y,r,suit) in new[]{(105,84,3,"hmcmbt"),(103,86,3,"hmmetl"),(98,75,1,"hmcmbt"),(104,92,3,"hmmetl"),(102,80,0,"hfcmbt")}) Hold(v,In(0,x,y,r,suit[1]=='f'?72:71,x==105&&y==84?"BOACCUE":"BOSECUR",suit),8);
  In(1,89,107,2,63,"BOAUGUS","nmoldd"); foreach(var (x,y,r,art) in new[]{(100,102,2,"nmvalt"),(106,113,4,"nfvalt"),(85,112,1,"nmvalt"),(96,122,3,"nfvalt"),(108,90,3,"nmvalt")}) In(1,x,y,r,65,"BORESID",art); Hold(v,In(1,84,104,2,72,"BOSECUR","hfmetl"),8);
  In(2,82,97,2,65,"BOCORBI","nmlabb"); In(2,104,85,3,65,"BOPAULI","nmvalt"); In(2,103,96,1,65,"BOGASPA","nmvalt"); In(2,134,109,4,66,"BOVASSE","nfvalt"); In(2,122,128,2,67,"BOBRUNO","nmvalt"); foreach(var (x,y,r,art) in new[]{(99,91,2,"nfvalt"),(111,117,4,"nmvalt")}) In(2,x,y,r,65,"BORESID",art);
  // the laboratory: two sociologists, one desk, one subject, eleven years
  In(2,80,90,4,66,"BOEDMEE","nfvalt"); In(2,77,89,1,65,"BOOCTAV","nmlabb"); Hold(v,In(2,100,116,4,71,"BOSECUR","hmcmbt"),8); Hold(v,In(2,124,117,4,72,"BOSECUR","hfcmbt"),8);
  // somebody in a vault suit in every room
  int k=0; foreach(var (e,x,y,r) in new[]{(0,104,72,2),(1,76,84,2),(1,89,86,3),(1,99,86,2),(1,110,87,4),(1,79,121,1),(1,90,121,5),(1,102,121,0),(1,113,121,2),(2,101,102,3),(2,75,95,2),(2,64,92,3),(2,133,120,1),(2,124,130,5),(2,140,106,3),(2,88,100,2)}) In(e,x,y,r,k%2==0?65:66,"BORESID",k++%2==0?"nmvalt":"nfvalt");
  { var iris=Person(v,2,l,IrisPid&0xffffff,62,101,4,ABRI,"BOIRIS"); Db.TryGet(IrisPid,out var ip); iris.Data[5]=ip.AiPacket; Hold(v,iris,8); v.Item(iris,29,2); }
  Steel(v,2,l,136,112,3,15,"BOPALAD",189); Monk(v,2,l,99,111); Steel(v,2,l,92,113,2,28,"BOPALA2"); Steel(v,0,s,104,89,3,115,"BOPALA2"); Steel(v,0,s,99,105,3,15,"BOPALA2"); Steel(v,1,q,92,109,3,28,"BOPALA2"); Steel(v,2,l,95,115,3,15,"BOPALA2");
  // site 6: a flat of the living quarters
  Steel(v,1,q,99,87,3,0,"BOPALAD",189); Monk(v,1,q,97,90); Steel(v,1,q,102,83,2,0,"BOPALA2"); Steel(v,1,q,95,88,4,0,"BOPALA2");
  if(VaultBuild.Door47!=null) a.AttachObjectScript(VaultBuild.Door47,Index["BOPORT47"]);
  foreach(var o in a.Objects[0].Where(o=>(o.Pid>>24)==2&&(o.Pid&0xffffff)==174).ToList()) a.AttachObjectScript(o,Index["BOCADRE"]);
  foreach(var o in a.Objects[0].Where(o=>(o.Pid>>24)==2&&(o.Pid&0xffffff)==171).ToList()) a.AttachObjectScript(o,Index["BOSAS"]);   // the terminal by the great door: one talks one's way in
  a.AttachObjectScript(VaultBuild.Cabinet,Index["BOARCHI"]); a.AttachObjectScript(VaultBuild.Console_,Index["BOCONSO"]); foreach(var o in VaultBuild.Lifts) a.AttachObjectScript(o,Index["BOASCEN"]); foreach(var o in VaultBuild.Hats) a.AttachObjectScript(o,Index["BOCHAPO"]); foreach(var o in VaultBuild.Stock) a.AttachObjectScript(o,Index["BOMAGAS"]);
  int foot=Next(a,0,s,VaultBuild.LadderUp); LinkOut(VaultBuild.LadderUp,number[0],Next(m,2,g,trap),2); LinkOut(trap,number[1],foot,0);
  // No way out of the cave to the world map: the Vault lies under Last Bolt, and one leaves it by the ladder to the tunnels (or by the town map, once the entrance is known).
  v.E=0; Say("vault: no exit grid, ladder foot "+foot);
  // ---- Goodwill
  var w=b.M; int z=w.EnteringTile; Look(Person(b,0,z,63,94,111,3,TEAM,"BOMOISE"),"nmoldd"); Look(Person(b,0,z,65,96,110,5,TEAM,"BONARCI"),"nmlthr"); foreach(var o in Goodwill.Crosses) w.AttachObjectScript(o,Index["BOCROIX"]); foreach(var o in Goodwill.Mounds) w.AttachObjectScript(o,Index["BOTOMBE"]);
  foreach(var (x,y,gun) in new[]{(72,99,94),(68,100,8),(75,100,94)}){ var o=Look(Person(b,0,z,134,x,y,2,ABRI,"BOCLOT"),"hmmetl"); Hold(b,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) b.Item(o,p.AmmoTypePid,1); b.Item(o,40,1); }
  Steel(b,0,z,110,111,3,15,"BOPALAD",189); Monk(b,0,z,106,112); Steel(b,0,z,114,116,2,115,"BOPALA2"); Steel(b,0,z,98,111,4,28,"BOPALA2");
  foreach(var (x,y,what) in new[]{(66,85,284),(125,85,126),(104,85,325)}){ var c=w.Objects[0].First(o=>(o.Pid>>24)==0&&Math.Abs(BuildingGeometry.Hx(o.Tile)-x)<2&&Math.Abs(BuildingGeometry.Hy(o.Tile)-y)<2); b.Item(c,what,2); }
 }
 /// The second zones and the bunker.
 static void Folk2(Town[] q,int[] number){ const int TEAM=231,VILLAGE=234,FORT=236,SQUAD=233,SLAVER=237; int[] elev={0,0,0,0};
  void P(int i,int e,int from,int pid,int x,int y,int rot,int team,string script,string art,int gun=0,int caps=0){ var w=q[i]; var o=Person(w,e,from,pid,x,y,rot,team,script); if(art!=null) Look(o,art); if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,1); } if(caps>0) w.Item(o,41,caps); }
  int s=q[0].M.EnteringTile; P(0,0,s,63,92,130,3,TEAM,"BOANSEL","nmoldd",0,12); P(0,0,s,66,109,71,4,TEAM,"BOBERTI","nfmaxx",7,45); P(0,0,s,66,106,92,4,TEAM,"BOSIMON","nfpeas"); P(0,0,s,159,119,104,3,TEAM,"BOBLAIS",null,0,40); P(0,0,s,65,117,112,1,TEAM,"BOMARCE","nmoldd",0,3);
  foreach(var (x,y,r,a) in new[]{(100,60,2,"nmpeas"),(104,86,5,"nmbrlp"),(80,64,2,"nmpeas"),(96,116,0,"nmbpea"),(119,82,3,"nfpeas"),(80,98,2,"nmbrlp"),(97,78,3,"nfbrlp")}) P(0,0,s,a[1]=='f'?66:65,x,y,r,TEAM,a[1]=='f'?"BORIVF":"BORIVE",a);
  s=q[1].M.EnteringTile; P(1,0,s,66,109,101,4,VILLAGE,"BOZOE","nfpeas"); P(1,0,s,65,109,104,1,VILLAGE,"BOZEPH","nmpeas"); P(1,0,s,217,100,109,3,SLAVER,"BOMALOR","hmlthr",94,180); P(1,0,s,217,104,111,4,SLAVER,"BOMALO2","nmlthr",8,20);
  foreach(var (x,y,r,a,n) in new[]{(102,118,1,"nfbrlp","BOODETT"),(107,120,4,"nmbrlp","BODENIS")}){ q[1].E=0; var o=q[1].Put(1,x==102?66:65,x,y,r,false); o.Data[6]=VILLAGE; q[1].M.AttachObjectScript(o,Index[n]); Look(o,a); }
  foreach(var (x,y,r,a) in new[]{(76,100,2,"nmbpea"),(98,96,3,"nfbrlp"),(86,107,0,"nmbrlp"),(116,110,5,"nmoldd")}) P(1,0,s,65,x,y,r,VILLAGE,x==98||x==116?"BOZERO2":"BOZERO",a);
  s=q[4].M.EnteringTile; P(4,0,s,159,100,106,3,VILLAGE,"BODOLOR",null,0,60); P(4,0,s,179,113,111,2,VILLAGE,"BOHUBER",null,0,25); P(4,0,s,258,74,99,1,VILLAGE,"BOTICKE",null); P(4,0,s,179,92,111,1,VILLAGE,"BOBLAI2",null); foreach(var (x,y,r,pid) in new[]{(70,109,1,159),(118,98,3,179),(86,99,4,159),(104,109,0,258),(125,110,5,159),(66,99,2,179),(100,118,3,159)}) P(4,0,s,pid,x,y,r,VILLAGE,"BONEUF",null);
  s=q[2].M.EnteringTile; P(2,0,s,66,102,97,0,VILLAGE,"BOAGATH","nfpeas"); P(2,0,s,65,102,88,0,VILLAGE,"BOPASE","nmbpea"); P(2,0,s,66,102,91,0,VILLAGE,"BOPASE","nfbrlp"); foreach(var (x,y,r,a) in new[]{(102,103,0,"nmbrlp"),(102,106,0,"nmoldd"),(76,84,2,"nfbrlp"),(92,110,3,"nmpeas")}) P(2,0,s,65,x,y,r,VILLAGE,"BOPASE",a);
  P(2,0,s,66,90,118,1,VILLAGE,"BOCHARI","nfbrlp",0,150); P(2,0,s,65,98,116,4,VILLAGE,"BOBARNA","nmpeas");
  // ---- the bunker
  var b=q[3]; s=b.M.EnteringTile; int one=Quarters.Lift[1], two=Quarters.Lift[2]; void Steel(int e,int from,int x,int y,int rot,int gun,string script,int pid=190,int team=FORT){ var o=Person(b,e,from,pid,x,y,rot,team,script); o.Data[5]=22; if(script=="BOPALAD") o.Data[8]=150; if(gun>0){ Hold(b,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) b.Item(o,p.AmmoTypePid,2); } }
  P(3,0,s,63,96,100,3,FORT,"BOINITI","harobe"); P(3,0,s,63,112,110,2,VILLAGE,"BOONESI","nmoldd"); P(3,0,s,65,101,116,2,VILLAGE,"BOLEONA","nmbrlp"); Steel(0,s,106,101,3,15,"BOPALA2",190,SQUAD); Steel(0,s,90,113,4,28,"BOPALA2",190,SQUAD);
  Steel(1,one,80,83,2,0,"BOFORTE"); P(3,1,one,66,101,113,2,FORT,"BOYSOLD","harobe"); P(3,1,one,65,78,88,0,FORT,"BOINSTR","hmcmbt"); P(3,1,one,66,76,84,1,FORT,"BORECRU","hfcmbt"); P(3,1,one,65,82,78,2,FORT,"BORECRU","hmcmbt"); P(3,1,one,65,86,84,4,FORT,"BORECRU","hmcmbt"); P(3,1,one,66,103,92,3,FORT,"BOFORTE","hfcmbt"); P(3,2,two,65,117,92,3,FORT,"BOFORTE","hmcmbt"); P(3,2,two,65,103,92,3,FORT,"BOFORTE","hmcmbt"); P(3,1,one,65,84,86,5,FORT,"BOFORTE","hmcmbt"); P(3,1,one,68,107,79,3,FORT,"BOARMUR","hfcmbt"); Steel(1,one,117,92,3,28,"BOFORTE"); Steel(1,one,123,92,3,115,"BOFORTE"); b.M.AttachObjectScript(Quarters.ArmoryDoor,Index["BOARMDR"]); foreach(var chest in Quarters.Chests) b.M.AttachObjectScript(chest,Index["BOCOFFR"]); P(3,1,one,63,104,110,3,FORT,"BOCOLAS","harobe"); P(3,1,one,65,97,117,0,FORT,"BOSCRIV","harobe"); P(3,1,one,65,121,112,4,FORT,"BOINFIR","harobe"); P(3,1,one,63,116,112,2,FORT,"BOBRULE","harobe"); Steel(1,one,97,92,3,28,"BOFORTE"); Steel(1,one,117,98,4,0,"BOCOLI2");
  P(3,2,two,63,84,82,3,FORT,"BOMELIS","harobe"); P(3,2,two,63,121,78,3,FORT,"BOANCIE","harobe"); Steel(2,two,115,88,2,115,"BOFORTE"); Steel(2,two,126,88,4,115,"BOFORTE"); P(3,2,two,63,121,111,2,FORT,"BOSCRIV","harobe");
  Steel(2,two,101,111,3,15,"BOPALAD",189,SQUAD); P(3,2,two,63,84,113,3,SQUAD,"BOSCRIB","harobe"); Steel(2,two,96,112,2,28,"BOPALA2",190,SQUAD); Steel(2,two,107,112,4,15,"BOPALA2",190,SQUAD); Steel(2,two,97,92,3,115,"BOFORTE");
  foreach(var o in Quarters.Lifts) b.M.AttachObjectScript(o,Index["BOLIFT2"]);
  void In(int i,int e,int x,int y,params (int pid,int n)[] what){ var c=q[i].M.Objects[e].Where(o=>(o.Pid>>24)==0).OrderBy(o=>Math.Abs(BuildingGeometry.Hx(o.Tile)-x)+Math.Abs(BuildingGeometry.Hy(o.Tile)-y)).First(); foreach(var w in what) q[i].Item(c,w.pid,w.n); }
  In(0,0,77,57,(41,14),(81,1)); In(0,0,80,75,(284,1)); In(0,0,118,77,(41,31),(125,1)); In(3,1,73,120,(29,1),(41,18)); In(3,1,76,121,(40,1)); In(3,1,115,106,(48,1),(40,2));
  foreach(var o in Quarters.Holes) q[0].M.AttachObjectScript(o,Index["BOTROU"]);
  // ---- on foot from one zone to the next: see Gates.cs
 }
 /// Families at home, children, dogs and chickens: every zone has the people its dialogues talk about.
 static void Crowdfolk(Town home,Town[] v,Town[] q,Town vault){ const int TEAM=231,ABRI=232,VILLAGE=234;
  void P(Town w,int pid,int x,int y,string script,string art,int team=VILLAGE){ var o=Person(w,0,w.M.EnteringTile,pid,x,y,(x+y)%6,team,script); if(art!=null) Look(o,art); }
  void Man(Town w,string script,int team,params (int x,int y,string art)[] l){ foreach(var z in l) P(w,65,z.x,z.y,script,z.art,team); }
  void Woman(Town w,string script,int team,params (int x,int y,string art)[] l){ foreach(var z in l) P(w,66,z.x,z.y,script,z.art,team); }
  void Kids(Town w,int team,params (int x,int y)[] l){ int i=0; foreach(var z in l) P(w,i++%2==0?53:52,z.x,z.y,"BOENFAN",null,team); }
  void Beasts(Town w,int pid,params (int x,int y)[] l){ foreach(var z in l) P(w,pid,z.x,z.y,"BOBETE",null,0); }
  const int DOG=9; // no hens: the game's "Chicken" is drawn as a deathclaw (Rose's joke in Modoc)
  // Last Bolt: three workers share the dormitory, the mayor lives alone, two women talk at Firmin's door.
  Man(home,"BOHABIT",TEAM,(86,121,"nmpeas"),(89,122,"nmbrlp"),(92,121,"nmbpea"),(76,76,"nmbpea"),(66,108,"nmpeas"),(99,99,"nmoldd")); Woman(home,"BOVILLA",TEAM,(88,99,"nfpeas"),(90,100,"nfbrlp"),(114,128,"nfpeas")); Kids(home,TEAM,(86,104),(88,105),(97,113)); Beasts(home,DOG,(112,126));
  // The Rivets: three men to a shack, a family next door, and the last house on the left empty: its tenant is in the graveyard, or on a skewer.
  Man(q[0],"BORIVE",TEAM,(82,62,"nmbrlp"),(84,65,"nmpeas"),(80,79,"nmpeas"),(106,75,"nmbrlp"),(107,78,"nmpeas"),(98,104,"nmoldd")); Woman(q[0],"BORIVF",TEAM,(82,81,"nfpeas"),(108,74,"nfbrlp")); Kids(q[0],TEAM,(84,82),(97,90),(99,92)); P(q[0],65,72,100,"BOCLOVI","nmbpea",TEAM); P(q[0],66,117,134,"BOROSAL","nfbrlp",TEAM); Beasts(q[0],DOG,(110,75));
  // Loggerheads: the same on both sides. A family, then an empty house (Odette's, Denis's: they are in the slaver's pen), then somebody alone.
  Woman(v[0],"BOPAIR",VILLAGE,(75,90,"nfpeas"),(77,92,"nfbrlp"),(100,75,"nfpeas"),(108,99,"nfbrlp")); Man(v[0],"BOIMPA",VILLAGE,(75,119,"nmpeas"),(77,121,"nmbrlp"),(100,138,"nmpeas"),(104,109,"nmoldd")); P(v[0],65,78,120,"BOANICE","nmbpea"); P(v[0],66,116,91,"BOLEONI","nfbrlp"); P(v[0],64,133,105,"BOPERPE","nfpeas"); Kids(v[0],VILLAGE,(78,90),(78,118),(96,103),(95,105)); Beasts(v[0],DOG,(100,104));
  // The Zero: a couple, a family of three, two houses nobody wanted.
  Man(q[1],"BOZERO",VILLAGE,(85,91,"nmpeas"),(65,119,"nmbpea")); Woman(q[1],"BOZERO",VILLAGE,(87,92,"nfpeas"),(67,121,"nfbrlp")); Kids(q[1],VILLAGE,(68,118)); P(q[1],63,80,92,"BOGEDEO","nmoldd"); foreach(var (x,y,a,who) in new[]{(92,99,"nmbrlp","BOCASIM"),(95,100,"nmpeas","BOCORDE"),(94,97,"nmlthr","BOCORDE")}){ var o=Person(q[1],0,q[1].M.EnteringTile,65,x,y,4,236,who); Look(o,a); Hold(q[1],o,5); } Beasts(q[1],DOG,(76,107));
  // Providence: the hall is full, three men share a house, and the house of Lazare, who was driven out, stays empty.
  Man(v[1],"BOPROVH",VILLAGE,(103,84,"nmfatt"),(99,81,"nmbsnp"),(110,97,"nmoldd"),(77,118,"nmbpea"),(80,119,"nmfatt"),(90,98,"nmbsnp")); Kids(v[1],VILLAGE,(98,97),(100,98)); P(v[1],66,110,94,"BOHONOR","nfpeas");
  // The Not-Yets: three sleep in one shack by turns, the others wait in line.
  Man(q[2],"BOPASE",VILLAGE,(102,109,"nmpeas"),(125,86,"nmbpea")); Woman(q[2],"BOPASE",VILLAGE,(102,112,"nfbrlp"),(123,84,"nfpeas")); Kids(q[2],VILLAGE,(126,83)); P(q[2],65,102,94,"BOPLACI","nmoldd");
  // Tribute, around the bunker: families in the shacks and the tents, children, a dog, the geckos in their pen; and the Roadcutters who sit there once the bunker has fallen.
  Man(q[3],"BOTRIBU",VILLAGE,(118,100,"nmpeas"),(70,92,"nmbpea"),(126,76,"nmbrlp"),(76,126,"nmoldd"),(132,98,"nmpeas"),(119,112,"nmbpea"),(74,83,"nmoldd"),(132,76,"nmpeas"),(144,70,"nmbrlp"),(64,117,"nmpeas"),(106,124,"nmbpea"),(90,123,"nmbrlp")); Woman(q[3],"BOTRIBU",VILLAGE,(120,102,"nfpeas"),(72,94,"nfbrlp"),(128,78,"nfpeas"),(134,100,"nfbrlp"),(124,111,"nfbrlp"),(78,85,"nfpeas"),(140,78,"nfbrlp"),(58,109,"nfpeas"),(110,112,"nfpeas"));
  // The caravan that brings what the village cannot grow: two wagons, two brahmin, a master and his guards.
  Man(q[3],"BOCARAV",VILLAGE,(84,117,"nmbpea"),(79,116,"nmlthr"),(69,114,"hmmetl")); foreach(var (x,y) in new[]{(81,115),(73,114)}){ q[3].E=0; var o=q[3].Put(1,10,x,y,2,false); o.Data[6]=0; q[3].M.AttachObjectScript(o,Index["BOBETE"]); } Kids(q[3],VILLAGE,(110,116),(112,118),(124,80)); Beasts(q[3],DOG,(108,114)); foreach(var (x,y) in new[]{(88,130),(92,132),(90,129),(87,133)}){ q[3].E=0; var o=q[3].Put(1,80,x,y,(x+y)%6,false); o.Data[6]=0; q[3].M.AttachObjectScript(o,Index["BOBETE"]); }   // inside the closed pen: put there, not walked there
  foreach(var (x,y,a,g) in new[]{(72,120,"hmlthr",8),(75,121,"hmlthr",94),(70,118,"hmlthr",94),(73,123,"hmmetl",9)}){ var o=Person(q[3],0,q[3].M.EnteringTile,a=="hmmetl"?46:71,x,y,1,237,"BOEMBUS"); Look(o,a); Dress(q[3],o); Hold(q[3],o,g); if(Db.TryGet(g,out var gp)&&gp.AmmoTypePid>0) q[3].Item(o,gp.AmmoTypePid,1); }
  foreach(var (x,y,a,g) in new[]{(98,100,"hmlthr",9),(104,102,"hmlthr",94),(92,104,"hmlthr",8),(110,104,"hmmetl",9)}){ var o=Person(q[3],0,q[3].M.EnteringTile,a=="hmmetl"?46:71,x,y,(x+y)%6,235,"BOCOUP2"); Look(o,a); Dress(q[3],o); Hold(q[3],o,g); if(Db.TryGet(g,out var gp)&&gp.AmmoTypePid>0) q[3].Item(o,gp.AmmoTypePid,1); }
  // Nine Hundred: couples of a hundred and sixty-four years, three who share, and the houses of those still waiting in line.
  foreach(var (x,y,pid) in new[]{(100,145,159),(105,143,179),(109,87,179),(111,88,159),(110,86,258),(73,123,179),(75,124,159),(114,124,179),(132,104,159)}) P(q[4],pid,x,y,"BONEUF",null); P(q[4],159,69,87,"BOHECTO",null); P(q[4],258,71,89,"BOHERMI",null);
  // The two bars: the Last Glass in the Rivets (Last Bolt), the Bicentennial at Nine Hundred. Each keeper has a stock, and two regulars.
  { var o=Person(q[0],0,q[0].M.EnteringTile,65,119,113,3,TEAM,"BOGASTO"); Look(o,"nmbrlp"); Person(q[0],0,q[0].M.EnteringTile,LolaAt.pid,LolaAt.x,LolaAt.y,3,TEAM,"BOLOLAA"); q[0].Item(o,124,8); q[0].Item(o,125,5); q[0].Item(o,106,4); Man(q[0],"BORIVE",TEAM,(115,114,"nmpeas"),(122,119,"nmbpea"),(116,121,"nmoldd"),(109,118,"nmbrlp")); Woman(q[0],"BORIVF",TEAM,(119,117,"nfpeas"));
    o=Person(q[4],0,q[4].M.EnteringTile,258,134,79,3,VILLAGE,"BOGINET"); Person(q[4],0,q[4].M.EnteringTile,PradelAt.pid,PradelAt.x,PradelAt.y,3,VILLAGE,"BOPRADE"); Look(Person(q[4],0,q[4].M.EnteringTile,VioletteAt.pid,VioletteAt.x,VioletteAt.y,3,VILLAGE,"BOVIOLE"),Ghoul.Name); q[4].Item(o,124,6); q[4].Item(o,125,6); q[4].Item(o,106,6); foreach(var (x,y,pid) in new[]{(122,80,159),(125,88,179),(130,89,258),(135,88,179),(129,95,159)}) P(q[4],pid,x,y,"BONEUF",null); }
  // forty-three people live in the Vault: three more at the tables and the screens
  int k=0; foreach(var (x,y) in new[]{(108,89)}){ var o=Person(vault,2,VaultBuild.Lift[2],66,x,y,(x+y)%6,ABRI,"BORECLA"); Look(o,"nfvalt"); k++; }
 }
 /// ./build.sh ssl: writes and compiles every script without the game. Maps, places and items get stand-in numbers.
 public static void Scripts0(){ Dry=true; for(int i=0;i<8;i++) Dsl.Numbers[new[]{"A_DB","A_AB","A_BE","A_VV","A_PR","A_PE","A_BK","A_NC"}[i]]=60+i; Dsl.Numbers["A_RL"]=68; Dsl.Numbers["M_RL"]=181; Dsl.Numbers["A_AV"]=69; Dsl.Numbers["M_AV"]=182; Dsl.Numbers["A_EG"]=70; Dsl.Numbers["M_EG"]=183; int k=170; foreach(var n in new[]{"M_DB","M_AB","M_BE","M_VV","M_PR","M_PE","M_RI","M_ZE","M_PA","M_BK","M_NC"}) Dsl.Numbers[n]=k++; int pid=700; foreach(var n in new[]{"TAG","FIOLE","DOSSIER","LOG","REMEDE","RAPV","RAPP","FICHE","BILAN","CLE","COEUR","CAISSE","PAIN"}) Dsl.Items[n]=pid++; IrisPid=1<<24|500; Dsl.Items["IRISPID"]=IrisPid;
  Scripts(Gates.Car("BOULON2")); MapScripts(); Late(); foreach(string z in HandsOf.Keys){ string f=Paths.Full("work/ssl/"+(z=="BOULON2"?"boulon":z.ToLowerInvariant())+".ssl"); if(!File.Exists(f)||!File.ReadAllText(f).Contains("set_proto_data")) Say("!!! "+z+" : le script de carte ne rend pas ses machines utilisables"); } Say(Index.Count+" scripts in work/ssl"+(Untold.Count>0?", NO ENGLISH for "+Untold.Count+" texts: "+string.Join(" / ",Untold.Take(5)):"")); }
 /// The Relay, far to the southeast: Carmin, his Roadcutters, and the brahmins of the caravans.
 public static void RelayFolk(Town c){ const int RAIDER=235; int s=c.M.EnteringTile; MapObject R(int pid,int x,int y,int r,string script,string art,int gun){ var o=Person(c,0,s,pid,x,y,r,RAIDER,script); Look(o,art); Dress(c,o); if(gun>0){ Hold(c,o,gun); Db.TryGet(gun,out var gp); if(gp.AmmoTypePid>0) c.Item(o,gp.AmmoTypePid,1); } return o; }
  R(ChiefM&0xffffff,100,98,3,"BOCARMI","hmcmbt",23); foreach(var (x,y,a,g) in new[]{(96,104,"hmlthr",9),(106,102,"hmmetl",9),(110,94,"hmmetl",94),(92,96,"hflthr",8),(104,90,"hmlthr",94),(112,104,"hmlthr",6)}) R(a.Contains("metl")?46:71,x,y,(x+y)%6,"BOCOUPE",a,g);
  foreach(var (x,y) in new[]{(84,112),(88,114),(86,110)}){ var o=Person(c,0,s,10,x,y,(x+y)%6,0,"BOBETE"); } }
 /// The forward post of the Brotherhood on the caravan road: two paladins in power armor and an initiate in combat armor, heavily armed.
 /// The blue box of Church-City. Fallout 2 keeps the prototype of the first game's police box but not its picture ("unused art"):
 /// the mod draws one, in the game's own perspective (a steep side and a shallow front), with the game's palette.
 static void Cabin(){ string real=Path.Combine(Environment.GetEnvironmentVariable("FALLOUT1_ART")??"../f1","art/scenery/tardis.frm");
  // Fabien owns Fallout 1: its own picture, taken from his copy by tools/undat1.py, is used when it is there (it never goes into git).
  if(File.Exists(real)){ GameList.Write(Fs,"art/scenery/tardis.frm",File.ReadAllBytes(real),false,true); Say("cabin: the picture of Fallout 1"); return; }
  uint[] pal=T.Art.PaletteArgb; const int W=41,HH=100; var px=new byte[W*HH];
  byte Near(int r,int g,int b){ int best=1; long d=long.MaxValue; for(int i=1;i<229;i++){ uint c=pal[i]; int dr=(int)((c>>16)&255)-r,dg=(int)((c>>8)&255)-g,db=(int)(c&255)-b; long e=dr*dr+dg*dg+db*db; if(e<d){d=e;best=i;} } return (byte)best; }
  void Dot(int x,int y,byte c){ if(x>=0&&x<W&&y>=0&&y<HH) px[y*W+x]=c; }
  byte front=Near(34,62,150),side=Near(22,40,104),top=Near(52,86,176),edge=Near(14,24,66),glass=Near(196,206,214),dim=Near(120,132,150),black=Near(12,12,16),white=Near(230,230,230),lamp=Near(236,226,150);
  bool Panel(int u,int v,int c0,int c1,int c2,int c3,out bool rim){ rim=false; foreach(var (a,b) in new[]{(12,24),(28,40),(44,56),(59,67)}) if(v>=a&&v<=b&&((u>=c0&&u<=c1)||(u>=c2&&u<=c3))){ rim=v==a||v==b||u==c0||u==c1||u==c2||u==c3; return true; } return false; }
  // the top: a parallelogram, a little wider than the walls
  for(int y=8;y<30;y++) for(int x=0;x<W;x++){ double u=x-1,v=y-21; double s=(u*-10-v*14)/(24*-10-6*14.0), t2=(24*v-6*u)/(24*-10-6*14.0); if(s>=-0.04&&s<=1.04&&t2>=-0.04&&t2<=1.04) Dot(x,y,top); }
  // the front, along the shallow line, then the side, along the steep one
  for(int u=0;u<24;u++) for(int v=0;v<70;v++){ int x=1+u,y=21+u/4+v; byte c=front; if(u==0||v==0||v==69) c=edge; else if(v>=3&&v<=8) c=(v>=5&&v<=6&&u>3&&u<21&&u%2==0)?white:black; else if(Panel(u,v,3,10,13,21,out bool rim)) c=rim?edge:(v<26?glass:front); if(u==12&&v>9) c=edge; if(u==14&&v>=40&&v<=42) c=white; Dot(x,y,c); }
  for(int u=0;u<14;u++) for(int v=0;v<70;v++){ int x=25+u,y=27-u*10/14+v; byte c=side; if(u==0||u==13||v==0||v==69) c=edge; else if(v>=3&&v<=8) c=black; else if(Panel(u,v,2,5,8,11,out bool rim)) c=rim?edge:(v<26?dim:side); Dot(x,y,c); }
  // the lamp
  for(int y=6;y<14;y++) for(int x=19;x<23;x++) Dot(x,y,y<8?edge:lamp);
  GameList.Write(Fs,"art/scenery/tardis.frm",FrmPicture.Pack(px,W,HH,0,6,0,0),false,true); Say("cabin drawn"); }
 /// Church-City: the keeper, the heretic, the sexton, and ten faithful, six of them in the pews.
 public static void ChurchFolk(Town c){ const int VILLAGE=234; int s=c.M.EnteringTile;
  Look(Person(c,0,s,65,113,87,2,VILLAGE,"BOHORAC"),"nmoldd"); Look(Person(c,0,s,65,116,86,4,VILLAGE,"BOTIBER"),"nmbrlp"); Look(Person(c,0,s,66,120,122,4,VILLAGE,"BOCLEME"),"nfpeas");
  foreach(var (x,y,a) in new[]{(114,92,"nmpeas"),(114,96,"nfpeas"),(114,100,"nmbpea"),(110,94,"nfbrlp"),(118,94,"nmoldd"),(110,100,"nmpeas"),(88,118,"nfpeas"),(100,114,"nmbrlp"),(76,114,"nfbrlp"),(110,116,"nmbpea")}) Look(Person(c,0,s,a[1]=='f'?66:65,x,y,5,VILLAGE,"BOZELOT"),a); }
 public static void OutpostFolk(Town c){ const int FORT=236; int s=c.M.EnteringTile; foreach(var (pid,x,y,r,art,gun) in new[]{(190,100,98,3,(string)null,28),(190,106,102,2,(string)null,115),(65,96,102,4,"hmcmbt",15)}){ var o=Person(c,0,s,pid,x,y,r,FORT,"BOAVANT"); o.Data[5]=22; if(art!=null) Look(o,art); Hold(c,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) c.Item(o,p.AmmoTypePid,3); } }

 /// What stands where one arrives: a sign with something to read, somewhere to leave the car, somebody at the gate. Every drawing was looked at first (work/captures/ref).
 static void Welcome(Town home,Town[] v,Town[] q,Town be){ const int VILLAGE=234,RAIDER=235;
  void Sign(Town w,int id,int x,int y){ w.E=0; w.M.AttachObjectScript(w.S(id,x,y),Index["BOPANNO"]); }
  void Set(Town w,params (int id,int x,int y)[] all){ w.E=0; foreach(var (id,x,y) in all) w.S(id,x,y); }
  void Who(Town w,int pid,int x,int y,string script,string art,int team)=>Look(Person(w,0,w.M.EnteringTile,pid,x,y,(x+y)%6,team,script),art);
  Sign(home,203,56,97); Set(home,(1,61,96),(7,54,97),(323,55,90));                                   // the guard's fire, the factory's truck
  { be.E=0; be.M.AttachObjectScript(be.Put(0,128,ChestAt.x,ChestAt.y),Index["BODISQU"]); q[3].M.AttachObjectScript(q[3].M.Objects[0].First(o=>o.Pid==(2<<24|18)&&o.Tile==BuildingGeometry.Tile(99,95)),Index["BOPORTB"]); }
  Sign(be,202,58,100); Set(be,(410,54,110),(257,62,100));                                              // a car nobody came back for
  Sign(v[0],203,62,98); Sign(v[0],204,62,108); Who(v[0],66,64,99,"BOPAIR","nfpeas",VILLAGE); Who(v[0],65,64,107,"BOIMPA","nmpeas",VILLAGE);   // one welcome on each side of the fence
  Sign(v[1],202,54,97); Set(v[1],(250,51,98),(250,51,107)); Who(v[1],65,58,99,"BOPROVH","nmfatt",VILLAGE);   // two lamps for a gate
  Sign(v[2],201,58,110); Set(v[2],(228,52,114),(224,66,116),(7,60,113)); { var o=Person(v[2],0,v[2].M.EnteringTile,71,61,110,3,RAIDER,"BOPARK"); Look(o,"hmlthr"); Dress(v[2],o); Hold(v[2],o,7); } Who(v[2],66,82,106,"BOURSUL","nfbrlp",VILLAGE);   // the car park of the Tollhouse
  Sign(q[0],203,94,48); Sign(q[0],203,94,137); Set(q[0],(1,106,50),(7,107,52),(368,92,52));
  { var cart=q[0].M.Objects[0].First(o=>o.Pid==(2<<24|368)); q[0].M.AttachObjectScript(cart,Index["BOBROUE"]); q[0].E=0; q[0].M.AttachObjectScript(q[0].S(904,PumpAt.x,PumpAt.y),Index["BOPOMPE"]); }
  q[1].M.AttachObjectScript(q[1].M.Objects[0].First(o=>o.Pid==(2<<24|77)&&o.Tile==BuildingGeometry.Tile(104,124)),Index["BOPORTC"]);
  Sign(q[1],205,52,110); Set(q[1],(101,50,112),(101,55,111),(368,57,113));
  Sign(q[2],205,92,138); Sign(q[2],205,62,89); Who(q[2],65,64,97,"BOPASE","nmoldd",VILLAGE); Set(q[2],(1,84,138)); Who(q[2],65,95,136,"BOPASE","nmpeas",VILLAGE); Who(q[2],66,97,133,"BOPASE","nfbrlp",VILLAGE);   // the end of the line
  Sign(q[3],201,50,113); foreach(var (x,y,r) in new[]{(88,78,5),(112,78,1),(88,100,4),(112,100,2)}){ q[3].E=0; var o=q[3].Put(1,470,x,y,r,false); o.Data[6]=236; q[3].M.AttachObjectScript(o,Index["BOTOUR"]); }   // the turrets of the Brotherhood, on its side in a fight
  Sign(q[4],203,58,93); foreach(int x in new[]{64,84,104,124}) Set(q[4],(257,x+2,93)); foreach(int x in new[]{48,68,88,108}) Set(q[4],(257,x+2,129)); Set(q[4],(243,62,93),(243,102,129),(226,92,102),(2311,62,138));   // mailboxes, hydrants, and the cars of 2077 still parked
 }
 /// The signs of the three places built later.
 static void Signs(Town relay,Town post,Town church){ foreach(var (w,id,x,y) in new[]{(relay,203,54,115),(post,201,58,102),(church,203,56,109)}){ w.E=0; w.M.AttachObjectScript(w.S(id,x,y),Index["BOPANNO"]); } }
 static Town town; static Town[] villages;
 /// Who lives in the three villages.
 static void Folk(Town[] t){ const int VILLAGE=234,RAIDER=235; void P(int i,int pid,int x,int y,int rot,string script,string art,int gun=0,int item=0){ var w=t[i]; var o=Person(w,0,w.M.EnteringTile,pid,x,y,rot,i==2&&script!="BOPOTEA"&&script!="BOFILE"?RAIDER:VILLAGE,script); if(art!=null) Look(o,art); if(i==2&&script!="BOPOTEA"&&script!="BOFILE") Dress(w,o); if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,1); } if(item>0) w.Item(o,41,item); }
  P(0,66,78,99,3,"BOHORTE","nfpeas",item:30); P(0,65,78,109,0,"BOACHIL","nmpeas",item:25); P(0,63,95,104,4,"BOCELES","nmbsnp"); foreach(var (x,y,r) in new[]{(98,99,3),(116,99,2),(118,88,4),(88,99,3)}) P(0,66,x,y,r,"BOPAIR",(x+y)%2==0?"nfbrlp":"nfpeas"); foreach(var (x,y,r) in new[]{(96,109,0),(114,109,5),(118,118,3),(88,110,0)}) P(0,65,x,y,r,"BOIMPA",(x+y)%2==0?"nmbrlp":"nmpeas");
  P(1,65,107,92,4,"BOMAIRE","nmnice"); P(1,65,105,93,4,"BOPOLIC","nmcopp",item:5); P(1,65,109,93,4,"BOPOLIC","nmcopp",item:5); P(1,65,54,103,5,"BOPOLIC","nmcopp",item:5); P(1,66,105,76,3,"BOFELIC","nfbrlp",item:120); P(1,63,78,93,3,"BOSERAP","nmfatt"); P(1,63,60,115,4,"BOLAZAR","nmbpea"); foreach(var (x,y,r,a) in new[]{(100,79,0,"nfbrlp"),(110,82,0,"nfpeas"),(108,95,2,"nfpeas"),(107,111,4,"nfpeas"),(90,111,1,"nfbrlp"),(118,121,3,"nfpeas"),(100,96,3,"nfpeas")}) P(1,66,x,y,r,"BOPROV",a);
  P(2,ChiefF&0xffffff,92,103,4,"BOPRUDE","hfcmbt",94,60); foreach(var (x,y,r,g,a) in new[]{(87,98,4,94,"hmlthr"),(87,107,4,9,"hmmetl"),(94,94,3,9,"hmlthr"),(100,96,2,8,"hfmetl"),(104,119,3,94,"hmlthr"),(78,86,2,6,"hmlthr")}) P(2,a.Contains("metl")?46:71,x,y,r,"BOIMPR",a,g,12); P(2,71,76,103,4,"BOCOLIN","hmlthr",8,3); P(2,65,98,109,3,"BOPOTEA","nmbpea",0,2); foreach(var (x,y,r,a) in new[]{(80,105,1,"nmbrlp"),(77,106,1,"nfpeas"),(74,106,1,"nmpeas")}) P(2,a[1]=='f'?66:65,x,y,r,"BOFILE",a,0,50);
  t[1].M.AttachObjectScript(Villages.Bounty,Index["BOMANNE"]); t[2].M.AttachObjectScript(Villages.Board,Index["BOCALEN"]); t[0].M.AttachObjectScript(Villages.Letters1,Index["BOAFFIC"]); t[0].M.AttachObjectScript(Villages.Letters2,Index["BOAFFIC"]);
  void In(int i,int x,int y,params (int pid,int n)[] what){ var c=t[i].M.Objects[0].Where(o=>(o.Pid>>24)==0).OrderBy(o=>Math.Abs(BuildingGeometry.Hx(o.Tile)-x)+Math.Abs(BuildingGeometry.Hy(o.Tile)-y)).First(); foreach(var w in what) t[i].Item(c,w.pid,w.n); }
  In(0,75,85,(41,22),(436,1)); In(0,75,114,(41,21),(436,1)); In(0,116,85,(284,2)); In(0,116,114,(284,3)); In(1,132,88,(41,64),(106,2)); In(2,110,118,(40,1),(41,35)); In(2,107,113,(236,1),(98,1));
 }
}
