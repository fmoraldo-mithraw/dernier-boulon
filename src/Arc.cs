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
 static void Text(string name,DialogueDocument doc){ Both(en=>GameList.Write(Fs,"text/english/dialog/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false));
  // sfall reads this file instead for a heroine (FemaleDialogMsgs in ddraw.ini).
  if(doc.Entries.Any(e=>Sexes.IsMatch(e.Text??""))){ woman=true; try { Both(en=>GameList.Write(Fs,"text/english/dialog_female/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false)); } finally { woman=false; } } }
 /// Texts of the game's own lists, in both languages.
 static void Lists(string file,IDictionary<int,string> texts){ Both(en=>GameList.SetTexts(Fs,"text/english/game/"+file+".msg",texts.ToDictionary(t=>t.Key,t=>{var w=Two(t.Value); return en?w.en:w.fr;}))); }
 static void Fresh()=>T.Db=ProtoDatabase.Load(GameFileSystem.Open(T.Root));

 // ---- items and Iris
 static void Items(){
  void Item(string key,int like,int cost,int weight,string name,string about){ T.Db.TryGet(like,out var p); byte[] raw=Fs.ReadFile("proto/items/"+p.FileName); var rec=ProtoRecord.Read(0,raw,false); var saved=rec.Clone(); rec.Name=Two(name).fr; rec.Description=Two(about).fr; saved.Name=p.Name; saved.Description=p.Description; if(rec.Field("cost")!=null) rec.Set("cost",cost); int pid=ProtoWriter.Duplicate(Fs,T.Db,T.Art,p,rec,saved); Fresh(); T.Db.TryGet(pid,out var made); int id=made.MessageId; In("english",()=>GameList.SetTexts(Fs,"text/english/game/pro_item.msg",new Dictionary<int,string>{{id,Two(name).en},{id+1,Two(about).en}})); Dsl.Items[key]=pid; Say("item "+key+" "+pid+" text "+id); }
  Item("TAG",56,5,0,"Etiquette d'oreille R-1¦Ear tag R-1","Une étiquette de métal, percée. \"R-1. Abri 47. Si vous trouvez ce sujet, courez.\"¦A punched metal tag. \"R-1. Vault 47. If you find this subject, run.\"");
  Item("FIOLE",126,50,0,"Fiole de Sérénité-7¦Vial of Serenity-7","Un liquide bleu, très calme. L'étiquette précise : \"Ne pas goûter, même si ça vous semble une bonne idée. Surtout si ça vous semble une bonne idée.\"¦A blue liquid, very calm. The label says: \"Do not taste, even if it seems like a good idea. Especially if it seems like a good idea.\"");
  Item("DOSSIER",448,0,1,"Dossier de Vasseur¦Vasseur's file","Une chemise jaunie : \"Correspondance avec le siège\". Elle est presque vide, et c'est tout le problème.¦A yellowed folder: \"Correspondence with headquarters\". It's almost empty, and that's the whole problem.");
  Item("LOG",294,0,0,"Journal de Bonne-Entente¦Goodwill log","L'holodisque d'un observateur. Les dernières entrées sont plus courtes que les autres.¦An observer's holodisk. The last entries are shorter than the others.");
  Item("REMEDE",440,150,0,"Remède pour les poumons¦Lung remedy","\"Aérosol 12 : antidote. Ne pas distribuer.\" Le mot \"pas\" est souligné deux fois.¦\"Aerosol 12: antidote. Do not distribute.\" The word \"not\" is underlined twice.");
  Item("RAPV",448,0,1,"Rapport de Vis-à-Vis¦Loggerheads report","Quatorze ans de querelles, en colonnes. Dans la marge du dernier cahier : "+(char)34+"Ils n'ont plus besoin de nous."+(char)34+"¦Fourteen years of quarrels, in columns. In the margin of the last notebook: "+(char)34+"They don't need us any more."+(char)34);
  Item("RAPP",448,0,1,"Rapport de Providence¦Providence report","Vingt ans de rapports identiques : "+(char)34+"Gratitude : néant."+(char)34+"¦Twenty years of identical reports: "+(char)34+"Gratitude: none."+(char)34);
  Item("FICHE",448,0,0,"Fiche de sélection¦Selection form","Site 5. Sujet : Firmin, marchand. "+(char)34+"Ce qu'il a de plus précieux : voir rapport Delmas, page 4. Retrait proposé : l'enfant."+(char)34+" Au crayon : "+(char)34+"Excellente plume !"+(char)34+"¦Site 5. Subject: Firmin, merchant. "+(char)34+"Most precious possession: see Delmas report, page 4. Proposed withdrawal: the child."+(char)34+" In pencil: "+(char)34+"Beautifully written!"+(char)34);
  Item("BILAN",448,0,1,"Bilan des quatre sites¦Findings from the four sites","Cent soixante ans de recherche, résumés par Auguste en une ligne : "+(char)34+"Le groupe témoin allait bien."+(char)34+"¦A hundred and sixty years of research, summed up by Auguste in one line: "+(char)34+"The control group was fine."+(char)34);
  Item("CLE",298,0,0,"Clé des archives¦Archive key","Une petite clé, accrochée à un bonbon fossilisé.¦A small key, stuck to a fossilized sweet.");
  Item("COEUR",253,500,3,"Coeur d'écoute¦Listening Core","Une pièce de cuivre et de verre, tiède, qui bat. Quand on parle à côté, elle bat plus vite.¦A piece of copper and glass, warm and beating. When you talk near it, it beats faster.");
  Item("CAISSE",566,5,0,"Matériel Vault-Tec classé¦Classified Vault-Tec equipment","\"CLASSE. Coniforme. Quatre mille unités.\" Ca ne pèse presque rien, et ça froufroute.¦\"CLASSIFIED. Coniform. Four thousand units.\" It weighs next to nothing, and it rustles.");
  Item("PAIN",550,20,3,"Relique 213¦Relic 213","Un grille-pain chromé. Une étiquette dit : \"Arme probable. Ne pas brancher.\" Il y a des miettes.¦A chrome toaster. A tag says: \"Probable weapon. Do not plug in.\" There are crumbs.");
 }
 public static int IrisPid;
 static int ArtOf(string name){ string[] l=ProtoDatabase.SplitLines(Fs.ReadFile("art/critters/critters.lst")); int i=Array.FindIndex(l,x=>x.Split(',')[0].Trim().Equals(name,StringComparison.OrdinalIgnoreCase)); if(i<0) throw new Exception("no art "+name); return 1<<24|i; }
 static void IrisProto(){
  const string list="proto/critters/critters.lst"; string[] lines=ProtoDatabase.SplitLines(Fs.ReadFile(list)); int line=lines.Length+1; T.Db.TryGet(1<<24|66,out var like); byte[] raw=(byte[])Fs.ReadFile("proto/critters/"+like.FileName).Clone(); void W(int word,int v)=>FrmPicture.Be(raw,word*4,v,4); int text=line*100;
  // her own way of fighting
  string ai=L1.GetString(Fs.ReadFile("data/ai.txt")); int packet=Regex.Matches(ai,@"(?mi)^[ \t]*packet_num[ \t]*=[ \t]*(\d+)").Cast<Match>().Max(x=>int.Parse(x.Groups[1].Value))+1;
  int first=0; Both(en=>first=Math.Max(first,DialogueDocument.Read("combatai.msg",Fs.ReadFile("text/english/game/combatai.msg")).Entries.Max(e=>e.Id))); first=(first/100+1)*100;
  string[][] says={ new[]{"Je note : ça fait mal.¦Noted: it hurts.","Aïe ! C'est bien documenté, pourtant !¦Ow! And this is so well documented!","Douleur : sept sur dix. Non. Huit.¦Pain: seven out of ten. No. Eight.","Le simulateur ne faisait pas ça !¦The simulator never did that!"}, new[]{"Je recule pour mieux observer !¦Stepping back for a better view!","Repli méthodologique !¦Methodological retreat!","Je change d'échantillon !¦Changing samples!"}, new[]{"Rien de personnel. C'est pour les statistiques.¦Nothing personal. It's for the statistics.","Un, deux... on tire à trois, ou après trois ?¦One, two... do we shoot on three, or after three?","Pardon d'avance !¦Sorry in advance!","Sujet hostile. Je confirme : très hostile.¦Hostile subject. I confirm: very hostile."}, new[]{"Raté. Je recommence l'expérience.¦Missed. Repeating the experiment.","C'était le tir de contrôle.¦That was the control shot.","Marge d'erreur !¦Margin of error!"}, new[]{"Excusez-moi, je passe.¦Excuse me, coming through.","Position trois, comme dans le manuel.¦Position three, like in the manual."} };
  var set=new FollowerSetup{Pid=1<<24|line,Name="IRIS",FirstPacket=packet-4,FirstLine=first,Chance=30,BestWeapon=4,Keeps=0,Targets=0,Drugs=2,FleeAt=3}; for(int i=0;i<says.Length;i++) set.Says[i]=string.Join("\n",says[i].Select(z=>Two(z).fr));
  string p=set.Packet(4); GameList.Write(Fs,"data/ai.txt",L1.GetBytes(ai+(ai.EndsWith("\n")?"":"\r\n")+"\r\n"+p),false,false);
  var words=new Dictionary<int,string>(); for(int i=0;i<says.Length;i++) for(int k=0;k<says[i].Length;k++) words[first+i*10+k]=says[i][k]; Lists("combatai",words);
  W(0,1<<24|line); W(1,text); W(2,ArtOf("hfjmps")); W(7,-1); W(8,-1); W(9,packet); W(10,0); W(11,0); int[] spec={5,8,5,6,8,7,6}; for(int i=0;i<7;i++) W(12+i,spec[i]); for(int i=0;i<35;i++) W(47+i,0);
  W(19,42); W(20,8); W(21,7); W(24,150); W(25,2); W(26,14); W(27,1); W(28,6); W(12+33,29); W(12+34,1); int[] sk={52,20,10,30,25,20,25,20,45,40,20,30,60,55,45,20,15,25}; for(int i=0;i<18;i++) W(82+i,sk[i]); W(101,120); W(102,1);
  if(T.Db.Catalog.Any(q=>(q.Pid>>24)==1&&q.MessageId==text)) throw new Exception("critter text taken"); string name=GameList.FreeProtoName(Fs,"critters",lines,line); GameList.Write(Fs,"proto/critters/"+name,raw,false,true); GameList.Append(Fs,list,new[]{name}); Lists("pro_crit",new Dictionary<int,string>{{text,"Iris"},{text+1,"Une technicienne en combinaison bleue. Elle penche la tête, comme si le monde parlait trop bas.¦A technician in a blue suit. She tilts her head, as if the world were speaking too softly."}});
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

 static string Level(int[] h){ return "procedure timed_event_p_proc begin\n   variable where;\n   variable list;\n   variable n;\n   variable who;\n   if (fixed_param == 1) then where := "+h[0]+";\n   else if (fixed_param == 2) then where := "+h[1]+";\n   else where := "+h[2]+";\n   gfade_out(400);\n   // Tout le groupe prend l'ascenseur.\n   list := party_member_list(0);\n   n := 0;\n   while (n < len_array(list)) do begin\n      who := get_array(list, n);\n      if (who != dude_obj) then critter_attempt_placement(who, tile_num_in_direction(where, (n % 6), 1 + (n / 6)), fixed_param - 1);\n      n := n + 1;\n   end\n   move_to(dude_obj, where, fixed_param - 1);\n   gfade_in(400);\nend\n"; }
 static string Grow()=>@"
// Iris apprend : tous les deux niveaux du joueur, elle devient plus solide et tire mieux. Rien n'est a faire dans party.txt.
procedure iris_grow begin
   variable steps;
   steps := (get_pc_stat(1) - 6) / 2;
   // Elle a parle a Firmin : elle n'a plus rien a perdre.
   if ((global_var(661) == 2) or (global_var(661) == 5)) then steps := steps + 2;
   if (global_var(661) == 6) then steps := steps + 3;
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
 static readonly (string map,string words)[] Sights={ ("M_DB","Là ! C'est Basile ! Ne le regardez pas. Si, regardez-le.¦There! That's Basile! Don't look at him. No, do look at him."),("M_AB","Faites comme si j'étais morte. Ils y tiennent.¦Act as if I were dead. They insist on it."),("M_BE","Je n'avais jamais entendu ce canal. Maintenant, je sais pourquoi.¦I'd never heard anything on this channel. Now I know why."),("M_VV","Les Pairs d'un côté, les Impairs de l'autre. Nous, on respire au milieu.¦Evens on one side, Odds on the other. And us, breathing in the middle."),("M_PR","Ne dites pas merci. Ca fausse les résultats.¦Don't say thank you. It skews the results."),("M_PE","Gardez le reçu. C'est le seul papier honnête de la région.¦Keep the receipt. It's the only honest piece of paper around here."),("M_RI","Ca sent bon ! ... Pourquoi le fossoyeur me fait non de la tête ?¦Something smells good! ... Why is the gravedigger shaking his head at me?"),("M_ZE","Zéro. C'était notre code pour \"sans intérêt\". Je vais corriger.¦Zero. That was our code for \"of no interest\". I'll correct that."),("M_PA","On avait un micro dans la file. En onze ans, il n'a jamais rien entendu bouger.¦We had a microphone in this line. In eleven years it never heard anything move."),("M_NC","On ne les écoutait pas. Vasseur disait qu'ils faussaient la moyenne : ils ne meurent jamais.¦We never listened to them. Vasseur said they threw off the average: they never die."),("M_BK","Ils ont tout gardé, et ils n'ont rien écouté. C'est l'inverse de chez nous.¦They kept everything and listened to nothing. It's the opposite of us.") };
 static string Arrive(){ var sb=new StringBuilder("procedure iris_arrive begin\n   variable line := 0;\n   variable bit := 0;\n   if (party_member_obj(obj_pid(self_obj)) != self_obj) then return;\n   if (combat_is_initialized or (tile_distance_objs(self_obj, dude_obj) > 9)) then return;\n"); for(int i=0;i<Sights.Length;i++) sb.Append("   "+(i>0?"else ":"")+"if (cur_map_index == "+Dsl.Numbers[Sights[i].map]+") then begin\n      line := "+(120+i)+";\n      bit := "+(1<<(10+i))+";\n   end\n"); return sb.Replace("end\n   else if","end else if").Append("   if (line == 0) then return;\n   if ((global_var(655) bwand bit) != 0) then return;\n   set_global_var(655, global_var(655) bwor bit);\n   float_msg(self_obj, message_str(NAME, line), 0);\nend\n").ToString(); }
 static void Voices(Dictionary<string,D> old){
  foreach(var who in Dsl.Load(old)){ var d=who.D; string n=d.Name,extra="",shown=who.Shown.StartsWith("Console")||who.Shown.StartsWith("Interphone")||who.Shown.StartsWith("Ascenseur")?null:who.Shown; Func<string,string> change=null; string p9=Var(P9);
   switch(who.Kind){
    case "none": extra=Machine+(n=="BOASCEN"?Level(VaultBuild.Lift):n=="BOLIFT2"?Level(Quarters.Lift):""); break;
    case "goes": extra=Acts(6,n=="BOBLAIS"?"global_var(653) == 3 or global_var(653) == 5":"global_var(648) == 3",null,onlyEnter:true)+Leave; break;
    case "slaver": extra=Acts(5,"global_var(651) >= 2",null,"   if (global_var(651) < 2) then set_global_var(651, 3);\n",onlyEnter:true)+Leave; break;
    case "fort": extra=Acts(7,null,null); if(n=="BOARMUR"){ var g=d.G.Shop; foreach(var (pid,lo,hi) in new[]{(40,2,4),(48,1,2),(29,2,5),(30,2,5),(38,1,4),(39,1,3),(31,1,3),(95,1,3),(2,0,1),(9,0,1),(15,0,1),(17,0,1),(74,1,1),(25,1,3),(144,0,1)}) if(hi>0&&T.Db.TryGet(pid,out _)) g.Goods.Add(new ShopGood{Pid=pid,Min=lo,Max=hi}); g.CapsMin=800; g.CapsMax=1800; g.Days=6; } break;
    case "town": extra=Defend; if(n=="BOSERAP"){ var g=d.G.Shop; foreach(var (pid,lo,hi) in new[]{(40,2,5),(48,1,3),(41,0,0),(101,1,3),(79,3,8),(284,3,6),(106,3,8),(124,1,4),(125,1,4),(53,1,2),(87,1,2),(47,1,1),(75,1,2),(49,1,2),(30,1,3),(29,1,3)}) if(hi>0) g.Goods.Add(new ShopGood{Pid=pid,Min=lo,Max=hi}); g.CapsMin=500; g.CapsMax=1200; g.Days=5; } break;
    case "camp": extra=Defend; break;
    case "vault": extra=n=="BOAUGUS"?Acts(6,null,p9):n=="BOVASSE"?Acts(6,TAKEN+" or map_var(11) == 1",p9,"   if ("+ASSAULT+") then begin\n"+Won+"   end else if (global_var(685) < 10) then set_global_var(685, 16);\n"):Acts(6,TAKEN,p9,n=="BOBRAND"?"   // Brandt a pris la place de Vasseur : c'est lui qu'il fallait abattre.\n   if ("+ASSAULT+" and map_var(11) == 1) then begin\n"+Won+"   end\n":""); break;
    case "bos": extra=n=="BOPATRO"?Acts(7,Patrol,null,onlyEnter:true):(n=="BOPALAD"?Find:"")+Acts(7,Camp,null,n=="BOPALAD"?"   if (global_var(672) < 3 and global_var(658) != 2) then set_global_var(672, 6);\n":"",n=="BOPALAD"?Var(Storm):"",fights:n=="BOPALAD",onlyEnter:true)+(n=="BOPALAD"?Var(Orders):""); break;
    case "iris": { int l=d.G.LocalVarCount(); d.G.Kept.Clear(); extra=Grow().Replace("{L}",l.ToString())+Arrive()+"procedure map_enter_p_proc begin\n   call iris_grow;\n   // Elle a rendu son casque : on ne la revoit plus.\n   if ((global_var(688) == 6) and (party_member_obj(obj_pid(self_obj)) != self_obj)) then set_obj_visibility(self_obj, 1);\nend\n"; irisLocal=l; change=s=>{ s=s.Replace("procedure start;","procedure start;\r\nprocedure iris_grow;\r\nprocedure iris_arrive;\r\nvariable iris_steps := -1;"); int go=s.IndexOf("fight_after := 0;\r\n   if ("); int second=s.IndexOf("end else if ((local_var(4) < 0))",go); if(go<0||second<0) throw new Exception("iris talk proc"); const string calm="(global_var(685) != 19) and ((global_var(658) != 2) or (global_var(672) >= 3)) and "; s=s.Insert(second+13,calm).Insert(go+25,calm); string at="procedure critter_p_proc begin\r\n"; int i=s.IndexOf(at); if(i<0) throw new Exception("iris critter proc"); return s.Insert(i+at.Length,"   call iris_grow;\r\n   call iris_arrive;\r\n   // Restee dans l'abri, elle ne survit pas au Protocole 9.\r\n   if (("+ASSAULT+" or global_var(685) == 19) and (party_member_obj(obj_pid(self_obj)) == self_obj) and (combat_is_initialized == 0) and (cur_map_index == "+Dsl.Numbers["M_AB"]+") and (tile_distance_objs(self_obj, dude_obj) < 12)) then dialogue_system_enter;\r\n   // Partie pour de bon : elle ne prend plus parti, et elle s'en va des qu'on a le dos tourne.\r\n   if ((global_var(688) == 6) and (party_member_obj(obj_pid(self_obj)) != self_obj)) then begin\r\n      if (has_trait(1, self_obj, 6) != 0) then critter_add_trait(self_obj, 1, 6, 0);\r\n      if (tile_distance_objs(self_obj, dude_obj) > 9) then set_obj_visibility(self_obj, 1);\r\n   end\r\n   if ("+p9+" and (party_member_obj(obj_pid(self_obj)) != self_obj) and (not "+DEAD+")) then kill_critter(self_obj, 49);\r\n"); }; break; }
    default: throw new Exception(who.Kind); }
   notes[n]=new Dictionary<int,string>{{110,who.Look}}; if(who.Kind=="iris") for(int i=0;i<Sights.Length;i++) notes[n][120+i]=Sights[i].words; if(who.Kind=="iris") notes[n][111]="Iris prend de l'assurance. Elle dit que c'est la courbe d'apprentissage.¦Iris is gaining confidence. She says it's the learning curve."; if(n=="BOVASSE"||n=="BOBRAND") notes[n][112]="Tous les téléscripteurs s'arrêtent en même temps. L'Abri 47 a changé de propriétaire.¦All the teleprinters stop at once. Vault 47 is under new management."; if(who.Look.Length==0) throw new Exception("no look "+n);
   Talk(d,shown,extra+Looks(110),change); } }
 static int irisLocal=-1; static readonly Dictionary<string,Dictionary<int,string>> notes=new Dictionary<string,Dictionary<int,string>>();
 /// Where the Brotherhood is: beside the town until its quest ends, then in the vault or digging at Goodwill.
const string Cell="(elevation(self_obj) == 1 and tile_num(self_obj) < 18700)";
 /// The vault falls when its overseer does.
 const string Won="      set_global_var(672, 8);\n      if (global_var(685) != 14) then set_global_var(685, 19);\n      display_msg(message_str(NAME, 112));\n";
 /// During the assault the paladins fire at every blue suit they see. They are on the side of the player.
 const string Storm="   if ("+ASSAULT+" and cur_map_index == {AB} and map_var(7) == 0) then begin\n      if (has_trait(1, self_obj, 6) != 0) then critter_add_trait(self_obj, 1, 6, 0);\n      // Iris, si elle est la, dit d'abord ce qu'elle en pense.\n      if ((combat_is_initialized == 0) and (elevation(self_obj) == elevation(dude_obj)) and (random(1, 12) == 1) and (party_member_obj({IRIS}) == 0)) then call bo_storm;\n   end\n";
 const string Find="procedure bo_storm begin\n   variable list;\n   variable n;\n   variable who;\n   list := list_as_array(0);\n   n := 0;\n   while (n < len_array(list)) do begin\n      who := get_array(list, n);\n      if ((has_trait(1, who, 6) == 232) and (elevation(who) == elevation(self_obj)) and ((critter_state(who) bwand 1) == 0) and (has_trait(1, who, 666) != 0) and (tile_distance_objs(self_obj, who) < 25)) then begin\n         if (obj_can_see_obj(self_obj, who)) then begin\n            attack_complex(who, 0, 1, 0, 0, 30000, 0, 0);\n            n := len_array(list);\n         end\n      end\n      n := n + 1;\n   end\nend\n";
/// What the paladin orders at the end of a talk: 50 the assault, 51 the squad is gone.
 const string Orders="procedure timed_event_p_proc begin\n   variable list;\n   variable n;\n   variable who;\n   if (fixed_param == 50) then begin\n      load_map({AB}, 0);\n   end else if (fixed_param == 51) then begin\n      gfade_out(400);\n      list := list_as_array(0);\n      n := 0;\n      while (n < len_array(list)) do begin\n         who := get_array(list, n);\n         if ((has_trait(1, who, 6) == 233) and (elevation(who) == elevation(self_obj))) then set_obj_visibility(who, 1);\n         n := n + 1;\n      end\n      gfade_in(400);\n   end\nend\n";
/// Leaves for good, after a black screen.
 const string Leave="procedure timed_event_p_proc begin\n   if (fixed_param == 52) then begin\n      gfade_out(400);\n      set_obj_visibility(self_obj, 1);\n      gfade_in(400);\n   end\nend\n";
 static string Camp=>"not ((cur_map_index == "+Dsl.Numbers["M_BK"]+" and global_var(658) != 2 and (global_var(672) < 3 or global_var(672) == 5 or global_var(672) == 6)) or (cur_map_index == "+Dsl.Numbers["M_AB"]+" and (((global_var(672) == 9) and "+Cell+") or (("+TAKEN+" or ("+ASSAULT+")) and not "+Cell+"))) or (cur_map_index == "+Dsl.Numbers["M_BE"]+" and global_var(672) == 4))";

 /// The patrol in Last Bolt: from the day the hatch is found until the Brotherhood has what it wants.
 const string Patrol="global_var(684) < 1 or global_var(658) == 2 or (global_var(672) >= 3 and global_var(672) != 6)";
 /// Someone who only says a line above the head: the first group whose condition holds speaks.
 static void Crowd(string name,string about,string shown,string look,string angry,int hostile,string acts,params (string when,string[] lines)[] groups){ var texts=new List<string>{angry}; var sb=new StringBuilder(); 
  foreach(var g in groups){ int a=100+texts.Count; texts.AddRange(g.lines); int b=100+texts.Count-1; sb.Append(sb.Length>0?"   else ":"   "); if(g.when!=null) sb.Append("if ("+g.when+") then "); sb.Append("line := random("+a+", "+b+");\n"); }
  int at=100+texts.Count; texts.Add(look);
  Raw(name,about,1,shown,"\nprocedure start;\nprocedure talk_p_proc;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   variable line;\n"+sb+"   if (map_var("+hostile+") == 1) then line := 100;\n   float_msg(self_obj, message_str(NAME, line), 0);\nend\n\n"+acts+Looks(at),texts.ToArray()); }
 static string[] L(params string[] s)=>s;
 static void Crowds(){ string p9=Var(P9);
  Crowd("BORESID","Residents de l'abri","Résident¦Resident","Un résident de l'abri. Il porte une combinaison bleue et un air de réunion.¦A vault resident, in a blue suit, looking like someone late for a meeting.","Sécurité ! Quelqu'un ! Un formulaire !¦Security! Somebody! A form!",6,Acts(6,TAKEN+" or (global_var(672) == 9 and "+Cell+" and (tile_num(self_obj) % 200) >= 93 and (tile_num(self_obj) % 200) <= 106)",p9),
   ("global_var(685) == 18",L("On n'entend plus rien. Hier, ma femme m'a parlé. J'avais oublié sa voix.¦We can't hear a thing. My wife spoke to me yesterday. I'd forgotten her voice.","J'ai inventé le rapport de ce matin. J'ai mis un mariage. Ca m'a fait du bien.¦I made up this morning's report. I put in a wedding. It did me good.")),
   ("global_var(672) == 9 and random(1, 2) == 1",L("Site 6, jour neuf : toujours aucune question. Vasseur a ouvert une bouteille.¦Site 6, day nine: still no questions. Vasseur opened a bottle.","Au niveau 2, ils chantent en comptant. On a dû déménager la chorale.¦They sing while they count, down on level 2. We had to move the choir.")),
   ("global_var(685) < 10 and elevation(self_obj) == 1 and (tile_num(self_obj) < 18700 or tile_num(self_obj) > 23400) and random(1, 3) < 3",L("Vous auriez pu frapper. Enfin, chez nous, personne ne frappe. On sait déjà.¦You could have knocked. Then again, nobody knocks here. We already know.","C'est chez moi. Seize mètres carrés, dont neuf de règlement.¦This is my home. A hundred and seventy square feet, a hundred of them regulations.","J'ai demandé une fenêtre. On m'a installé un cadre avec un formulaire dedans.¦I asked for a window. They put up a frame with a form inside.","Le voisin ronfle. J'ai les chiffres, si ça vous intéresse.¦My neighbor snores. I've got the figures, if you're interested.","Ma douche est en panne depuis 2219. J'ai bon espoir.¦My shower's been out of order since 2219. I'm hopeful.")),
   ("global_var(685) < 10 and elevation(self_obj) == 2 and random(1, 3) == 1",L("Je surveille l'écran qui surveille l'écran.¦I watch the screen that watches the screen.","Ne touchez à rien. Moi, en vingt ans, je n'ai touché à rien. C'est comme ça qu'on devient chef.¦Don't touch anything. In twenty years I haven't touched a thing. That's how you make supervisor.","Ce bouton ? On ne sait plus. On le remplace tous les ans.¦That button? Nobody remembers. We replace it every year.")),
   ("global_var(685) == 10",L("Rien n'a changé. Quel soulagement.¦Nothing has changed. What a relief.","Merci de contribuer au programme. Signez ici. Et ici. Et là.¦Thank you for contributing to the Program. Sign here. And here. And there.","Vous êtes <le nouvel^la nouvelle> agent<^e> ? L'ancien était plus gros.¦Are you the new agent? The old one was fatter.")),
   ("global_var(685) == 11",L("Brandt a mis l'eau chaude en option.¦Brandt made hot water optional.","On nous paie en actions. Des actions de quoi ? Personne n'a osé demander.¦They pay us in shares. Shares of what? Nobody dared ask.","J'ai été promu client.¦I've been promoted to customer.")),
   ("global_var(685) == 12 or global_var(685) == 16",L("On fait quoi, le lundi, quand on n'étudie personne ?¦What do you do on Mondays when you're not studying anyone?","J'ai ouvert la porte. J'ai vu le ciel. J'ai refermé.¦I opened the door. I saw the sky. I closed it again.","J'ai vingt ans d'expérience en boutons. Vous embauchez ?¦I have twenty years' experience with buttons. Are you hiring?")),
   ("global_var(685) == 13",L("Un sujet m'a demandé comment j'allais. J'ai dû m'asseoir.¦A subject asked me how I was. I had to sit down.","Ils répondent tous \"plutôt satisfait\". Même la chèvre.¦They all answer \"fairly satisfied\". Even the goat.","Payer les gens... Si on l'avait su plus tôt, on aurait économisé sur les rats.¦Paying people... If we'd known sooner, we'd have saved a lot on rats.")),
   ("global_var(672) >= 1 and global_var(672) < 3 and random(1, 3) == 1",L("On capte des chants militaires sur le canal six. Très faux.¦We're picking up military songs on channel six. Very off-key.","Il paraît que des chevaliers nous cherchent. J'ai repassé ma combinaison.¦They say knights are looking for us. I've ironed my suit.")),
   (null,L("Vous avez vu mon badge ? Sans badge, je n'existe pas.¦Have you seen my badge? Without a badge, I don't exist.","Il paraît que dehors, le plafond est très haut.¦They say the ceiling is very high out there.","J'ai voté pour. Comme tout le monde. C'était le jour des frites.¦I voted in favor. Like everyone. It was french fry day.","Vous êtes l'étrang<er^ère> ? Ma femme a parié sur vous. Contre vous, je veux dire.¦You're the outsider? My wife bet on you. Against you, I mean.","Nous ne faisons de mal à personne. Nous prenons des notes.¦We don't hurt anyone. We take notes.","Le gris est excellent, aujourd'hui. Il tire sur le beige.¦The grey is excellent today. There's a hint of beige.","Chut ! C'est l'heure du village. Hier, Gus a parlé en dormant.¦Shh! The village is on. Gus talked in his sleep last night.")));
  Crowd("BOSECUR","Gardes de l'abri","Garde de l'abri¦Vault guard","Un garde de l'abri. Son uniforme est neuf, comme son courage : jamais servi.¦A vault guard. His uniform is brand new, like his courage: never used.","Protocole 4 ! C'est lequel, déjà, le 4 ?¦Protocol 4! Which one's 4 again?",6,Acts(6,null,p9+" or ("+TAKEN+" and global_var(658) != 2)"),
   ("global_var(685) == 11",L("Vive le superviseur Brandt ! C'était écrit sur la fiche.¦Long live Overseer Brandt! It said so on the card.","Je suis chef de la sécurité, maintenant. On l'est tous. C'est moins cher que de nous nourrir.¦I'm head of security now. We all are. It's cheaper than feeding us.")),
   ("global_var(685) >= 12",L("On ne m'a pas dit d'arrêter. On ne m'a pas dit de continuer non plus.¦Nobody told me to stop. Nobody told me to go on, either.","Je garde la porte par habitude. Elle aussi, je crois.¦I guard the door out of habit. So does the door, I think.")),
   ("global_var(672) >= 1 and global_var(672) < 3 and random(1, 2) == 1",L("Des super-armures ? Là-haut ? J'ai une migraine, là, tout de suite.¦Power armor? Up there? I've got a migraine, all of a sudden.","S'ils ont des super-armures, moi j'ai une excellente condition physique.¦They may have power armor, but I'm an excellent runner.")),
   (null,L("Circulez. Enfin, si vous voulez.¦Move along. I mean, if you like.","On a un sifflet et un pistolet. Dans cet ordre.¦We've got a whistle and a pistol. In that order.","Je garde la porte. Contre qui, ce n'est pas marqué.¦I guard the door. Against whom, it doesn't say.","Pas de goules ici. Elles ont pourtant un ticket. C'est gênant.¦No ghouls allowed. They do have tickets, though. It's awkward.","Le dernier intrus était un rat. Il avait un badge.¦The last intruder was a rat. It had a badge.")));
  Crowd("BOPALA2","Paladins de la Confrerie","Paladin¦Paladin","Un paladin de la Confrérie de l'Acier, en super-armure. Au moins trois cents kilos, dont quatre-vingts de certitudes.¦A Brotherhood of Steel paladin in power armor. At least six hundred pounds, two hundred of them certainty.","Pour la Confrérie ! Et pour le Codex !¦For the Brotherhood! And for the Codex!",7,Find+Acts(7,Camp,null,"",Var(Storm),onlyEnter:true),
   ("global_var(658) == 2 and global_var(672) < 3",L("Suivez le civil ! Le Codex dit que les civils passent devant !¦Follow the civilian! The Codex says civilians go first!","Au nom de la paix, tirez !¦In the name of peace, open fire!","Ne tirez pas sur les machines ! Seulement sur les gens !¦Don't hit the machines! Only the people!")),
   ("global_var(672) == 8",L("J'ai cherché leurs armes. J'ai trouvé un sifflet.¦I searched for their weapons. I found a whistle.","Ils avaient des frites, ici. Des FRITES. On aurait peut-être dû discuter.¦They had french fries here. FRENCH FRIES. Maybe we should have talked first.","Zone sécurisée. J'ai marché dans quelqu'un.¦Area secured. I stepped in somebody.")),
   ("global_var(672) == 9",L("Ordre du jour : marcher en rond. Enfin un commandement qui sait où il va.¦Order of the day: walk in circles. At last, a command that knows where it's going.","La porte ferme de l'extérieur. C'est pour les courants d'air.¦The door locks from the outside. It's to keep the drafts out.","Hier, on a compté les rivets. Ils ont dit de recommencer. C'est bien la preuve que c'est important.¦Yesterday we counted the rivets. They told us to start over. That proves it's important.")),
   ("global_var(672) == 3",L("Zone sécurisée. Plus personne n'apprendra rien ici.¦Area secured. Nobody will ever learn anything here again.","Tout est sous clé. La clé aussi.¦Everything's locked up. So is the key.","Un vieux meuble m'a demandé l'heure.¦An old piece of furniture asked me the time.")),
   ("global_var(672) == 4",L("Creusez plus profond ! Ils sont malins.¦Dig deeper! They're clever.","J'ai trouvé une cuillère ! Appelez le scribe !¦I found a spoon! Call the scribe!","Un abri sans porte, sans murs et sans plafond. Du grand art.¦A vault with no door, no walls and no ceiling. True mastery.")),
   ("global_var(672) >= 5",L("Des casques légers... On va pouvoir équiper toute la Confrérie.¦Light helmets... We'll be able to equip the entire Brotherhood.","On rentre. Ma mère va être fière.¦We're going home. My mother will be so proud.")),
   (null,L("Civil, éloignez-vous de ce grille-pain.¦Civilian, step away from the toaster.","Nous ne réquisitionnons rien. Nous protégeons définitivement.¦We don't requisition anything. We protect it permanently.","Acier Un à Acier Deux : j'ai soif.¦Steel One to Steel Two: I'm thirsty.","Le Codex m'interdit de vous répondre. Je vous le dis parce que c'est vous.¦The Codex forbids me to answer you. I'm only telling you because it's you.","N'ayez pas peur, le canon est décoratif. Non. Attendez. Celui-ci, non.¦Don't be afraid, the gun is decorative. No. Wait. Not this one.","Il fait cinquante degrés, là-dedans. L'honneur tient chaud.¦It's a hundred and twenty degrees in here. Honor keeps you warm.")));
  Crowd("BOREFUG","Refugies de l'abri","Réfugié de l'abri¦Vault refugee","Un habitant de l'abri. Il regarde le ciel comme on regarde une facture.¦A vault dweller. He's looking at the sky the way people look at a bill.","Où est la sécurité ? C'est vous, la sécurité ?¦Where's security? Are you security?",6,Acts(6,"not (global_var(685) == 12 or global_var(685) == 15 or global_var(685) == 16)",null,fights:false),
   (null,L("Il fait combien, dehors ? Ah. C'est ici, dehors.¦What's the temperature outside? Oh. This IS outside.","J'ai demandé le menu. On m'a donné une pelle.¦I asked for the menu. They gave me a shovel.","Basile nous loue nos lits. Nous, on leur louait leur vie. C'est juste.¦Basile rents us our beds. We used to rent them their lives. It's fair.","Le monsieur de la boutique m'a vendu l'ombre de son toit.¦The man at the shop sold me the shade of his roof.","Qui a laissé la lumière allumée, là-haut ?¦Who left the light on up there?","Ce village... Je connais tous leurs secrets. Bonjour, Gus !¦This village... I know all their secrets. Hello, Gus!")));
  Crowd("BOPAIR","Habitants du cote pair","Paire¦Even","Une habitante du côté pair. Elle porte deux foulards, par principe.¦A woman from the Even side. She wears two scarves, on principle.","Les Impairs attaquent ! Ou quelqu'un d'autre !¦The Odds are attacking! Or somebody else!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("J'ai revu ma soeur. On a dit du mal de Providence tout l'après-midi. C'était merveilleux.¦I saw my sister again. We said nasty things about Providence all afternoon. It was wonderful.","A bas Providence ! ... C'est par où, au juste ?¦Down with Providence! ... Which way is it, exactly?")),
   ("global_var(685) == 17",L("Les lettres venaient d'un abri ! On a été trompés ! ... Enfin, on détestait déjà les Impairs avant.¦The letters came from a vault! We've been fooled! ... Mind you, we already hated the Odds before.","Quarante-trois personnes nous écoutaient, et pas une n'a écrit pour dire bravo.¦Forty-three people were listening to us, and not one of them wrote to say well done.")),
   ("global_var(664) == 3 or global_var(664) == 6",L("On nous a pris les poules ! C'est signé : ce sont les Impairs !¦They took our chickens! It's obvious who did it: the Odds!","Ils ont laissé un reçu. Un reçu ! Quel mépris.¦They left a receipt. A receipt! What contempt.")),
   ("global_var(669) == 4",L("Une caisse est tombée juste au milieu. On a droit à la moitié paire.¦A crate landed right in the middle. We're entitled to the even half.")),
   (null,L("Les goules ? On n'a rien contre. On a une clôture contre.¦Ghouls? We've got nothing against them. We've got a fence against them.","Les goules et les Impairs, c'est pareil. Sauf que les goules, ça se voit.¦Ghouls and Odds, same thing. Except with ghouls you can tell.","2, 4, 6, 8. Rien que des gens bien.¦2, 4, 6, 8. Nothing but decent folk.","Un Impair m'a souri. J'ai porté plainte.¦An Odd smiled at me. I filed a complaint.","Ma soeur habite en face. On ne se parle plus. Elle non plus.¦My sister lives across the road. We're not speaking. Neither is she.","Chut, ils nous écoutent. Je les entends écouter.¦Shh, they're listening to us. I can hear them listening.")));
  Crowd("BOIMPA","Habitants du cote impair","Impair¦Odd","Un habitant du côté impair. Il lui manque un bouton. C'est fait exprès.¦A man from the Odd side. He's missing a button. It's deliberate.","Les Pairs attaquent ! Par deux !¦The Evens are attacking! In pairs!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("Finalement, les Pairs sont des gens comme nous. En double.¦Turns out the Evens are people like us. Only twice as many.","On a gardé la clôture. Sinon, on ne saurait plus où se retrouver.¦We kept the fence. Otherwise we wouldn't know where to meet.")),
   ("global_var(685) == 17",L("Il paraît que c'est l'abri qui nous montait les uns contre les autres. Les Pairs l'ont cru ! Quels naïfs.¦They say it was the vault turning us against each other. The Evens believed it! How naive.")),
   ("global_var(664) == 2 or global_var(664) == 6",L("Pillés ! Une poule sur deux ! C'est un message des Pairs !¦Raided! Every other chicken! It's a message from the Evens!")),
   ("global_var(669) == 4",L("La caisse ? On la partage. Eux prennent la caisse, nous, on prend ce qu'il y a dedans.¦The crate? We're sharing it. They get the crate, we get what's inside.")),
   (null,L("Une goule, ça compte pour un ou pour un demi ? Dans les deux cas, qu'elle reste dehors.¦Does a ghoul count as one or as a half? Either way, it stays outside.","1, 3, 5, 7. On ne nous divisera pas.¦1, 3, 5, 7. We will not be divided.","Vous avez vu leur côté ? C'est exactement comme le nôtre, mais en pire.¦Have you seen their side? It's exactly like ours, only worse.","Les Pairs mangent à six heures. SIX. Et ils s'en vantent.¦The Evens eat dinner at six. SIX. And they brag about it.","Moi, j'habite au 11. C'est deux fois plus impair que le 1.¦I live at number 11. That's twice as odd as number 1.")));
  Crowd("BOPROV","Habitants de Providence","Bienheureuse¦Blessed one","Une habitante de Providence. Elle sent le savon et la bonne conscience.¦A resident of Providence. She smells of soap and a clear conscience.","Le Ciel vous le rendra ! Avec les intérêts !¦Heaven will pay you back! With interest!",6,Acts(6,null,null),
   ("global_var(685) == 17",L("Un abri nous envoyait les caisses ? Et alors ? Le Ciel a bien le droit de se faire aider.¦So a vault was sending the crates? What of it? Heaven's allowed to have help.","Des rats de laboratoire, nous ? Peut-être. Mais les mieux nourris.¦Laboratory rats, us? Maybe. But the best-fed ones.")),
   ("global_var(669) >= 3 and (((game_time / 864000) - global_var(657)) >= 2)",L("Pas de caisse dimanche. Quelqu'un a péché. J'ai fait une liste.¦No crate on Sunday. Somebody has sinned. I've made a list.","Vous n'auriez pas un peu de savon ? ... Oubliez ça. Je n'ai rien demandé.¦You wouldn't have a little soap? ... Forget it. I never asked.","On m'a parlé d'un truc qui s'appelle \"travailler\". Vous avez essayé ?¦Somebody told me about a thing called \"working\". Have you tried it?")),
   ("global_var(664) == 4",L("Pillés ! Nous ! Mais qu'est-ce qu'on a fait pour mériter ça ? ... Non, vraiment, je demande.¦Raided! Us! What did we do to deserve this? ... No, really, I'm asking.")),
   (null,L("Les goules avaient cent soixante ans pour mériter. Elles n'ont fait aucun effort.¦The ghouls had a hundred and sixty years to become deserving. They made no effort at all.","Je n'ai rien contre les goules. Ma statue préférée non plus n'a pas de nez.¦I've nothing against ghouls. My favorite statue hasn't got a nose either.","Vous êtes pauvre ? Avez-vous essayé de ne pas l'être ?¦Are you poor? Have you tried not being poor?","J'ai reçu trois savons. J'en méritais deux, mais je ne discute pas.¦I got three bars of soap. I deserved two, but I'm not one to argue.","Ne touchez pas la statue. C'est le Mérite. Il a froid, mais il tient bon.¦Don't touch the statue. It's Merit. He's cold, but he's holding on.","Personne n'est malade, ici. Plus personne.¦Nobody's ever sick here. Not any more.","On donne beaucoup. Des conseils, surtout.¦We give a lot. Mostly advice.")));
  Crowd("BOIMPR","Les Imprevus","Imprévu¦Contingency","Un pillard. Il a un badge, avec sa photo.¦A raider. He's wearing a badge with his photo on it.","Ce n'était pas au planning, ça !¦This wasn't on the schedule!",6,Acts(6,null,null),
   ("global_var(664) == 5",L("Garde de jour. C'est comme pillard, mais on vous dit bonjour.¦Day guard. It's like being a raider, but people say hello.","On m'a offert une tarte. Une TARTE. Je ne sais pas quoi en faire.¦Somebody gave me a pie. A PIE. I don't know what to do with it.")),
   ("global_var(665) == 2",L("Grève ! Grève ! ... Qu'est-ce qu'on fait, pendant une grève ?¦Strike! Strike! ... What do you do during a strike?","Pas de salaire, pas de pillage. Je m'ennuie. J'ai rangé les munitions par taille.¦No pay, no pillage. I'm bored. I've sorted the ammunition by size.")),
   (null,L("On ne pille pas les goules. Elles disent merci et elles nous recousent les boutons. C'est humiliant.¦We don't raid the ghouls. They say thank you and sew our buttons back on. It's humiliating.","J'ai signé pour la violence. Je fais surtout des reçus.¦I signed up for the violence. Mostly I write receipts.","Mon père pillait pour manger. Moi, je pille pour remplir la case.¦My father raided to eat. I raid to tick the box.","Vous avez votre reçu ? Sans reçu, je dois vous repiller.¦Got your receipt? Without a receipt I have to rob you again.","Le pillage, c'est quatre-vingts pour cent de paperasse.¦Pillaging is eighty percent paperwork.")));
  Crowd("BOCLOT","Equipe de cloture","Equipe de clôture¦Closure team","Un homme de l'abri, avec un masque, un fusil et un bloc de formulaires.¦A man from the vault with a mask, a rifle and a pad of forms.","Protocole 9 ! Désolé, c'est administratif.¦Protocol 9! Sorry, it's just paperwork.",3,"procedure bo_state begin\n   if (map_var(3) == 0) then set_obj_visibility(self_obj, 1);\n   else set_obj_visibility(self_obj, 0);\nend\nprocedure map_enter_p_proc begin\n   call bo_state;\nend\nprocedure critter_p_proc begin\n   if (map_var(3) == 1) then begin\n      if (local_var(0) == 0) then begin\n         set_local_var(0, 1);\n         call bo_state;\n         float_msg(self_obj, message_str(NAME, 100), 2);\n      end\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n      else if (anim_busy(self_obj) == 0) then animate_move_obj_to_tile(self_obj, tile_num(dude_obj), 0);\n   end\nend\n",
   (null,L("Vous avez une pièce d'identité ? C'est pour le bas de la page.¦Do you have some ID? It's for the bottom of the page.")));
 }
  static void Crowds2(){
  Crowd("BOPATR2","Patrouille de la Confrerie","Paladin¦Paladin","Un paladin en patrouille. Il surveille une poule.¦A paladin on patrol. He is watching a chicken.","Pour la Confrérie ! Et pour le Codex !¦For the Brotherhood! And for the Codex!",7,Acts(7,Patrol,null,onlyEnter:true),
   (null,L("Civil, éloignez-vous de ce réveil.¦Civilian, step away from the alarm clock.","Nous ne réquisitionnons rien. Nous protégeons définitivement.¦We don't requisition anything. We protect it permanently.","Acier Un à Acier Deux : j'ai soif.¦Steel One to Steel Two: I'm thirsty.","Il fait cinquante degrés, là-dedans. L'honneur tient chaud.¦It's a hundred and twenty degrees in here. Honor keeps you warm.","Le bunker me manque. Il n'y a pas de ciel, au bunker.¦I miss the bunker. There's no sky in the bunker.")));
  Crowd("BOFORTE","Freres du bunker","Initié¦Initiate","Un frère de la Confrérie de l'Acier. Il marche le long du mur, pour ne pas user le sol.¦A brother of the Brotherhood of Steel. He walks close to the wall, so as not to wear out the floor.","Intrus ! Réveillez l'Ancien ! Doucement !¦Intruder! Wake the Elder! Gently!",7,Acts(7,null,null),
   ("global_var(672) == 5 and random(1, 3) < 3",L("J'ai reçu mon casque léger. Il est conique. L'élastique serre un peu.¦I got my light helmet. It's conical. The elastic's a bit tight.","Durance dort avec le sien.¦Durance sleeps with his on.")),
   ("global_var(672) == 9 and random(1, 2) == 1",L("On est sans nouvelles de Durance. Il doit s'amuser.¦No word from Durance. He must be having a good time.","Durance a envoyé un rapport : \"Rivets comptés.\" L'Ancien l'a fait encadrer.¦Durance sent a report: \"Rivets counted.\" The Elder had it framed.")),
   ("(global_var(672) == 3 or global_var(672) == 8) and random(1, 2) == 1",L("On a un abri ! On va enfin pouvoir ranger les choses qui servaient à ranger.¦We've got a vault! At last, somewhere to store the storage.","Vingt mille caisses de formulaires. L'Ancien en pleure de joie.¦Twenty thousand crates of forms. The Elder is weeping for joy.")),
   ("global_var(648) == 3 and random(1, 4) == 1",L("Le petit Colin m'a volé ma gourde. Il a dit : \"Pour votre sécurité.\" Il apprend si vite.¦Young Colin stole my flask. He said: \"For your safety.\" He learns so fast.")),
   (null,L("On m'a promis une armure à mes quarante ans. J'en ai soixante et un.¦They promised me a suit of armor when I turned forty. I'm sixty-one.","Le Codex range les goules dans la colonne \"divers\", avec les courroies.¦The Codex files ghouls under \"miscellaneous\", with the fan belts.","Je cire des lasers. C'est un métier.¦I polish lasers. It's a living.","Le Codex a douze mille règles. On suit surtout celle sur les chaussures.¦The Codex has twelve thousand rules. Mostly we follow the one about shoes.","J'ai touché une ampoule, une fois. Elle était tiède. N'en parlez pas.¦I touched a light bulb once. It was warm. Don't tell anyone.","Ici, on protège l'humanité. Elle est où, au fait ?¦We protect mankind here. Where is it, by the way?","Il y a une salle entière de grille-pain. On n'a pas de pain.¦There's a whole room of toasters. We haven't got any bread.")));
  Crowd("BOCOLI2","Colin au bunker","Initié Colin¦Initiate Colin","C'est Colin. Quelque part dans l'armure.¦It's Colin. Somewhere inside the armor.","Papa !¦Dad!",7,Acts(7,"global_var(648) != 3",null),
   (null,L("J'ai une armure ! Je ne vois rien, mais j'ai une armure !¦I've got armor! I can't see a thing, but I've got armor!","J'ai confisqué une cuillère à un vieux. Tout le monde m'a félicité.¦I confiscated an old man's spoon. Everyone congratulated me.","C'est comme piller, mais on range après.¦It's like raiding, except you tidy up afterwards.")));
  Crowd("BORIVE","Habitants des Rivets","Ouvrier¦Worker","Un ouvrier de l'usine. Il lui manque un doigt, et il en est fier.¦A factory worker. He's missing a finger, and he's proud of it.","A l'assassin ! Ne touchez pas aux outils !¦Murder! Don't touch the tools!",6,Acts(6,null,null),
   ("global_var(654) == 3 and random(1, 2) == 1",L("On sait, pour les brochettes. Au début, on était choqués. Puis elle a mis de la sauce.¦We know about the kebabs. We were shocked at first. Then she added sauce.","Mon beau-frère m'a donné faim. C'est la première fois qu'il me rend service.¦My brother-in-law made me hungry. First time he's ever done me a favor.")),
   ("global_var(653) == 4 and random(1, 2) == 1",L("On voit clair, maintenant. C'était mieux avant : j'ai vu ma femme.¦You can see at night now. I liked it better before: I saw my wife.","La lampe m'a dit bonjour. Je n'ai pas répondu, on ne sait jamais.¦The lamp said hello to me. I didn't answer, you never know.")),
   ("global_var(653) == 3 and random(1, 2) == 1",L("Il fait noir depuis que la goule est partie. Je me suis volé moi-même, hier soir.¦It's been dark since the ghoul left. I robbed my own house last night.")),
   (null,L("Les goules nous volent notre travail. Bon, personne ne voulait le faire. Mais elles nous le volent.¦The ghouls are stealing our work. Fine, nobody wanted to do it. But they're stealing it.","Je ne suis pas raciste. J'ai un ami qui en a vu une.¦I'm not prejudiced. I've got a friend who saw one once.","Douze heures par jour à faire des clous. Le soir, je rêve de vis.¦Twelve hours a day making nails. At night I dream of screws.","J'ai laissé un doigt dans la presse. Odile l'a retenu sur ma paye.¦I lost a finger in the press. Odile docked it from my wages.","On a de la chance d'avoir du travail. C'est ce que dit Odile.¦We're lucky to have work. That's what Odile says.","Ma maison fuit. Mais pas aujourd'hui, il ne pleut jamais.¦My house leaks. But not today. It never rains.","Un radscorpion est entré chez les voisins. On attend qu'il ressorte pour récupérer les chaises.¦A radscorpion got into the neighbors' place. We're waiting for it to come out so we can get the chairs.")));
  Crowd("BONEUF","Habitants de Neuf-Cents","Goule bien élevée¦Well-mannered ghoul","Une goule qui tond un gazon imaginaire.¦A ghoul, mowing an imaginary lawn.","Et voilà. Encore des visiteurs.¦There we go. Visitors again.",6,Acts(6,null,null),
   ("global_var(643) == 5 and random(1, 2) == 1",L("On a reçu des excuses ! On les a relues à voix haute. On a beaucoup ri, à cause des accents.¦We got an apology! We read it out loud. We laughed a lot, because of the spelling.")),
   ("global_var(643) == 4 and random(1, 2) == 1",L("Officiellement, nous ne sommes plus là. Bonjour quand même.¦Officially, we're not here any more. Hello anyway.")),
   (null,L("Avant la guerre, ici, il y avait un centre commercial. On manquait de tout, aussi.¦Before the war there was a shopping mall here. We ran out of everything then, too.","J'ai repeint la clôture. C'est la cent quarante-deuxième fois. Il faut tenir son rang.¦I've repainted the fence. That's the hundred and forty-second time. One has standards.","Un petit est venu nous jeter des pierres. Je lui ai rapporté ses pierres. Il pleurait.¦A youngster came and threw stones at us. I took him back his stones. He cried.","Ils disent que nous sentons mauvais. Je me lave tous les jours. J'en perds un peu à chaque fois.¦They say we smell. I wash every day. I lose a little each time.","Vault-Tec, c'était très sérieux. La brochure était en couleurs.¦Vault-Tec was a very serious company. The brochure was in color.","Ne vous levez pas pour moi. Moi, si je me rassois, je ne me relève pas.¦Don't get up on my account. If I sit back down, I won't be getting up.","Dimanche, barbecue. On ne mange plus, mais on aime la fumée.¦Barbecue on Sunday. We don't eat any more, but we like the smoke.")));
  Crowd("BOBLAI2","Blaise a Neuf-Cents","Blaise¦Blaise","Blaise. Il porte une écharpe très haute.¦Blaise. He's wearing a very high scarf.","Pas le cou !¦Not the neck!",6,Acts(6,"global_var(653) != 5",null),
   (null,L("Ils m'ont tous demandé un remboursement. Neuf cents fois. Dans l'ordre.¦They all asked for a refund. Nine hundred times. In order.","Ils m'ont pendu, puis ils m'ont servi le café. Une clientèle en or.¦They hanged me, then they served me coffee. Wonderful customers.","J'ai vendu une place à Hubert, hier. Dans rien du tout. Il voulait le reçu, pour le plaisir.¦I sold Hubert a place yesterday. In nothing at all. He wanted the receipt, for old times' sake.")));
  Crowd("BOMALO2","Homme de Malor","Esclavagiste¦Slaver","Un homme de main. Il a une marque au cou, à moitié effacée.¦A henchman. There's a half-faded brand on his neck.","Malor ! On perd de l'argent !¦Malor! We're losing money!",5,Acts(5,"global_var(651) >= 2",null,onlyEnter:true),
   (null,L("Malor dit que je suis son associé. Il m'a payé deux cents dollars. Pas à moi.¦Malor says I'm his partner. He paid two hundred dollars for me. Not to me.","Ne leur donnez pas à manger. Ils demandent si l'autre a eu pareil.¦Don't feed them. They ask if the other one got the same.")));
  Crowd("BOZERO","Habitants du Zero","Sans-numéro¦Unnumbered","Quelqu'un qui n'a pas voulu choisir. Les deux côtés lui ont choisi des bosses.¦Someone who refused to choose. Both sides chose some bruises for them.","Je n'ai rien dit ! C'est bien ça, le problème !¦I didn't say anything! That's the whole trouble!",6,Acts(6,null,null),
   ("global_var(667) == 3",L("Ils sont réconciliés. Ils viennent nous l'annoncer en jetant des pierres ensemble.¦They've made up. They come and tell us so by throwing stones together.")),
   ("global_var(651) >= 2 and random(1, 2) == 1",L("Malor est parti. Du coup, les gens ne savent plus quoi faire de leur beau-frère.¦Malor's gone. Now people don't know what to do with their brothers-in-law.")),
   (null,L("J'ai dit que les deux côtés avaient un peu raison. Les deux côtés m'ont cassé un bras.¦I said both sides had a point. Both sides broke one of my arms.","J'habitais au 8 et demi. Personne n'en voulait.¦I used to live at eight and a half. Nobody wanted it.","Ici, on ne juge personne. On n'a pas les moyens.¦We don't judge anyone here. We can't afford to.","La nuit, ferme ta porte. Les gens d'en face livrent.¦Lock your door at night. The folks across the way deliver.")));
  Crowd("BOPASE","File des Pas-Encore","Pas-encore¦Not-yet","Quelqu'un dans une file d'attente. Il a l'air d'espérer, ou d'avoir un caillou dans la chaussure.¦Someone standing in line. They look hopeful, or they have a stone in their shoe.","Tapez-en un autre ! Moi, j'ai ma place !¦Hit somebody else! I'll lose my place!",6,Acts(6,null,null),
   ("global_var(650) == 3",L("On a tout ouvert, et maintenant il n'y a plus rien à espérer. Merci bien.¦Everything's been opened, and now there's nothing left to hope for. Thanks a lot.","Avant, on n'avait rien, mais on ne le savait pas.¦We used to have nothing, but we didn't know it.")),
   (null,L("Poussez pas ! ... Personne ne pousse ? Dommage, ça voudrait dire que ça avance.¦Don't push! ... Nobody's pushing? Pity, it'd mean we were moving.","J'ai hérité de cette place de mon père.¦I inherited this spot from my father.","A Providence, ils disent qu'on n'a qu'à traverser la colline. On la traverse. Ils disent : pas encore.¦In Providence they say all we have to do is cross the hill. We cross it. They say: not yet.","Je ne me plains pas. Ca ferait perdre des points.¦I'm not complaining. It would cost me points.")));
 }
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
","Une trappe en acier, bleue et jaune. Le numéro 47 a été gratté, puis repeint, puis gratté.¦A steel hatch, blue and yellow. The number 47 has been scratched off, painted back, and scratched off again.","La trappe est verrouillée de l'intérieur. Il y a un interphone, juste à côté.¦The hatch is locked from the inside. There's an intercom right beside it.","La serrure cède avec un petit bruit vexé.¦The lock gives way with an offended little click.","La serrure tient bon. Quelqu'un, en dessous, tousse discrètement.¦The lock holds. Somebody below coughs discreetly.");
  Raw("BOPUITS","Puits du village",0,null,@"
procedure start;
procedure use_p_proc;
procedure use_obj_on_p_proc;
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
end
".Replace("{FIOLE}",Dsl.Items["FIOLE"].ToString()),"Le puits de Dernier Boulon. Quelqu'un a gravé \"Bonne eau\" sur la margelle. Quelqu'un d'autre a gravé \"Bof\".¦Last Bolt's well. Someone has carved \"Good water\" on the rim. Someone else has carved \"Meh\".","L'eau est fraîche, avec un arrière-goût de métal et de bonne humeur.¦The water is cool, with an aftertaste of metal and good cheer.","Vous buvez. Tout va bien. Tout ira toujours bien. Vous vous demandez pourquoi vous étiez en colère, puis pourquoi vous vous le demandiez.¦You drink. Everything is fine. Everything will always be fine. You wonder why you were angry, then why you were wondering.","Vous videz la fiole. L'eau devient bleue, une seconde, puis redevient de l'eau. Un oiseau se pose sur la margelle et oublie de repartir.¦You empty the vial. The water turns blue for a second, then turns back into water. A bird lands on the rim and forgets to leave.");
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
".Replace("{CLE}",Dsl.Items["CLE"].ToString()),"Une armoire fermée à clé. L'étiquette dit : \"Rien. Merci de ne pas insister.\"¦A locked cabinet. The label says: \"Nothing. Please don't insist.\"","C'est fermé à clé.¦It's locked.","L'armoire s'ouvre. Il y a beaucoup de poussière et un seul dossier.¦The cabinet opens. There's a lot of dust and a single file.","Le crochet glisse. La serrure en a vu d'autres.¦The pick slips. This lock has seen worse.");
  Raw("BOCALEN","Planning des Imprevus",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Le planning : \"Lundi, Dernier Boulon (rats). Mardi, Vis-à-Vis côté impair, payé par le côté pair. Mercredi, l'inverse. Jeudi, réunion. Vendredi, incendie (reporté, pluie).\"¦The schedule: \"Monday, Last Bolt (rats). Tuesday, Loggerheads, Odd side, paid by the Even side. Wednesday, vice versa. Thursday, meeting. Friday, fire (postponed, rain).\"");
  Raw("BOAFFIC","Affiches de Vis-a-Vis",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if (tile_num(self_obj) < 20800) then display_msg(message_str(NAME, 100));\n   else display_msg(message_str(NAME, 101));\nend\n","Côté pair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\"¦Even side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\"","Côté impair. L'affiche dit : \"ILS NOUS HAISSENT. SOYONS PLUS FORTS QU'EUX.\" C'est la même écriture.¦Odd side. The poster says: \"THEY HATE US. LET US BE STRONGER THAN THEM.\" The handwriting is the same.");
  Raw("BOCHAPO","Caisses de chapeaux",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\n"+Looks(100),"Des caisses, jusqu'au plafond : \"Vault-Tec. Chapeaux de fête coniques, x 4 000\".¦Crates, up to the ceiling: \"Vault-Tec. Conical party hats, x 4,000\".");
  Raw("BOCROIX","Tombes de Bonne-Entente",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 7)));\nend\n","\"Berthe. Elle chantait faux et fort.\"¦\"Bertha. She sang loud, and off-key.\"","\"Petit Paul. Il avait trouvé le micro.\"¦\"Little Paul. He was the one who found the microphone.\"","\"Ignace. Me devait douze dollars. C'est oublié.\"¦\"Ignatius. Owed me twelve dollars. Forget it.\"","\"Clémence. Faisait le pain.\"¦\"Clemence. Made the bread.\"","\"Le vieux Tom. Il laissait sa porte ouverte.\"¦\"Old Tom. Never locked his door.\"","\"Léonie et Jules. On n'a pas voulu les séparer.\"¦\"Leonie and Jules. Didn't seem right to part them.\"","\"Augustine. M'appelait son ami.\"¦\"Augustine. Used to call me her friend.\"");
  Raw("BOTROU","Trous des Rivets",0,null,"\nprocedure start;\nprocedure description_p_proc;\n\nprocedure start begin\nend\n\nprocedure description_p_proc begin\n   script_overrides;\n   if ((global_var(654) == 5) or (global_var(654) == 3)) then display_msg(message_str(NAME, 103));\n   else display_msg(message_str(NAME, 100 + (tile_num(self_obj) % 3)));\nend\n","\"Raymond. Parti trop tôt.\" Le trou est vide. Raymond est parti deux fois.¦\"Raymond. Gone too soon.\" The hole is empty. Raymond left twice.","\"Ici repose Tobias.\" Non.¦\"Here lies Tobias.\" No, he doesn't.","\"A notre mère, pour toujours.\" Il y a des traces de brouette.¦\"To our mother, forever.\" There are wheelbarrow tracks.","La terre est bien tassée. Il y a quelqu'un dessous, et Anselme a l'air content.¦The earth is packed down. There's somebody under it, and Anselme looks pleased.");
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
","La terre est tassée avec soin. Quelqu'un vient y balayer les feuilles.¦The earth has been carefully packed down. Somebody comes here to sweep the leaves.","Vous regardez la tombe. Elle ne vous demande rien, ce qui est rare.¦You look at the grave. It asks nothing of you, which is rare.","Vous donnez deux coups de pelle. En dessous, il y a exactement ce que vous pensiez. Vous rebouchez, et vous sifflotez, pour vous donner une contenance.¦You dig for a minute. Underneath is exactly what you thought. You fill the hole back in and whistle a little, to look natural.");
 }
 /// A map script on the headers of the Restoration Project.
 static void MapScript(string name,string about,int locals,string body,params string[] texts){ int me=Register(name,about,locals,null); Compile(name,("/* "+name+" - "+about+". Se compile avec les en-tetes du Restoration Project. */\n#define SCRIPT_REALNAME \""+name.ToLowerInvariant()+"\"\n#include \""+RpuHeaders+"/define.h\"\n#include \""+RpuHeaders+"/updatmap.h\"\n#define NAME ("+(me+1)+")   // ligne dans scripts.lst\n#include \""+RpuHeaders+"/command.h\"\n"+body).Replace("\r","").Replace("\n","\r\n")); var md=DialogueDocument.CreateNew(name+".MSG"); md.Entries.Clear(); for(int i=0;i<texts.Length;i++) md.Entries.Add(new DialogueEntry{Id=100+i,Text=texts[i]}); Text(name,md); }
/// The endings have no voice: without subtitles they are only pictures. Said once, when a story has just ended.
 public const string NoVoice="Les fins de cette histoire n'ont pas de voix. Pour pouvoir les lire à la fin du jeu, activez les sous-titres dans les préférences.¦This story's endings have no voices. To read them when the game ends, turn on subtitles in the preferences.";
 public const string Once="   if ((global_var(685) >= 10) and (global_var(647) == 0)) then begin\n      set_global_var(647, 1);\n      if (get_ini_setting(\"fallout2.cfg|preferences|subtitles\") == 0) then display_msg(mstr(101));\n   end\n";
 static void MapScripts(int carHome){
  MapScript("ABRI47","Carte de l'Abri 47",0,@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure day_light;

procedure start begin
end

procedure day_light begin
   if ((global_var(685) == 14) or (global_var(672) == 3) or (global_var(672) == 8) or ((map_var(10) == 1) and (dude_elevation == 2))) then set_light_level(45);
   else set_light_level(100);
   // Des que l'on connait la grande porte, l'abri est sur la carte du monde.
   if (dude_elevation == 0) then mark_area_known(0, "+Dsl.Numbers["A_AB"]+@", 1);
end

procedure map_enter_p_proc begin
   if (map_first_run) then display_msg(mstr(100));
   if (global_var(684) < 2) then set_global_var(684, 2);
   if (global_var(685) == 14) then display_msg(mstr(101));
   else if (global_var(672) == 3) then display_msg(mstr(102));
   else if (global_var(672) == 8) then display_msg(mstr(103));
   else if (global_var(658) == 2) then begin
      // L'assaut : tout l'abri est contre nous.
      if (map_var(6) == 0) then display_msg(mstr(104));
      set_map_var(6, 1);
   end
   call day_light;
"+Once.Replace("101","105")+@"end

procedure map_update_p_proc begin
   call day_light;
end
","Ca sent la cire, le café et le secret bien gardé. Une affiche dit : \"Souriez, vous n'êtes pas l'expérience.\"¦It smells of floor wax, coffee and well-kept secrets. A poster says: \"Smile, you are not the experiment.\"","Le silence est très bien rangé. Dans la cafétéria, quarante-trois plateaux attendent.¦The silence is very tidy. In the cafeteria, forty-three trays are waiting.","Des caisses, des étiquettes, des scellés. La Confrérie a tout sauvé, sauf l'ambiance.¦Crates, labels, seals. The Brotherhood has saved everything but the atmosphere.","Quelqu'un a passé la serpillière. Pas partout.¦Someone has mopped the floor. Not all of it.","Durance frappe trois coups à la grande porte. Par politesse.¦Durance knocks three times on the great door. Out of courtesy.",NoVoice);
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
  Outside("BONENT","Bonne-Entente",carHome,"Bonne-Entente. Des maisons propres, une longue table, soixante-deux tasses. Et, dans un petit enclos, une tombe par famille.¦Goodwill. Tidy houses, a long table, sixty-two cups. And, inside a little fence, one grave for each family.");
  Outside("VISAVIS","Vis-a-Vis",H(62,107),"Vis-à-Vis. Une route, une clôture au milieu de la route, et des deux côtés les mêmes maisons, dans le même ordre. Quelqu'un crie. En face, quelqu'un répond.¦Loggerheads. A road, a fence down the middle of the road, and the same houses on both sides, in the same order. Somebody shouts. Across the way, somebody shouts back.");
  Outside("PROVID","Providence",H(64,112),"Providence. Ca sent le savon. Une statue du Mérite, une salle du Mérite, une place du Mérite, et à l'entrée, un homme qui tousse.¦Providence. It smells of soap. A statue of Merit, a hall of Merit, a square of Merit, and by the entrance, a man coughing.");
  Outside("RIVETS","les Rivets",H(100,56),"Les Rivets, derrière Dernier Boulon. Une rue, des maisons d'ouvriers, une bonne odeur de grillade, et au bout, un cimetière avec beaucoup de trous.¦The Rivets, behind Last Bolt. One street, workers' houses, a nice smell of grilled meat and, at the far end, a graveyard with a lot of holes.");
  Outside("NEUFCENT","Neuf-Cents",H(54,108),"Neuf-Cents. Des maisons claires, des clôtures droites, des boîtes aux lettres. On dirait l'avant-guerre, si on ne regarde pas les visages. A l'entrée, quelqu'un a peint : \"DEHORS\". Quelqu'un d'autre a ajouté : \"s'il vous plaît\".¦Nine Hundred. Bright houses, straight fences, mailboxes. It could be before the war, if you don't look at the faces. By the entrance somebody has painted: \"GET OUT\". Somebody else has added: \"please\".");
  Outside("ZERO","le Zero",H(54,108),"Le Zéro. La route s'arrête ici, la clôture aussi. Ceux qui n'ont pas voulu choisir un côté y habitent. Les deux côtés leur jettent des pierres, chacun son tour.¦The Zero. The road stops here, and so does the fence. This is where the people who wouldn't pick a side live. Both sides throw stones at them, taking turns.");
  Outside("PASENC","les Pas-Encore",H(84,136),"Les Pas-Encore, derrière la colline de Providence. Des gens attendent en file devant une porte. Le troisième a l'air très patient.¦The Not-Yets, behind Providence's hill. People are standing in line at a door. The third one looks very patient.");
  Outside("BUNKER","Bunker de la Confrerie",H(64,124),"Une cabane en béton, une clôture, un panneau STOP. En dessous, un ronronnement. Quelqu'un a balayé le désert devant la porte.¦A concrete hut, a fence, a STOP sign. A humming from below. Somebody has swept the desert in front of the door.");
  Outside("PEAGE","Peage",H(62,108),"Une barrière, deux tentes, une file d'attente. Un panneau dit : \"Pillage. Prenez un ticket.\"¦A barrier, two tents, a line. A sign says: \"Pillaging. Please take a number.\"");
 }
 // ---- the Pip-Boy's holodisks and the endings of the game, with SHELTER's story book
 static void Disks(){
  var disks=new List<(int gvar,int name,int text,string title,string[] words)>(); void Disk(int gvar,int name,int text,string title,params string[] words)=>disks.Add((gvar,name,text,title,words));
  Disk(Dsl.G["HLOG"],470,22000,"Bonne-Entente¦Goodwill","Observateur : M. Site : Bonne-Entente. Jour 12. Soixante et un sujets, un puits, une chorale. Mes consignes : ne rien leur retirer, ne rien leur donner, ne rien leur dire. Seulement noter.¦Observer: M. Site: Goodwill. Day 12. Sixty-one subjects, one well, one choir. My orders: take nothing from them, give them nothing, tell them nothing. Just take notes.","Jour 340. Rien à signaler. Un couple s'est disputé, puis a dansé.¦Day 340. Nothing to report. A couple had a fight, then danced.","Jour 1 102. Ils ont creusé un deuxième puits. Le premier suffisait. C'est au cas où quelqu'un passerait. La superviseure demande si je leur ai parlé. Elle dit que ces chiffres sont gênants pour les autres sites.¦Day 1,102. They dug a second well. The first one was enough. It's in case somebody comes by. The overseer asks if I told them anything. She says these figures are embarrassing for the other sites.","Jour 2 870. Un enfant a trouvé un micro dans l'épouvantail. Ils ne sont pas en colère. Ils ont posé un mot devant : \"Avez-vous besoin de quelque chose ?\"¦Day 2,870. A child found a microphone in the scarecrow. They aren't angry. They left a note in front of it: \"Is there anything you need?\"","Jour 2 871. J'ai signalé le mot. C'est la règle.¦Day 2,871. I reported the note. Those are the rules.","Jour 2 873. Réponse de l'abri : \"Echantillon non représentatif. Clôture.\" Et, à part, pour moi : \"Cette nuit, dormez dehors.\"¦Day 2,873. Reply from the vault: \"Sample not representative. Closure.\" And separately, for me: \"Tonight, sleep outside.\"","Jour 2 874. Voici leurs noms.¦Day 2,874. These are their names.","(Suivent soixante et un noms, écrits avec soin.)¦(Sixty-one names follow, written with care.)");
  Disk(Dsl.G["HDOS"],471,22400,"Dossier de Vasseur¦Vasseur's file","24 octobre 2077. Le siège ne répond pas. C'est sans doute le week-end.¦October 24, 2077. Headquarters isn't answering. It must be the weekend.","2 janvier 2078. Le siège ne répond pas. Le premier superviseur propose de ne pas en parler. Adopté à l'unanimité, par lui.¦January 2, 2078. Headquarters isn't answering. The first overseer proposes not to mention it. Carried unanimously, by him.","2137. Troisième superviseur. J'ai trouvé ces notes en cherchant du papier. Je les remets où elles étaient. Il faudra commander du papier.¦2137. Third overseer. I found these notes while looking for paper. I'm putting them back where they were. We must order some paper.","2215. Vasseur. J'ai trouvé les notes. S'ils savent, ils s'arrêteront. S'ils s'arrêtent, ils réfléchiront à ce qu'ils ont fait. J'ai changé la serrure.¦2215. Vasseur. I found the notes. If they know, they'll stop. If they stop, they'll think about what they've done. I've changed the lock.","2241. Un étranger est entré à Dernier Boulon. Personne ne l'avait prévu. J'ai relu ma phrase trois fois. Je crois que je suis contente.¦2241. An outsider has walked into Last Bolt. Nobody planned it. I read that sentence over three times. I think I'm glad.");
  var ends=new List<(int gvar,int value,int art,string voice,string words)>(); void End(int gvar,int value,int art,string voice,string words)=>ends.Add((gvar,value,art,voice,words));
  End(685,10,324,"bo_ag","Dernier Boulon resta le village le plus heureux de la région, et personne ne sut jamais pourquoi.\n<Un agent^Une agente> passait chaque semaine toucher sa paye. <Il^Elle> ne buvait jamais l'eau du puits.¦Last Bolt remained the happiest village in the region, and nobody ever knew why.\nAn agent came by every week to collect <his^her> pay. <He^She> never drank the water from the well.");
  End(685,11,325,"bo_br","Brandt et Associés devint la première entreprise prospère des terres désolées. Son eau rendait les gens heureux de la payer.\nAu bout de dix ans, ils n'avaient plus rien, et ils disaient encore merci.¦Brandt and Partners became the first thriving company in the wasteland. Its water made people happy to pay for it.\nAfter ten years they had nothing left, and they were still saying thank you.");
  End(685,12,463,"bo_st","Les quarante-trois habitants de l'Abri 47 apprirent à tenir une pelle. Les ampoules furent nombreuses, et pour une fois, personne ne les compta.\nIls présentèrent leurs excuses au village, un par un. Le village les accepta, puis leur loua les chaises.¦The forty-three dwellers of Vault 47 learned to hold a shovel. There were many blisters, and for once, nobody counted them.\nThey apologized to the village, one by one. The village accepted, then charged them for the chairs.");
  End(685,13,446,"bo_pa","Le programme Bon Voisin continua, avec des volontaires, des contrats et une prime de fin d'année.\nOn y découvrit que les gens se conduisent mieux quand on leur demande leur avis. Le rapport fut aussitôt classé : personne ne l'avait demandé.¦The Good Neighbor Program went on, with volunteers, contracts and a Christmas bonus.\nIt discovered that people behave better when you ask for their opinion. The report was promptly filed away: nobody had asked for it.");
  End(685,14,469,"bo_p9","On retrouva l'Abri 47 des années plus tard. Tout y était en ordre : les plateaux, les badges, les formulaires.\nSur le dernier, en face de \"Des objections ?\", personne n'avait rien coché.¦Vault 47 was found years later. Everything was in order: the trays, the badges, the forms.\nOn the last one, next to \"Any objections?\", nobody had ticked anything.");
  End(685,15,454,"bo_ac","La Confrérie de l'Acier mit en sûreté tout le savoir de l'Abri 47, derrière une porte, derrière une autre porte.\nElle avait juré de le rendre au monde le jour où il en aurait besoin. Ce jour-là, on chercha longtemps la clé.¦The Brotherhood of Steel locked all of Vault 47's knowledge away behind a door, behind another door.\nIt swore to return it to the world on the day the world would need it. On that day, they spent a long time looking for the key.");
  End(685,16,469,"bo_va","La superviseure Vasseur avait prédit que les gens du dehors finissaient toujours par tirer.\nSa dernière courbe s'arrête ce jour-là. C'est la seule de tout l'abri qui se soit révélée exacte.¦Overseer Vasseur had predicted that outsiders always end up shooting.\nHer last chart stops on that day. It is the only one in the whole vault that ever proved accurate.");
  End(685,17,323,"bo_bi","Les quatre villages écoutèrent le bilan jusqu'au bout. Puis chacun demanda pourquoi c'était l'autre qui avait reçu les caisses.\nL'année suivante, ils creusèrent un puits ensemble. On ne sait pas pourquoi. Plus personne ne les observait.¦The four villages listened to the findings to the very end. Then each one asked why it was the others who had been getting the crates.\nThe following year, they dug a well together. Nobody knows why. There was no longer anyone watching.");
  End(685,18,325,"bo_co","L'Abri 47 n'entendit plus jamais personne. La superviseure Vasseur continua d'écrire des rapports, qu'elle inventait. Ce sont les seuls où les gens étaient heureux.\nLa Confrérie rangea le Coeur dans un coffre. Il y bat toujours. Il n'a rien à signaler.¦Vault 47 never heard anyone again. Overseer Vasseur went on writing reports, which she made up. They are the only ones in which people were happy.\nThe Brotherhood put the Core in a safe. It is still beating. It has nothing to report.");
  End(685,19,469,"bo_as","L'Abri 47 fut libéré en une matinée. La Confrérie de l'Acier en garda les machines, les archives et la recette des frites.\nLe rapport d'opération tient en une ligne : \"Aucune perte.\" Personne n'a demandé de qui l'on parlait.¦Vault 47 was liberated in a single morning. The Brotherhood of Steel kept the machines, the archives and the recipe for the french fries.\nThe after-action report is one line long: \"No losses.\" Nobody asked whose.");
  End(672,9,454,"bo_s6","Les paladins du site 6 exécutèrent onze mille ordres, dont pas un n'avait de sens. Ils ne posèrent jamais de question.\nPuis Vasseur mourut, et plus aucun ordre ne vint. Ils décidèrent que c'en était un aussi, et ils restèrent.¦The paladins of Site 6 carried out eleven thousand orders, not one of which made any sense. They never asked a question.\nThen Vasseur died, and no more orders came. They decided that this was an order too, and they stayed.");
  End(688,6,442,"bo_i4","Iris Delmas laissa son casque sur une chaise et partit à pied, sans carnet.\nOn dit qu'elle ne parle plus beaucoup. Mais quand quelqu'un respire à côté d'elle, elle compte.¦Iris Delmas left her headset on a chair and walked away, without a notebook.\nThey say she doesn't talk much any more. But when somebody breathes beside her, she counts.");
  End(669,3,446,"bo_ma","A Dernier Boulon, les caisses arrivaient chaque dimanche. Au bout d'un an, on leur construisit un autel.\nAu bout de deux ans, un mur.¦In Last Bolt, the crates came every Sunday. After a year, they built an altar for them.\nAfter two years, a wall.");
  End(669,5,445,"bo_pr","Providence apprit à planter des choux. C'était long, c'était sale, et cela ne tombait pas du ciel.\nOn y raconte encore l'âge d'or, et <l'étranger ingrat^l'étrangère ingrate> qui l'a cassé.¦Providence learned to plant cabbages. It was slow, it was dirty, and it didn't fall from the sky.\nThey still tell of the golden age there, and of the ungrateful stranger who broke it.");
  End(667,3,441,"bo_vv","Vis-à-Vis et Providence se détestèrent longtemps, avec application.\nCe fut la plus longue période de paix qu'aient connue les Pairs et les Impairs.¦Loggerheads and Providence hated each other for a long time, and worked hard at it.\nIt was the longest peace the Evens and the Odds had ever known.");
  End(664,5,326,"bo_pe","Les Imprévus devinrent la première police de la région. Ils continuèrent de demander cinquante dollars à la barrière.\nMais désormais, on appelait cela un impôt, et les gens faisaient la queue.¦The Contingencies became the region's first police force. They went on charging fifty dollars at the barrier.\nBut now it was called a tax, and people lined up to pay it.");
  End(672,4,445,"bo_cr","La Confrérie de l'Acier creusa à Bonne-Entente pendant onze ans.\nElle y trouva une cuillère, soixante et un corps et, vers la fin, un léger doute.¦The Brotherhood of Steel dug at Goodwill for eleven years.\nIt found one spoon, sixty-one bodies and, towards the end, a slight doubt.");
  End(672,5,320,"bo_ch","Les quatre mille casques coniformes furent remis aux paladins de la Confrérie, au cours d'une cérémonie très digne.\nIls les portèrent au combat. Jamais l'ennemi ne sut s'il devait fuir ou apporter un gâteau.¦The four thousand coniform helmets were presented to the Brotherhood's paladins in a very dignified ceremony.\nThey wore them into battle. The enemy never knew whether to run or bring a cake.");
  End(688,3,442,"bo_ir","Iris Delmas parcourut les terres désolées avec un carnet. Elle demandait aux gens comment ils allaient et, première scientifique, elle attendait la réponse.\nElle remplit neuf cents pages. Personne ne lui demanda jamais d'en couper une seule.¦Iris Delmas wandered the wasteland with a notebook. She asked people how they were and, in a scientific first, she waited for the answer.\nShe filled nine hundred pages. Nobody ever asked her to cut a single one.");
  End(661,6,442,"bo_i6","Chaque automne, elle revenait balayer une boutique de briques, de gauche à droite. Le marchand lisait les neuf pages à voix haute, le soir.\nIl n'a jamais dit qu'il lui pardonnait. Il a demandé la suite.¦Every autumn she came back to sweep a brick shop, from left to right. In the evenings, the merchant read the nine pages aloud.\nHe never said he forgave her. He asked for the sequel.");
  End(661,2,442,"bo_i2","Iris avait envoyé les neuf pages. Elle n'eut jamais de réponse.\nElle comprit, à la longue, que c'en était une. Le soir, sous son souffle, elle comptait jusqu'à ce que l'enfant rie.¦Iris had sent the nine pages. She never got a reply.\nIn time she understood that this was one. At night, under her breath, she counted until the child laughed.");
  End(661,5,442,"bo_i5","Iris avait envoyé les neuf pages. Le marchand les lisait tous les soirs, et attendait qu'on vienne lui lire la dixième.\nIl avait acheté un deuxième balai. Il disait que c'était une affaire.¦Iris had sent the nine pages. The merchant read them every evening, and waited for somebody to come and read him the tenth.\nHe had bought a second broom. He said it was a bargain.");
  End(661,3,442,"bo_i3","Dans le carnet, la page quatre resta blanche, avec seulement une date et un nom de boutique.\nIris disait que c'était mieux ainsi, pour lui. Elle l'avait appris en bas.¦In the notebook, page four stayed blank, with only a date and the name of a shop.\nIris said it was better that way, for him. She had learned that down below.");
  End(654,3,441,"bo_ig","Bertille fit fortune avec ses brochettes. On venait de Redding pour y goûter, et on y restait, parfois.\nAnselme fut enterré un lundi. On en dit le plus grand bien, le mardi.¦Bertille made a fortune with her kebabs. People came from Redding to try them, and some of them stayed.\nAnselme was buried on a Monday. Everybody spoke very highly of him on the Tuesday.");
  End(653,4,446,"bo_go","Blaise éclaira la rue des Rivets pendant soixante ans. Le jour où il s'éteignit, on s'aperçut que personne ne connaissait son nom.\nSur la plaque, on grava : \"Lampe\".¦Blaise lit Rivet Street for sixty years. The day he went out, it turned out that nobody knew his name.\nOn the plaque they carved: \"Lamp\".");
  End(643,5,463,"bo_nc","Neuf-Cents reçut une lettre d'excuses de toute la vallée. On en corrigea les fautes, puis on l'encadra.\nLes voisins vinrent même à la fête. Ils restèrent près de la porte, et ils ne touchèrent pas à la tarte.¦Nine Hundred received a letter of apology from the whole valley. They corrected the spelling, then they framed it.\nThe neighbors even came to the party. They stayed near the door, and they didn't touch the pie.");
  End(643,4,469,"bo_n2","Officiellement, il n'y eut plus jamais de goules dans la vallée. Les pompes tombèrent en panne l'une après l'autre.\nLa nuit, quelqu'un venait les réparer. Au matin, chacun remerciait le Ciel, ou un cousin.¦Officially, there were never any ghouls in the valley again. The pumps broke down, one after another.\nAt night, somebody came and fixed them. In the morning, everyone thanked Heaven, or a cousin.");
  End(641,3,446,"bo_44","Monsieur Quarante-Quatre continua de céder le passage à tout le monde.\nMais il ne disait plus rien, et les gens trouvaient cela impoli.¦Mister Forty-Four went on letting everyone go first.\nBut he no longer said a word, and people thought it rude.");
  End(650,3,445,"bo_fi","Aux Pas-Encore, une nouvelle file se forma dès le lendemain. Personne ne savait où elle menait.\nElle s'allonge toujours. On dit que les derniers arrivés sont les plus confiants.¦In the Not-Yets, a new line formed the very next day. Nobody knew where it led.\nIt is still growing. They say the latest arrivals are the most hopeful.");
  End(645,4,454,"bo_gr","Au bunker, l'odeur du pain grillé ne partit jamais. En dix ans, quatorze frères sur quatorze avaient goûté.\nAucun ne l'avoua aux autres. La Confrérie de l'Acier avait enfin un secret.¦The smell of toast never left the bunker. Within ten years, fourteen brothers out of fourteen had tasted it.\nNot one of them told the others. The Brotherhood of Steel finally had a secret.");
  // Both languages share the lists, so the numbers of the disks are set first.
  Both(en=>{ var ids=DialogueDocument.Read("pipboy.msg",Fs.ReadFile("text/english/game/pipboy.msg")).Entries.Select(e=>e.Id).ToHashSet(); foreach(var d in disks) if(ids.Contains(d.name)||Enumerable.Range(d.text,300).Any(ids.Contains)) throw new Exception("pipboy lines taken"); });
  Lists("pipboy",disks.SelectMany(d=>new[]{(d.name,d.title),(d.text,"**END-DISK**¦**END-DISK**")}).ToDictionary(z=>z.Item1,z=>z.Item2)); GameList.Append(Fs,"data/holodisk.txt",new[]{"","# Dernier Boulon"}.Concat(disks.Select(d=>d.gvar+", "+d.name+", "+d.text)).ToList());
  Both(en=>{ var book=StoryBook.Load(Fs); string W(string z)=>en?Two(z).en:Two(z).fr;
   foreach(var d in disks) book.Disks.First(q=>q.Gvar==d.gvar).Words=string.Join("\n\n",d.words.Select(W));
   int at=book.Slides.FindIndex(z=>z.Gvar==409); foreach(var e in ends){ var one=book.Slides.Find(q=>q.Voice==e.voice); if(one==null) book.Slides.Insert(at++,one=new EndingSlide{Gvar=e.gvar,Value=e.value,Art=e.art,Voice=e.voice}); one.Words=W(e.words); }
   // The heroine's endings: the game looks for them in another folder, and shows nothing when they are not there.
   var men=ends.ToDictionary(e=>e.voice,e=>W(e.words)); woman=true; foreach(var e in ends) book.Slides.Find(q=>q.Voice==e.voice).Words=W(e.words); woman=false; book.Save(Fs);
   foreach(var e in ends) GameList.Write(Fs,"text/english/cuts_female/"+e.voice+".txt",Fs.ReadFile("text/english/cuts/"+e.voice+".txt"),false,false); foreach(var e in ends) book.Slides.Find(q=>q.Voice==e.voice).Words=men[e.voice];
   foreach(string p in book.Problems(0,new EndingPictures(Fs))) if(book.Slides.Any(z=>z.Voice.StartsWith("bo_")&&p.StartsWith("Ending "+(book.Slides.IndexOf(z)+1)+":"))||p.Contains("Bonne")||p.Contains("Goodwill")||p.Contains("Vasseur")) Say("story: "+p); foreach(string f in book.Save(Fs)) Say("  "+f); foreach(var d in disks) if(StoryBook.Load(Fs).Disks.First(q=>q.Gvar==d.gvar) is var h&&(h.TextId!=d.text||h.NameId!=d.name)) throw new Exception("disk moved"); }); }
}
public static partial class Make {
 static void LinkOut(MapObject from,int map,int hex,int level,int turn=3){ if(!MapLink.TryRead(from,Db,20,out var l)) throw new Exception("no link"); l.Map=map; l.Hex=hex; l.Level=level; l.Turn=turn; l.Write(from,20); }
 static MapObject Look(MapObject o,string art){ o.Fid=(o.Fid&~0xFFF)|(ArtOf(art)&0xFFF); return o; }
 static int Next(FalloutMap m,int e,int from,MapObject o){ var w=Free(m,e,from); return Enumerable.Range(1,4).SelectMany(r=>HexLattice.Disc(o.Tile,r)).Where(x=>x!=o.Tile).OrderByDescending(x=>BuildingGeometry.Hy(x)).First(w.Contains); }
 /// People and things of the new story, on the three maps.
 static void Extra(Town t,int s0,int g,int[] number,Town v,Town b){ const int TEAM=231,ABRI=232,ACIER=233; var m=t.M;
  // ---- the town: hatch, intercom, well, trader, refugees and the Brotherhood's camp
  t.E=2; int at=Near(m,2,g,128,64); var trap=t.S(197,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at),0,false); m.AttachObjectScript(trap,Index["BOTRAPP"]); at=Near(m,2,g,130,66); var box=t.S(57,1,1); m.RemoveObject(box); box=t.S(171,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at),0,false); m.AttachObjectScript(box,Index["BOINTER"]); t.S(141,128,65,0,false);
  t.E=0; var well=t.S(383,80,94); m.AttachObjectScript(well,Index["BOPUITS"]);
  Hold(t,Person(t,0,s0,59,77,111,1,TEAM,"BOFERDI"),4);
  foreach(var (x,y,art) in new[]{(98,130,"nmvalt"),(94,131,"nfvalt"),(102,122,"nmvalt"),(80,124,"nfvalt"),(107,107,"nmvalt")}) Look(Person(t,0,s0,65,x,y,(x+y)%6,TEAM,"BOREFUG"),art);
  t.S(612,96,64,0,false); t.S(401,92,60); t.S(402,94,59); t.S(178,90,62); t.S(323,84,62);
  void Steel(Town w,int e,int from,int x,int y,int rot,int gun,string script,int pid=190){ var o=Person(w,e,from,pid,x,y,rot,ACIER,script); o.Data[5]=22; if(script=="BOPALAD") o.Data[8]=150; if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,2); } }
  void Monk(Town w,int e,int from,int x,int y){ Look(Person(w,e,from,63,x,y,3,ACIER,"BOSCRIB"),"harobe"); }
  Steel(t,0,s0,97,68,3,15,"BOPATRO",189); Steel(t,0,s0,104,72,4,115,"BOPATR2"); Steel(t,0,s0,88,72,3,15,"BOPATR2");
  // ---- the vault
  var a=v.M; int s=a.EnteringTile, q=VaultBuild.Lift[1], l=VaultBuild.Lift[2]; MapObject In(int e,int x,int y,int rot,int pid,string script,string art){ return Look(Person(v,e,e==0?s:e==1?q:l,pid,x,y,rot,ABRI,script),art); }
  In(0,117,65,3,68,"BOSOLEN","nfvalt"); Hold(v,In(0,120,75,4,134,"BOBRAND","hmjmps"),8); foreach(var (x,y,r) in new[]{(105,84,3),(103,86,3),(98,75,1)}) Hold(v,In(0,x,y,r,71,"BOSECUR","hmjmps"),8);
  In(1,89,107,2,63,"BOAUGUS","nmoldd"); foreach(var (x,y,r,art) in new[]{(100,102,2,"nmvalt"),(106,113,4,"nfvalt"),(85,112,1,"nmvalt"),(96,122,3,"nfvalt"),(108,90,3,"nmvalt")}) In(1,x,y,r,65,"BORESID",art); Hold(v,In(1,84,104,2,72,"BOSECUR","hfjmps"),8);
  In(2,82,97,2,65,"BOCORBI","nmlabb"); In(2,104,85,3,65,"BOPAULI","nmvalt"); In(2,103,96,1,65,"BOGASPA","hmjmps"); In(2,134,109,4,66,"BOVASSE","hfjmps"); In(2,122,128,2,67,"BOBRUNO","hmjmps"); foreach(var (x,y,r,art) in new[]{(76,87,1,"nmlabb"),(99,91,2,"nfvalt"),(111,117,4,"nmvalt"),(75,97,2,"nmlabb")}) In(2,x,y,r,65,"BORESID",art); Hold(v,In(2,100,116,4,71,"BOSECUR","hmjmps"),8); Hold(v,In(2,124,117,4,72,"BOSECUR","hfjmps"),8);
  // somebody in a vault suit in every room
  int k=0; foreach(var (e,x,y,r) in new[]{(0,104,72,2),(1,76,84,2),(1,89,86,3),(1,99,86,2),(1,110,87,4),(1,79,121,1),(1,90,121,5),(1,102,121,0),(1,113,121,2),(2,101,102,3),(2,75,95,2),(2,64,92,3),(2,133,120,1),(2,124,130,5),(2,140,106,3),(2,88,100,2)}) In(e,x,y,r,k%2==0?65:66,"BORESID",k++%2==0?"nmvalt":"nfvalt");
  { var iris=Person(v,2,l,IrisPid&0xffffff,62,101,4,ABRI,"BOIRIS"); Db.TryGet(IrisPid,out var ip); iris.Data[5]=ip.AiPacket; Hold(v,iris,8); v.Item(iris,29,2); }
  Steel(v,2,l,136,112,3,15,"BOPALAD",189); Monk(v,2,l,99,111); Steel(v,2,l,92,113,2,28,"BOPALA2"); Steel(v,0,s,104,89,3,115,"BOPALA2"); Steel(v,0,s,99,105,3,15,"BOPALA2"); Steel(v,1,q,92,109,3,28,"BOPALA2"); Steel(v,2,l,95,115,3,15,"BOPALA2");
  // site 6: a flat of the living quarters
  Steel(v,1,q,99,87,3,0,"BOPALAD",189); Monk(v,1,q,97,90); Steel(v,1,q,102,83,2,0,"BOPALA2"); Steel(v,1,q,95,88,4,0,"BOPALA2");
  a.AttachObjectScript(VaultBuild.Cabinet,Index["BOARCHI"]); a.AttachObjectScript(VaultBuild.Console_,Index["BOCONSO"]); foreach(var o in VaultBuild.Lifts) a.AttachObjectScript(o,Index["BOASCEN"]); foreach(var o in VaultBuild.Hats) a.AttachObjectScript(o,Index["BOCHAPO"]);
  int foot=Next(a,0,s,VaultBuild.LadderUp); LinkOut(VaultBuild.LadderUp,number[0],Next(m,2,g,trap),2); LinkOut(trap,number[1],foot,0);
  // the way out of the cave, to the world map
  v.E=0; int n=0; foreach(int hex in Free(a,0,s).Where(h=>BuildingGeometry.Hx(h)<=73).ToList()){ var o=v.Put(5,22,BuildingGeometry.Hx(hex),BuildingGeometry.Hy(hex)); o.Data[1]=-2; o.Data[2]=0; o.Data[3]=0; o.Data[4]=0; n++; } Say("vault way out: "+n+" hexes, ladder foot "+foot);
  // ---- Goodwill
  var w=b.M; int z=w.EnteringTile; Look(Person(b,0,z,63,96,104,3,TEAM,"BOMOISE"),"nmoldd"); foreach(var o in Goodwill.Crosses) w.AttachObjectScript(o,Index["BOCROIX"]); foreach(var o in Goodwill.Mounds) w.AttachObjectScript(o,Index["BOTOMBE"]);
  foreach(var (x,y,gun) in new[]{(66,92,94),(63,96,8),(68,99,10)}){ var o=Look(Person(b,0,z,134,x,y,2,ABRI,"BOCLOT"),"hmmetl"); Hold(b,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) b.Item(o,p.AmmoTypePid,1); b.Item(o,40,1); }
  Steel(b,0,z,110,111,3,15,"BOPALAD",189); Monk(b,0,z,106,112); Steel(b,0,z,114,116,2,115,"BOPALA2"); Steel(b,0,z,98,111,4,28,"BOPALA2");
  foreach(var (x,y,what) in new[]{(76,77,284),(118,90,126),(100,71,325)}){ var c=w.Objects[0].First(o=>(o.Pid>>24)==0&&Math.Abs(BuildingGeometry.Hx(o.Tile)-x)<2&&Math.Abs(BuildingGeometry.Hy(o.Tile)-y)<2); b.Item(c,what,2); }
 }
 /// The second zones and the bunker.
 static void Folk2(Town[] q,int[] number){ const int TEAM=231,VILLAGE=234,FORT=236,SQUAD=233,SLAVER=237; int[] elev={0,0,0,0};
  void P(int i,int e,int from,int pid,int x,int y,int rot,int team,string script,string art,int gun=0,int caps=0){ var w=q[i]; var o=Person(w,e,from,pid,x,y,rot,team,script); if(art!=null) Look(o,art); if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,1); } if(caps>0) w.Item(o,41,caps); }
  int s=q[0].M.EnteringTile; P(0,0,s,63,92,130,3,TEAM,"BOANSEL","nmoldd",0,12); P(0,0,s,66,109,71,4,TEAM,"BOBERTI","nfmaxx",7,45); P(0,0,s,66,106,92,4,TEAM,"BOSIMON","nfpeas"); P(0,0,s,159,119,104,3,TEAM,"BOBLAIS",null,0,40);
  foreach(var (x,y,r,a) in new[]{(100,60,2,"nmpeas"),(97,78,3,"nfbrlp"),(104,86,5,"nmbrlp"),(80,64,2,"nmpeas"),(96,116,0,"nmbpea"),(119,82,3,"nfpeas"),(80,98,2,"nmbrlp")}) P(0,0,s,65,x,y,r,TEAM,"BORIVE",a);
  s=q[1].M.EnteringTile; P(1,0,s,66,109,101,4,VILLAGE,"BOZOE","nfpeas"); P(1,0,s,65,109,104,1,VILLAGE,"BOZEPH","nmpeas"); P(1,0,s,217,100,109,3,SLAVER,"BOMALOR","hmlthr",94,180); P(1,0,s,217,104,111,4,SLAVER,"BOMALO2","nmlthr",8,20);
  foreach(var (x,y,r,a,n) in new[]{(102,118,1,"nfbrlp","BOODETT"),(107,120,4,"nmbrlp","BODENIS")}){ q[1].E=0; var o=q[1].Put(1,x==102?66:65,x,y,r,false); o.Data[6]=VILLAGE; q[1].M.AttachObjectScript(o,Index[n]); Look(o,a); }
  foreach(var (x,y,r,a) in new[]{(76,100,2,"nmbpea"),(98,96,3,"nfbrlp"),(86,107,0,"nmbrlp"),(116,110,5,"nmoldd")}) P(1,0,s,65,x,y,r,VILLAGE,"BOZERO",a);
  s=q[4].M.EnteringTile; P(4,0,s,159,97,99,3,VILLAGE,"BODOLOR",null,0,60); P(4,0,s,179,113,111,2,VILLAGE,"BOHUBER",null,0,25); P(4,0,s,258,74,99,1,VILLAGE,"BOTICKE",null); P(4,0,s,179,92,111,1,VILLAGE,"BOBLAI2",null); foreach(var (x,y,r,pid) in new[]{(70,109,1,159),(118,98,3,179),(86,99,4,159),(104,109,0,258),(125,110,5,159),(66,99,2,179),(100,118,3,159)}) P(4,0,s,pid,x,y,r,VILLAGE,"BONEUF",null);
  s=q[2].M.EnteringTile; P(2,0,s,66,102,97,0,VILLAGE,"BOAGATH","nfpeas"); P(2,0,s,65,102,88,0,VILLAGE,"BOPASE","nmbpea"); P(2,0,s,66,102,91,0,VILLAGE,"BOPASE","nfbrlp"); foreach(var (x,y,r,a) in new[]{(102,100,0,"nmbrlp"),(102,103,0,"nmoldd"),(76,84,2,"nfbrlp"),(92,110,3,"nmpeas")}) P(2,0,s,65,x,y,r,VILLAGE,"BOPASE",a);
  P(2,0,s,66,90,118,1,VILLAGE,"BOCHARI","nfvred",0,150); P(2,0,s,65,98,116,4,VILLAGE,"BOBARNA","nmpeas");
  // ---- the bunker
  var b=q[3]; s=b.M.EnteringTile; int one=Quarters.Lift[1], two=Quarters.Lift[2]; void Steel(int e,int from,int x,int y,int rot,int gun,string script,int pid=190,int team=FORT){ var o=Person(b,e,from,pid,x,y,rot,team,script); o.Data[5]=22; if(script=="BOPALAD") o.Data[8]=150; if(gun>0){ Hold(b,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) b.Item(o,p.AmmoTypePid,2); } }
  P(3,0,s,63,96,100,3,FORT,"BOINITI","harobe"); Steel(0,s,106,101,3,15,"BOPALA2",190,SQUAD); Steel(0,s,90,113,4,28,"BOPALA2",190,SQUAD);
  Steel(1,one,80,83,2,0,"BOFORTE"); P(3,1,one,65,84,86,5,FORT,"BOFORTE","hmmaxx"); P(3,1,one,68,119,87,3,FORT,"BOARMUR","hfcmbt"); P(3,1,one,63,80,112,2,FORT,"BOFORTE","harobe"); P(3,1,one,63,104,110,3,FORT,"BOCOLAS","harobe"); P(3,1,one,65,97,117,0,FORT,"BOFORTE","harobe"); P(3,1,one,65,121,112,4,FORT,"BOFORTE","nmdocc"); Steel(1,one,92,98,2,28,"BOFORTE"); Steel(1,one,117,98,4,0,"BOCOLI2");
  P(3,2,two,63,84,82,3,FORT,"BOMELIS","harobe"); P(3,2,two,63,121,78,3,FORT,"BOANCIE","nmoldd"); Steel(2,two,115,88,2,115,"BOFORTE"); Steel(2,two,126,88,4,115,"BOFORTE"); P(3,2,two,63,121,113,2,FORT,"BOFORTE","harobe");
  Steel(2,two,101,111,3,15,"BOPALAD",189,SQUAD); P(3,2,two,63,84,113,3,SQUAD,"BOSCRIB","harobe"); Steel(2,two,96,112,2,28,"BOPALA2",190,SQUAD); Steel(2,two,107,112,4,15,"BOPALA2",190,SQUAD); Steel(2,two,96,98,2,115,"BOFORTE");
  foreach(var o in Quarters.Lifts) b.M.AttachObjectScript(o,Index["BOLIFT2"]);
  void In(int i,int e,int x,int y,params (int pid,int n)[] what){ var c=q[i].M.Objects[e].Where(o=>(o.Pid>>24)==0).OrderBy(o=>Math.Abs(BuildingGeometry.Hx(o.Tile)-x)+Math.Abs(BuildingGeometry.Hy(o.Tile)-y)).First(); foreach(var w in what) q[i].Item(c,w.pid,w.n); }
  In(0,0,77,57,(41,14),(81,1)); In(0,0,80,75,(284,1)); In(0,0,118,77,(41,31),(125,1)); In(3,1,73,120,(29,1),(41,18)); In(3,1,76,121,(40,1)); In(3,1,115,106,(48,1),(40,2));
  foreach(var o in Quarters.Holes) q[0].M.AttachObjectScript(o,Index["BOTROU"]);
  // ---- on foot from one zone to the next: the exits of one side lead to the other map
  void Way(Town from,int side,int map,int x,int y,int turn){ int n=0; foreach(var o in from.M.Objects[0].Where(o=>o.Pid==(5<<24|side)&&o.Data[1]==-2)){ o.Data[1]=map; o.Data[2]=H(x,y); o.Data[3]=0; o.Data[4]=turn; n++; } Say("way of "+n+" hexes to map "+map); if(n==0) throw new Exception("no way"); }
  Way(q[0],19,number[0],72,132,0); Way(town,18,number[6],104,46,3); Way(q[1],16,number[3],144,108,4); Way(villages[0],17,number[7],48,106,1); Way(q[2],18,number[4],112,60,3); Way(villages[1],19,number[8],88,142,0);
 }
 static Town town; static Town[] villages;
 /// Who lives in the three villages.
 static void Folk(Town[] t){ const int VILLAGE=234,RAIDER=235; void P(int i,int pid,int x,int y,int rot,string script,string art,int gun=0,int item=0){ var w=t[i]; var o=Person(w,0,w.M.EnteringTile,pid,x,y,rot,i==2?RAIDER:VILLAGE,script); if(art!=null) Look(o,art); if(gun>0){ Hold(w,o,gun); Db.TryGet(gun,out var p); if(p.AmmoTypePid>0) w.Item(o,p.AmmoTypePid,1); } if(item>0) w.Item(o,41,item); }
  P(0,66,78,99,3,"BOHORTE","nfpeas",item:30); P(0,65,78,109,0,"BOACHIL","nmpeas",item:25); P(0,63,95,104,4,"BOCELES","nmbsnp"); foreach(var (x,y,r) in new[]{(98,99,3),(116,99,2),(118,88,4),(88,99,3)}) P(0,66,x,y,r,"BOPAIR",(x+y)%2==0?"nfbrlp":"nfpeas"); foreach(var (x,y,r) in new[]{(96,109,0),(114,109,5),(118,118,3),(88,110,0)}) P(0,65,x,y,r,"BOIMPA",(x+y)%2==0?"nmbrlp":"nmpeas");
  P(1,66,105,76,3,"BOFELIC","nfvred",item:120); P(1,63,78,93,3,"BOSERAP","nmboxx"); P(1,63,60,115,4,"BOLAZAR","nmbpea"); foreach(var (x,y,r,a) in new[]{(100,79,0,"nfvred"),(110,82,0,"nfmaxx"),(108,95,2,"nfvred"),(107,111,4,"nfpeas"),(90,111,1,"nfvred"),(118,121,3,"nfpeas"),(100,96,3,"nfmaxx")}) P(1,66,x,y,r,"BOPROV",a);
  P(2,60,92,103,4,"BOPRUDE","hflthr",10,60); foreach(var (x,y,r,g,a) in new[]{(87,98,4,8,"nmlthr"),(87,107,4,94,"hmlthr"),(94,94,3,7,"nmlthr"),(100,96,2,0,"nfmetl"),(104,119,3,94,"nmlthr"),(78,86,2,0,"hmlthr")}) P(2,71,x,y,r,"BOIMPR",a,g,12); P(2,71,76,103,4,"BOCOLIN","nmlthr",8,3);
  t[1].M.AttachObjectScript(Villages.Bounty,Index["BOMANNE"]); t[2].M.AttachObjectScript(Villages.Board,Index["BOCALEN"]); t[0].M.AttachObjectScript(Villages.Letters1,Index["BOAFFIC"]); t[0].M.AttachObjectScript(Villages.Letters2,Index["BOAFFIC"]);
  void In(int i,int x,int y,params (int pid,int n)[] what){ var c=t[i].M.Objects[0].Where(o=>(o.Pid>>24)==0).OrderBy(o=>Math.Abs(BuildingGeometry.Hx(o.Tile)-x)+Math.Abs(BuildingGeometry.Hy(o.Tile)-y)).First(); foreach(var w in what) t[i].Item(c,w.pid,w.n); }
  In(0,77,86,(41,22),(436,1)); In(0,77,115,(41,21),(436,1)); In(0,116,85,(284,2)); In(0,116,114,(284,3)); In(1,132,88,(41,64),(106,2)); In(2,110,118,(40,1),(41,35)); In(2,107,113,(236,1),(98,1));
 }
}
