using System; using System.Text.RegularExpressions; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using UnityEngine; using OFFalloutEditor;
public static partial class Make {
 public const string Mod="dernier_boulon", MapFile="BOULON2.MAP", Place="Dernier Boulon"; static readonly string Compiler=Paths.Full(Environment.GetEnvironmentVariable("SSLC")??"deps/sslc/build/bin/sslc"); static readonly string RpuHeaders=Paths.Full(Environment.GetEnvironmentVariable("RPU_HEADERS")??"deps/Fallout2_Restoration_Project/scripts_src/headers");
 static readonly Encoding L1=Encoding.GetEncoding(28591); static GameFileSystem Fs=>T.Vfs; static ProtoDatabase Db=>T.Db; static readonly Dictionary<string,int> Index=new Dictionary<string,int>(); static readonly Dictionary<int,string> Names=new Dictionary<int,string>();
 static string Src=>Path.Combine(T.Root,"scripts_src"); static int H(int x,int y)=>BuildingGeometry.Tile(x,y); static void Say(string s)=>Console.WriteLine(s);
 /// The scripts of the first version, in its order: a saved game keeps the line numbers of the people it has met.
 static readonly string[] First={"BOBASIL","BOFIRMI","BOODILE","BONINO","BOJOSET","BOLEO","BOLEO2","BOOUVRI","BOVILLA","BOGARDE","BORAT","BORATG","BOSTASH","BOLAMPE","BOGENER","BOULON"};
 /// Without the game (./build.sh ssl): every script is written to work/ssl and compiled there, and nothing is installed.
 public static bool Dry; static List<string> dry;
 static int Register(string name,string about,int locals,string shown){ if(Dry){ if(dry==null){ dry=Enumerable.Range(0,1500).Select(k=>"x"+k).ToList(); dry.AddRange(First); } if(Index.ContainsKey(name)) throw new Exception("script exists "+name); int here=dry.IndexOf(name); if(here<0){ here=dry.Count; dry.Add(name); } Index[name]=here; if(shown!=null) Names[here+101]=shown; return here; }
  var g=new DialogueGraph{ScriptName=name,NpcName=about}; string[] lines=DialogueSetup.Lines(Fs); int old=Array.IndexOf(First,name);
  if(DialogueSetup.LineOf(lines,First[0])<0){ GameList.Append(Fs,DialogueSetup.List,First.Select(n=>DialogueSetup.NewLine(new DialogueGraph{ScriptName=n,NpcName=n})).ToArray()); lines=DialogueSetup.Lines(Fs); }
  if(old>=0){ int at=DialogueSetup.LineOf(lines,name); if(at<0||Index.ContainsKey(name)) throw new Exception("script line of "+name); lines[at]=Regex.Replace(DialogueSetup.NewLine(g),@"local_vars=\d+","local_vars="+locals); GameList.Write(Fs,DialogueSetup.List,L1.GetBytes(string.Join("\r\n",lines)+"\r\n"),false,false); Index[name]=at; if(shown!=null) Names[at+101]=shown; return at; }
  if(DialogueSetup.LineOf(lines,name)>=0) throw new Exception("script exists "+name); string line=DialogueSetup.NewLine(g); line=System.Text.RegularExpressions.Regex.Replace(line,@"local_vars=\d+","local_vars="+locals); GameList.Append(Fs,DialogueSetup.List,new[]{line}); Index[name]=lines.Length; if(shown!=null) Names[lines.Length+101]=shown; return lines.Length; }
 /// The engine gives experience in silence: the game's own scripts say how much, and so do ours (generic.msg 100 and 101, Swift Learner counted).
 static string Told(string ssl)=>Regex.Replace(ssl,@"give_exp_points\((\d+)\);",z=>"begin give_exp_points("+z.Groups[1].Value+"); display_msg(message_str(14, 100) + ("+z.Groups[1].Value+" + (("+z.Groups[1].Value+" * 5 * has_trait(0, dude_obj, 50)) / 100)) + message_str(14, 101)); end");
 /// The three levels, always, even on a map with only one: the high resolution patch (f2_res) reads the three of them, and when the file ends too soon it leaves it open.
 /// After some fifteen arrivals the game had no file left (warning of sfall, seen by Fabien). Every .edg of the game and of the Restoration Project has the three.
 static byte[] Edges(byte[] b){ int Int(int i)=>b[i]<<24|b[i+1]<<16|b[i+2]<<8|b[i+3]; if(Int(4)!=1) throw new Exception("edg version "+Int(4)); int last=0; for(int i=28;i+20<=b.Length;i+=20) last=Int(i); var r=new List<byte>(b); for(int e=last+1;e<3;e++) foreach(int v in new[]{e,199,0,39800,39999}) r.AddRange(new[]{(byte)(v>>24),(byte)(v>>16),(byte)(v>>8),(byte)v}); return r.ToArray(); }
 static void Compile(string name,string ssl){ ssl=Wear.Script(name,Fair.Kills(name,Courage.Script(name,Fame.Guard(name,Stage.Script(name,Told(ssl)))))); if(Dry){ string dir=Paths.Full("work/ssl"); Directory.CreateDirectory(dir); string file=Path.Combine(dir,name.ToLowerInvariant()+".ssl"), built=Path.ChangeExtension(file,".int"); File.WriteAllBytes(file,L1.GetBytes(ssl)); string said=DialogueExport.RunCompiler(Compiler,file,built,out bool good); if(!good) Say("!!! "+name+" does not compile:\n"+said); else foreach(string l in said.Split((char)10)) if((l.Contains("rror")||l.Contains("arning"))&&!l.Contains("ld.so")&&!l.Contains("CR+LF")) Say(name+": "+l); File.Delete(built); return; }
  Directory.CreateDirectory(Src); string path=Path.Combine(Src,name.ToLowerInvariant()+".ssl"), made=Path.Combine(Src,name.ToLowerInvariant()+".int"); File.WriteAllBytes(path,L1.GetBytes(ssl)); string log=DialogueExport.RunCompiler(Compiler,path,made,out bool ok); if(!ok) throw new Exception(name+" does not compile:\n"+log); foreach(string l in log.Split((char)10)) if((l.Contains("rror")||l.Contains("arning"))&&!l.Contains("ld.so")&&!l.Contains("CR+LF")) Say(name+": "+l); GameList.Write(Fs,"scripts/"+name.ToLowerInvariant()+".int",File.ReadAllBytes(made),false,false); File.Delete(made); }
 static void Raw(string name,string about,int locals,string shown,string ssl,params string[] texts){ int i=Register(name,about,locals,shown); Compile(name,"/* "+name+" - "+about+". Dernier Boulon. */\r\n#define NAME ("+(i+1)+")   // ligne dans scripts.lst\r\n"+ssl.Replace("\r","").Replace("\n","\r\n")); var doc=DialogueDocument.CreateNew(name+".MSG"); doc.Entries.Clear(); for(int k=0;k<texts.Length;k++) doc.Entries.Add(new DialogueEntry{Id=100+k,Text=texts[k]}); Text(name,doc); }
 /// A menu one comes back to ("suite", and the sub-menus whose name ends in 2) with nothing left to ask is not shown: the talk ends, or goes back to the main menu.
 static string Quiet(string ssl){
  var suite=Regex.Match(ssl,@"// suite\r?\nprocedure (Node\d+) begin"); string main=suite.Success?suite.Groups[1].Value:null;
  return Regex.Replace(ssl,@"// (suite|[a-z]+2)(\r?\n)procedure (Node\d+) begin\r?\n(.*?)\r?\nend\r?\n",m=>{ bool sub=m.Groups[1].Value!="suite"; if(sub&&main==null) return m.Value; string n=m.Groups[2].Value,body=m.Groups[4].Value; var any=new List<string>();
   foreach(Match q in Regex.Matches(body,@"(?:if \((.*)\) then begin\r?\n\s*)?giQ_Option\((-?\d+), NAME, \d+, (Node\d+_\d+),")){ var act=Regex.Match(ssl,@"procedure "+q.Groups[3].Value+@" begin\r?\n(.*?)\r?\nend",RegexOptions.Singleline).Groups[1].Value; if(Regex.IsMatch(act,@"call NodeEnd;")||sub&&act.Contains("call "+main+";")) continue; int iq=int.Parse(q.Groups[2].Value); string c=q.Groups[1].Success?"("+q.Groups[1].Value+")":"(1 == 1)"; any.Add("("+c+" and (get_critter_stat(dude_obj, 4) "+(iq<0?"<= "+(-iq):">= "+iq)+"))"); }
   string none="   // Plus rien a demander : "+(sub?"on revient au menu.":"la conversation se ferme.")+n+(any.Count==0?"":"   if (not ("+string.Join(" or ",any)+")) then begin"+n)+"      call "+(sub?main:"NodeEnd")+";"+n+"      return;"+n+(any.Count==0?"":"   end"+n);
   return any.Count==0?m.Value:"// "+m.Groups[1].Value+n+"procedure "+m.Groups[3].Value+" begin"+n+none+body+n+"end"+n; },RegexOptions.Singleline); }
 static void Talk(D d,string shown,string extra,Func<string,string> change=null){ var g=d.G; if(Stage.Calls.TryGetValue(g.ScriptName,out var hail)){ extra=Stage.Call(g.ScriptName,extra); if(!notes.TryGetValue(g.ScriptName,out var said)) notes[g.ScriptName]=said=new Dictionary<int,string>(); said[Stage.Line]=hail.text; } int locals=g.LocalVarCount()+(g.ScriptName=="BOIRIS"?1:0); if(g.ScriptName=="BOCLOT") locals=1; foreach(string i in g.Validate()) throw new Exception(g.ScriptName+": "+i); g.ScriptIndex=Register(g.ScriptName,g.NpcName,locals,shown); foreach(string w in g.Warnings()) if(!w.Contains("local_vars=")) Say("  "+g.ScriptName+" "+w);
  string ssl=DialogueExport.WriteSsl(g); if(change!=null) ssl=change(ssl); ssl=Quiet(ssl);
  // Attaquer depuis talk_p_proc bloque le script du personnage jusqu'au rechargement (le dialogue n'est pas fini : l'opcode sort sans rendre la main). L'attaque part donc de critter_p_proc.
  if(ssl.Contains("fight_after := 1")){ const string inTalk="   if (fight_after) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);", inLife="procedure critter_p_proc begin\n"; if(!ssl.Contains(inTalk)||!extra.Contains(inLife)) throw new Exception(g.ScriptName+": fight without critter_p_proc"); ssl=ssl.Replace(inTalk,"   // fight_after : voir critter_p_proc"); extra=extra.Replace(inLife,inLife+"   if (fight_after) then begin\n      fight_after := 0;\n      attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\n"); }
  Compile(g.ScriptName,ssl+"\r\n// ---- Comportement ----\r\n"+extra.Replace("\r","").Replace("\n","\r\n")); var doc=DialogueExport.WriteMsg(g); if(notes.TryGetValue(g.ScriptName,out var own)) foreach(var n in own) doc.Entries.Add(new DialogueEntry{Id=n.Key,Text=n.Value}); doc.Entries.Sort((a,b)=>a.Id.CompareTo(b.Id)); Text(g.ScriptName,doc); }
 const string Defend="procedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(6, 1);\nend\nprocedure critter_p_proc begin\n   if (map_var(6) == 1) then begin\n      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);\n   end\nend\n";
 const string Hurt="procedure damage_p_proc begin\n   if (source_obj == dude_obj) then set_map_var(6, 1);\nend\n";

 static string Rat(bool boss)=>@"
procedure start;
procedure map_enter_p_proc;
procedure critter_p_proc;
procedure timed_event_p_proc;
procedure destroy_p_proc;

procedure start begin
end

procedure map_enter_p_proc begin
   add_timer_event(self_obj, 10 * random(2, 8), 1);
end

procedure critter_p_proc begin
   if (elevation(self_obj) == elevation(dude_obj)) then begin
      if ((tile_distance_objs(self_obj, dude_obj) <= "+(boss?"9":"12")+@") and obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);
   end
end

// Les rats vont et viennent tant que le joueur est au meme niveau.
procedure timed_event_p_proc begin
   if ((elevation(self_obj) == elevation(dude_obj)) and (combat_is_initialized == 0) and ((critter_state(self_obj) bwand 1) == 0)) then begin
      reg_anim_func(2, self_obj);
      reg_anim_func(1, 1);
      reg_anim_obj_move_to_tile(self_obj, tile_num_in_direction(tile_num(self_obj), random(0, 5), random(1, 3)), -1);
      reg_anim_func(3, 0);
   end
   add_timer_event(self_obj, 10 * random(4, 10), 1);
end

// Variable de carte 0 : rats de la cave. 1 : rats des galeries. GVAR 680 : la quete de Basile.
procedure destroy_p_proc begin
   variable where;
   if (elevation(self_obj) == 2) then where := 1; else where := 0;
   if (map_var(where) > 0) then set_map_var(where, map_var(where) - 1);
"+(boss?"   display_msg(message_str(NAME, 101));\n":"")+@"   if ((map_var(0) == 0) and (map_var(1) == 0)) then begin
      display_msg(message_str(NAME, 100));
      if (global_var(680) == 1) then set_global_var(680, 2);
   end
end
";
 static string Floats(string pick)=>@"
procedure start;
procedure talk_p_proc;
procedure critter_p_proc;
procedure damage_p_proc;

procedure start begin
end

procedure talk_p_proc begin
   variable line;
"+pick+@"
   if (map_var(6) == 1) then line := 100;
   float_msg(self_obj, message_str(NAME, line), 0);
end

procedure damage_p_proc begin
   if (source_obj == dude_obj) then set_map_var(6, 1);
end

procedure critter_p_proc begin
   if (map_var(6) == 1) then begin
      if (obj_can_see_obj(self_obj, dude_obj)) then attack_complex(dude_obj, 0, 1, 0, 0, 30000, 0, 0);
   end
end
";
 /// How the first people of the town look, when the player examines them.
 static readonly Dictionary<string,string> FirstLooks=new Dictionary<string,string>{{"BOBASIL","C'est le maire. Il a les mains propres, et un tournevis tout neuf à la ceinture.¦The mayor. He has clean hands and a brand new screwdriver on his belt."},{"BOFIRMI","Un marchand, appuyé sur son balai. Il te regarde comme il regarderait une étagère à remplir.¦A shopkeeper, leaning on his broom. He looks at you the way he'd look at an empty shelf."},{"BOODILE","Une femme solide, un carnet à la main. Elle y note combien de doigts il reste à chacun de ses ouvriers.¦A sturdy woman with a notebook. She counts her workers in fingers."},{"BONINO","Un jeune homme pâle. Il a encore ses dix doigts, et il ne sait pas quoi en faire.¦A pale young man. He's got all ten fingers and doesn't know where to put them."},{"BOJOSET","Une vieille femme, assise sur une chaise encore plus vieille qu'elle.¦An old woman on an old chair. It's the chair that's worried."},{"BOLEO","Un gamin noir de poussière. Il serre contre lui un jouet tout neuf, avec une étiquette bleue.¦A kid, black with dust. He's clutching a brand new toy with a blue tag on it."},{"BOLEO2","C'est Léo. On l'a lavé, sans doute de force. Il regarde le toit avec intérêt.¦Léo. He's been washed, probably by force. He's looking at the roof."},};
 static void Scripts(int car){
  foreach(var l in FirstLooks) notes[l.Key]=new Dictionary<int,string>{{110,l.Value}};
  var old=new Dictionary<string,D>{{"Basile",Content.Basile()},{"Firmin",Content.Firmin()},{"Odile",Content.Odile()},{"Nino",Content.Nino()},{"Josette",Content.Josette()},{"Leo",Content.Leo()},{"LeoHome",Content.LeoHome()}}; Voices(old); Crowds(); Crowds2(); Things();
  Talk(old["Basile"],"Basile",Defend+Looks(110)); 
  Talk(old["Firmin"],"Firmin",Defend+Looks(110),s=>{ string at="set_local_var("; int i=s.IndexOf("procedure FillShop begin"); int j=s.IndexOf("then begin",i); int k=s.IndexOf("\r\n",j)+2; return s.Substring(0,k)+"      // L'usine tourne de nouveau : Firmin vend ses couteaux.\r\n      if ((global_var(682) >= 3) and (obj_is_carrying_obj_pid(self_obj, 236) == 0)) then begin\r\n         item_obj := create_object_sid(236, 0, 0, -1);\r\n         add_mult_objs_to_inven(self_obj, item_obj, 2);\r\n         item_obj := create_object_sid(45, 0, 0, -1);\r\n         add_mult_objs_to_inven(self_obj, item_obj, 4);\r\n      end\r\n"+s.Substring(k); });
  Talk(old["Odile"],"Odile",Defend+Looks(110));
  Talk(old["Nino"],"Nino",Defend+"// Renvoye par Odile, il a quitte la ville a la visite suivante.\nprocedure map_enter_p_proc begin\n   if (map_var(4) == 2) then destroy_object(self_obj);\nend\n"+Looks(110));
  Talk(old["Josette"],"Josette",Hurt+Looks(110));
  Talk(old["Leo"],"Léo",Hurt+"// Une fois la voie libre, il remonte.\nprocedure go_home begin\n   if (map_var(5) == 1) then set_obj_visibility(self_obj, 1);\nend\nprocedure map_enter_p_proc begin\n   call go_home;\nend\nprocedure map_update_p_proc begin\n   call go_home;\nend\nprocedure destroy_p_proc begin\n   set_map_var(5, 2);\nend\n"+Looks(110),s=>s.Replace("procedure start;","procedure start;\r\nprocedure go_home;"));
  Talk(old["LeoHome"],"Léo",Hurt+"// Il n'est a la boutique qu'apres son sauvetage.\nprocedure here begin\n   if (map_var(5) == 1) then set_obj_visibility(self_obj, 0);\n   else set_obj_visibility(self_obj, 1);\nend\nprocedure map_enter_p_proc begin\n   call here;\nend\nprocedure map_update_p_proc begin\n   call here;\nend\n"+Looks(110),s=>s.Replace("procedure start;","procedure start;\r\nprocedure here;"));
  Raw("BOOUVRI","Ouvriers de l'usine",0,"Ouvrier",Floats("   if (map_var(2) == 1) then line := random(105, 108);\n   else line := random(101, 104);\n   if ((global_var(680) >= 2) and (random(1, 3) == 1)) then line := 109;")+Looks(110),
   "On va te passer sous la presse !","Sans la génératrice, on astique les machines. Odile dit que ça compte comme du repos.","Odile est d'une humeur, en ce moment...","Ca gratte sous le plancher. Au moins, il y en a qui travaillent.","Encore une journée à trier des boulons. Le dernier, c'est Basile qui l'a. Sous clé.","T'entends ça ? C'est la presse. Et ça ? C'est Marcel.","Quarante pointes de lance par jour. On demande jamais dans qui.","Grâce à toi, on a de nouveau mal au dos. Merci !","Mets pas tes doigts là-dedans. Les miens y sont déjà.","On peut enfin redescendre à la cave. C'était bien, d'avoir une excuse.","Un ouvrier de l'usine. Avant de te saluer, il vérifie combien de doigts il lui reste.¦A worker. He counts his fingers before he waves.");
  Raw("BOVILLA","Habitants",0,"Habitante",Floats("   line := random(101, 105);\n   if (map_var(5) == 1) then line := random(103, 106);\n   if ((global_var(684) >= 1) and (global_var(672) < 3) and (random(1, 3) == 1)) then line := 107;\n   if ((global_var(680) < 1) and (random(1, 6) == 1)) then line := 109;\n   if (map_var(5) == 2) then line := 110;\n   if (random(1, 2) == 1) then begin\n      if (global_var(685) == 11) then line := 111;\n      else if ((global_var(685) == 12) or (global_var(685) == 15) or (global_var(685) == 16)) then line := 112;\n      else if (global_var(685) == 13) then line := 113;\n      else if ((global_var(685) == 14) or (global_var(685) == 19)) then line := 114;\n      else if (global_var(685) == 17) then line := 115;\n   end\n   if (random(1, 4) == 1) then begin\n      if (global_var(643) == 5) then line := 117;\n      else if (global_var(643) == 4) then line := 118;\n      else if (global_var(642) >= 2) then line := 116;\n      else if ((global_var(640) == 2) or (global_var(640) == 3)) then line := 119;\n   end\n   if ((global_var(677) == 1) and (random(1, 2) == 1)) then line := 108;")+Looks(120),
   "A l'aide !","Pauvre Firmin. Son petit Léo a disparu. Depuis hier, il rend la monnaie juste.","Les rats ont mangé la moitié de nos réserves. L'autre moitié, c'étaient les voisins.","Il fait chaud. Il fait toujours chaud.","Le puits est bon, tu peux boire. La pompe se répare toute seule, la nuit. On ne regarde pas.","Firmin vend de tout. C'est la maison de briques. Il te vendra aussi le chemin du retour.","Le petit Léo est rentré ! Firmin a offert une tournée. Puis il a apporté l'addition.","Les gens en armure ont confisqué mon réveil. Pour ma sécurité.","Tout va bien. Tout va très bien. Tu veux ma maison ?",
   "Voilà <un tribal^une tribale> ! Range l'argent et sors les perles !¦A tribal! Put the money away. Get out the beads.",
   "Le petit Léo est mort. Firmin a commencé par marchander le cercueil, et puis il a pris le plus cher.¦Little Léo's dead. Firmin haggled over the coffin. Then he took the most expensive one.",
   "On achète l'eau en bouteilles, maintenant. Quand j'ai fini, je rends la bouteille, ils la remplissent à notre puits, et je la rachète.¦We buy our water in bottles now. I give back the bottle, they fill it at the well, and I buy it again.",
   "J'ai un réfugié de l'abri dans ma remise. Il m'a demandé le mot de passe de la porte. J'ai dû lui montrer la poignée.¦I've got a refugee in the shed. He asked me for the password to the door. I said: the handle.",
   "On me paie pour dire comment je vais ! Quand je pense à toutes ces années où je me suis plaint gratuitement...¦They pay me to say how I am. I used to complain for free. What a waste.",
   "On a trouvé du savon, en bas, beaucoup de savon. Il y en avait assez pour quarante-trois personnes.¦We found some soap. A lot of soap. Enough for forty-three.",
   "Tout un abri m'a écoutée ronfler pendant des années. Mon mari dit qu'il m'avait prévenue.¦A whole Vault listened to me snore. My husband says he warned me.",
   "Il paraît que c'est une goule qui a réparé la pompe. J'ai été tellement choqué que j'ai arrêté de boire pendant trois heures.¦They say it was a ghoul who fixed the pump. I gave up drinking for three hours.",
   "On s'est tous excusés auprès des goules. J'ai signé la lettre, moi aussi. D'un faux nom, au cas où.¦We apologized to the ghouls. I signed it. With a fake name, just in case.",
   "Les goules sont parties, et la pompe est tombée en panne. On ne peut pas tout avoir.¦No more ghouls! No more pump either. You can't have everything.",
   "La nuit, on entend une tondeuse sous le plancher. Pourtant, il n'y a pas d'herbe, sous le plancher.¦At night we hear a lawnmower under the floor. There's no grass under the floor.",
   "Une habitante du village. Elle sait déjà ce que tu as mangé ce matin.¦A townswoman. She already knows what you had for breakfast.");
  Raw("BOGARDE","Garde de l'entree",0,"Gus",Floats("   line := random(101, 104);\n   if ((global_var(684) >= 1) and (global_var(672) < 3) and (random(1, 2) == 1)) then line := 105;\n   if (random(1, 5) == 1) then line := 106;\n   if ((global_var(664) == 1) and (random(1, 2) == 1)) then line := 108;\n   if ((global_var(664) == 5) and (random(1, 2) == 1)) then line := 109;")+Looks(107),
   "Tu vas le regretter !","Bienvenue à Dernier Boulon. Range tes armes. S'il te plaît.","Au nord, la Fosse et ses esclavagistes. Au sud, les voisins. Va plutôt au nord.","Le maire ? Basile est devant sa maison. Et pour manger, c'est aux Rivets, au sud. Ne demande pas quoi.","L'usine, c'est le grand bâtiment de tôle. La nuit, elle fait des bruits. Moi, je garde l'autre côté.","Des boîtes de conserve géantes patrouillent au nord. J'ai dit bonjour. Elles ont pris mon nom.","On ne veut pas de goules en ville ! Sauf pour réparer la pompe, bien sûr. Mais la nuit, et par-derrière.¦No ghouls in town! Except to fix the pump. At night. Around back.","C'est Gus, le garde. Il tient son arme par le bon bout, et on sent que c'est récent.¦Gus, the guard. He's holding his gun by the right end. It's recent.","Les pillards sont passés jeudi, et ils avaient la clé. Je leur ai tenu la porte, je savais pas quoi faire d'autre.¦The raiders came by on Thursday. They had the key. I held the door.","Le village a de vrais gardes, maintenant. Alors moi, je garde les gardes. De loin.¦We've got new guards. Real ones. I guard the guards. From a distance.");
  Raw("BORAT","Rats de la cave",0,null,Rat(false),"Le silence est retombé sous l'usine. Il n'y a plus un rat vivant.","");
  Raw("BORATG","La Grosse",0,"La Grosse",Rat(true),"Le silence est retombé sous l'usine. Il n'y a plus un rat vivant.","La Grosse s'effondre. Plus rien ne bouge dans son nid.");
  Raw("BOSTASH","Caisse de Nino",0,null,@"
procedure start;
procedure use_p_proc;
procedure description_p_proc;

procedure start begin
end

procedure use_p_proc begin
   if ((source_obj == dude_obj) and (map_var(3) == 0)) then begin
      set_map_var(3, 1);
      display_msg(message_str(NAME, 101));
   end
end

procedure description_p_proc begin
   script_overrides;
   display_msg(message_str(NAME, 100));
end
","Une caisse poussée dans un coin, sous une vieille couverture.","Sous la couverture : des boulons neufs, du fil de cuivre, des outils. Le tout porte le poinçon de l'usine.");
  Raw("BOLAMPE","Lampes de l'usine",0,null,@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure light;

procedure start begin
end

// Les lampes ne brillent que si la generatrice tourne (variable de carte 2).
procedure light begin
   if (map_var(2) == 1) then obj_set_light_level(self_obj, 100, 8);
   else obj_set_light_level(self_obj, 0, 0);
end

procedure map_enter_p_proc begin
   call light;
end

procedure map_update_p_proc begin
   call light;
end
","");
  // The generator: S.H.E.L.T.E.R.'s "Use an item on it..."
  var gen=new SceneryScript{Title="Generatrice de l'usine",Name="BOGENER",Look="La génératrice de l'usine. Le capot est ouvert et l'odeur de brûlé ne trompe pas."};
  SceneryRule Rule(Action<SceneryRule> f){ var r=gen.AddRule(); r.Once=false; f(r); return r; }
  void Works(SceneryRule r){ r.When.Add(C.Is(M.Gen,0)); r.Results.Add(A.MVar(M.Gen,1)); r.Results.Add(A.Quest(Q.Gen,2)); r.Results.Add(A.Xp(75)); }
  Rule(r=>{r.Pid=229;r.UsedUp=true;r.Once=true;r.Says="Le nouveau régulateur se met en place avec un clic. La génératrice tousse, hoquette, puis se met à gronder. Les lampes s'allument.";Works(r);});
  Rule(r=>{r.Skill=13;r.Once=true;r.Check=CheckKind.SkillRoll;r.CheckRef=13;r.CheckMod=-20;r.Says="Un bout de fil, deux coups de clé et beaucoup d'audace. La génératrice se met à gronder. Les lampes s'allument.";r.FailSays="Une gerbe d'étincelles, et plus rien. Ce n'est pas encore ça.";Works(r);});
  Rule(r=>{r.Pid=0;r.UsedUp=false;r.When.Add(C.Is(M.Gen,0));r.Says="Rien. Le régulateur a grillé : il faut le remplacer, ou bien le réparer.";});
  Rule(r=>{r.Pid=0;r.UsedUp=false;r.When.Add(C.Is(M.Gen,1));r.Says="La génératrice ronronne. Mieux vaut ne plus y toucher.";});
  foreach(string p in gen.Problems()) throw new Exception("generator: "+p);
  { var g=gen.ToGraph(); g.ScriptIndex=gen.ScriptIndex=Register(gen.Name,gen.Title,g.LocalVarCount(),null); Compile(gen.Name,DialogueExport.WriteSsl(g)); Text(gen.Name,DialogueExport.WriteMsg(g)); }
  // The map script uses the headers of the Restoration Project for the light of day and for the car.
  int me=Register("BOULON","Carte de Dernier Boulon",0,null); string link=Path.Combine(T.Root,"headers"); 
  Compile("BOULON",("/* BOULON - Carte de Dernier Boulon. Se compile avec les en-tetes du Restoration Project. */\n#define SCRIPT_REALNAME \"boulon\"\n#include \""+RpuHeaders+"/define.h\"\n#include \""+RpuHeaders+"/updatmap.h\"\n#define NAME ("+(me+1)+")   // ligne dans scripts.lst\n#include \""+RpuHeaders+"/command.h\"\n"+@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure day_light;

procedure start begin
end

procedure day_light begin
   if (dude_elevation == 0) then begin
      Lighting;
   end else if (dude_elevation == 1) then set_light_level(BASEMENT_LIGHT);
   else set_light_level(CAVERN_LIGHT);
end

procedure map_enter_p_proc begin
   if (map_first_run) then display_msg(mstr(100));
   Check_Create_Car("+car+@", 0)
   call day_light;
"+Once+@"end

procedure map_update_p_proc begin
   call day_light;
end
").Replace("\r","").Replace("if (map_first_run) then display_msg(mstr(100));",Depths.Hush("BOULON2","if (map_first_run) then display_msg(mstr(100));")).Replace("procedure map_enter_p_proc begin\n",Fair.Procs+Echo.Procs+"\nprocedure map_enter_p_proc begin\n"+Fair.Enter("BOULON2",0)+Echo.Enter("BOULON2",102)+Depths.SilentEnter("BOULON2",102+Echo.Texts("BOULON2").Length)+Usable("   ","BOULON2")+Posted("BOULON2")+Tidy("BOULON2")).Replace("\n","\r\n"));
  var md=DialogueDocument.CreateNew("BOULON.MSG"); md.Entries.Clear(); md.Entries.Add(new DialogueEntry{Id=100,Text="Quelques maisons de tôle le long d'une vieille route, une odeur de métal froid : voici Dernier Boulon."}); md.Entries.Add(new DialogueEntry{Id=101,Text=NoVoice}); { int line=102; foreach(string z in Echo.Texts("BOULON2").Concat(Depths.SilentText("BOULON2"))) md.Entries.Add(new DialogueEntry{Id=line++,Text=z.Split('¦')[0]}); } Text("BOULON",md);
 }

 static HashSet<int> Free(FalloutMap m,int e,int from){ int s=m.EnteringTile,l=m.EnteringElevation; var b=CaveCheck.Blocked(m,e,Db); foreach(var o in m.Objects[e].Where(o=>BuildingTemplate.IsDoor(Db,o.Pid))) b.Remove(o.Tile); var w=new HashSet<int>(CaveCheck.Walk(from,b)); foreach(var o in m.Objects[e]) if(o.ObjectType==ObjectType.Critter||BuildingTemplate.IsDoor(Db,o.Pid)||PidUtil.IsExitGrid(o.Pid)) w.Remove(o.Tile); return w; }
 static int Near(FalloutMap m,int e,int from,int x,int y){ var w=Free(m,e,from); int want=H(x,y); int at=Enumerable.Range(0,8).SelectMany(r=>HexLattice.Disc(want,r)).FirstOrDefault(w.Contains); if(at==0) throw new Exception("nobody can stand near "+x+","+y+" e"+e+" of "+m.Name+", "+w.Count+" hexes can be reached"); if(at!=want) Say($"   moved {x},{y} e{e} -> {BuildingGeometry.Hx(at)},{BuildingGeometry.Hy(at)}"); return at; }
 static MapObject Person(Town t,int e,int from,int pid,int x,int y,int rot,int team,string script){ t.E=e; int at=Near(t.M,e,from,x,y); var o=t.Put(1,pid,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at),rot,false); o.Data[6]=team; if(script!=null) t.M.AttachObjectScript(o,Index[script]); t.E=0; return o; }
 /// Does this drawing have a picture for the weapon it holds? (GameArt falls back on the empty hand; the game does not: it draws nothing.)
 static bool CanHold(int fid){ int w=fid>>12&15; string art=T.Art.ResolveObjectArt(fid&~0xF000); if(art==null||fid>>24!=1) return art!=null; int cut=art.LastIndexOf('/')+1; return w==0||Fs.FileExists(art.Substring(0,cut+6)+(char)('d'+w-1)+"a.frm")||Fs.FileExists(art.Substring(0,cut+6)+(char)('d'+w-1)+"a.fr0"); }
 static void Hold(Town t,MapObject o,int item){ t.Item(o,item,1,2); Db.TryGet(item,out var p); int f=(o.Fid&~0xF000)|(p.WeaponLook<<12); string art=T.Art.ResolveObjectArt(f); if(CanHold(f)) o.Fid=f; else Say("!!! arme que ce personnage ne sait pas tenir (il serait invisible en jeu) : "+item+" "+art); }
 static void Link(FalloutMap m,MapObject from,int hex,int level,int turn=3){ if(!MapLink.TryRead(from,Db,20,out var l)) throw new Exception("no link"); l.Map=MapLink.NumberHere(l.Kind,0); l.Hex=hex; l.Level=level; l.Turn=turn; l.Write(from,20); }

 public static void All(){
  string dir=ModWork.FolderOf(T.Root,Mod); if(Directory.Exists(dir)) Directory.Delete(dir,true); if(Directory.Exists(Src)) Directory.Delete(Src,true); ModWork.SetOn(T.Root,Mod,false);
  ModWork.Create(T.Root,Mod,"Fabien","Dernier Boulon : une vallée au sud de la Fosse, un abri qui l'écoute, et la Confrérie de l'Acier qui cherche l'abri."); T.Open(); if(!Fs.UseMod(Mod)) throw new Exception("mod not loaded"); Prog.Learn();
  string[] files={MapFile,"ABRI47.MAP","BONENT.MAP","VISAVIS.MAP","PROVID.MAP","PEAGE.MAP","RIVETS.MAP","ZERO.MAP","PASENC.MAP","BUNKER.MAP","NEUFCENT.MAP","RELAIS.MAP","AVANT.MAP","EGLISE.MAP","STATION.MAP","FOND1.MAP","FOND2.MAP","KERMES2.MAP"}; var maps=MapMusic.Load(Fs); var number=files.Select(f=>maps.Add(f)).ToArray(); for(int i=0;i<files.Length;i++) Gates.Number[files[i].Replace(".MAP","")]=number[i]; int area=WorldLocations.Load(Fs).Locations.Max(l=>l.AreaNumber)+1; Dsl.Numbers["A_DB"]=area; Dsl.Numbers["A_AB"]=area+1; Dsl.Numbers["A_BE"]=area+2; Dsl.Numbers["A_VV"]=area+3; Dsl.Numbers["A_PR"]=area+4; Dsl.Numbers["A_PE"]=area+5; Dsl.Numbers["M_DB"]=number[0]; Dsl.Numbers["M_AB"]=number[1]; Dsl.Numbers["M_BE"]=number[2]; Dsl.Numbers["M_VV"]=number[3]; Dsl.Numbers["M_PR"]=number[4]; Dsl.Numbers["M_PE"]=number[5]; Dsl.Numbers["M_RI"]=number[6]; Dsl.Numbers["M_ZE"]=number[7]; Dsl.Numbers["M_PA"]=number[8]; Dsl.Numbers["M_BK"]=number[9]; Dsl.Numbers["A_BK"]=area+6; Dsl.Numbers["M_NC"]=number[10]; Dsl.Numbers["A_NC"]=area+7; Dsl.Numbers["M_RL"]=number[11]; Dsl.Numbers["A_RL"]=area+8; Dsl.Numbers["M_AV"]=number[12]; Dsl.Numbers["A_AV"]=area+9; Dsl.Numbers["M_EG"]=number[13]; Dsl.Numbers["M_ST"]=number[14]; Dsl.Numbers["M_F1"]=number[15]; Dsl.Numbers["M_F2"]=number[16]; Dsl.Numbers["M_KE"]=number[17]; Dsl.Numbers["A_KE"]=area+11; Dsl.Numbers["M_FA"]=number[15]; Dsl.Numbers["M_FB"]=number[16]; Dsl.Numbers["A_EG"]=area+10; Items(); Cabin(); Stage.BarSign(); Stage.Pictures(); IrisProto(); Mates.Register(); MateProtos(); Courage.Write(Fs,L1); var vault=VaultBuild.Build(); var be=Goodwill.Build(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var three=new[]{Villages.VisAVis(),Villages.Providence(),Villages.Tollhouse()}; var four=new[]{Quarters.Rivets(),Quarters.Zero(),Quarters.NotYets(),Quarters.Bunker(),Quarters.NineHundred()}; var camp=Quarters.Relay(); var post=Quarters.Outpost(); var church=Quarters.Church(); var fair=Quarters.Fairground(); var under=Quarters.Station(); var deep=Quarters.Deep1(); foreach(var l in vault.Log.Concat(be.Log).Concat(three.SelectMany(z=>z.Log)).Concat(four.SelectMany(z=>z.Log)).Where(l=>l.Contains("False"))) Say(l);
  var t=TownBuild.Outside(); TownBuild.Cellar(t); TownBuild.Gallery(t); var m=t.M; foreach(var l in t.Log.Where(l=>l.Contains("False"))) Say(l);
  Scripts(Gates.Car("BOULON2")); MapScripts(); Late();
  // ---- the ways down
  t.E=1; var up1=t.S(139,95,92,0); var hole1=t.S(584,113,98,0,false); t.E=0; var up2=m.Objects[2].First(o=>Db.SubtypeOf(o.Pid)==3);
  int Beside(int e,MapObject o,int dx,int dy)=>H(BuildingGeometry.Hx(o.Tile)+dx,BuildingGeometry.Hy(o.Tile)+dy);
  int top=Beside(0,TownBuild.LadderDown,0,2), c1=Beside(1,up1,1,3), c2=Beside(1,hole1,0,2), g=Beside(2,up2,0,2);
  Link(m,TownBuild.LadderDown,c1,1); Link(m,up1,top,0); Link(m,hole1,g,2); Link(m,up2,c2,1); Console.WriteLine($"cellar start {c1} gallery start {g}");
  // ---- people of the town
  int s0=m.EnteringTile; const int TEAM=231,RATS=230;
  var mayor=Person(t,0,s0,445,72,99,3,TEAM,"BOBASIL"); var shop=Person(t,0,s0,424,91,89,3,TEAM,"BOFIRMI"); var boss=Person(t,0,s0,66,123,80,3,TEAM,"BOODILE"); var nino=Person(t,0,s0,63,114,86,2,TEAM,"BONINO"); var granny=Person(t,0,s0,64,114,117,3,TEAM,"BOJOSET"); var kid=Person(t,0,s0,52,95,92,4,TEAM,"BOLEO2");
  var w1=Person(t,0,s0,67,113,93,1,TEAM,"BOOUVRI"); var w2=Person(t,0,s0,65,121,88,2,TEAM,"BOOUVRI"); var w3=Person(t,0,s0,65,104,108,2,TEAM,"BOOUVRI"); var v1=Person(t,0,s0,68,79,113,1,TEAM,"BOVILLA"); var v2=Person(t,0,s0,66,101,116,5,TEAM,"BOVILLA"); var guard=Person(t,0,s0,71,58,99,4,TEAM,"BOGARDE"); Hold(t,guard,7);
  Person(t,0,s0,9,84,110,2,TEAM,null);
  foreach(var o in new[]{mayor,boss,w1,w2}) t.Item(o,41,o==mayor?25:8); t.Item(granny,284,1); t.Item(nino,20,1);
  // ---- Leo and the rats
  Person(t,2,g,52,75,109,1,TEAM,"BOLEO"); int n1=0,n2=0;
  foreach(var (p,x,y) in new[]{(11,101,102),(11,97,106),(11,111,96),(11,116,100),(11,111,105),(112,117,96)}){ Person(t,1,c1,p,x,y,(x+y)%6,RATS,"BORAT"); n1++; }
  foreach(var (p,x,y) in new[]{(11,90,84),(11,82,78),(11,78,92),(11,112,68),(112,86,76),(112,124,66),(112,138,84),(113,134,92),(110,128,99)}){ Person(t,2,g,p,x,y,(x+y)%6,RATS,"BORAT"); n2++; } var big=Person(t,2,g,111,119,64,3,RATS,"BORATG"); n2++; t.Item(big,Dsl.Items["TAG"],1); Extra(t,s0,g,number,vault,be); Folk(three); town=t; villages=three; Folk2(four,number); Crowdfolk(t,three,four,vault); Welcome(t,three,four,be); RelayFolk(camp); OutpostFolk(post); ChurchFolk(church); FairFolk(fair); StationFolk(under); DeepFolk(deep); Quests.Folk(z=>z=="ABRI47"?vault:z=="BUNKER"?four[3]:z=="RELAIS"?camp:three[1]); Signs(camp,post,church);
  m.GlobalVars.Clear(); m.GlobalVars.AddRange(new[]{n1,n2,0,0,0,0,0,0});
  // ---- things that do something
  var genr=m.Objects[0].First(o=>o.Pid==(2<<24|656)); m.AttachObjectScript(genr,Index["BOGENER"]);
  m.AttachObjectScript(TownBuild.Stash,Index["BOSTASH"]); t.Item(TownBuild.Stash,75,1); t.Item(TownBuild.Stash,98,2);
  foreach(var (x,y) in new[]{(110,80),(118,80),(126,80),(112,90),(121,92),(128,88)}){ var o=t.S(141,x,y,0,false); m.AttachObjectScript(o,Index["BOLAMPE"]); }
  foreach(var (x,y) in new[]{(91,88),(88,94),(70,89),(88,120),(112,115)}) t.S(141,x,y,0,false);
  Under(t,c1,g);
  foreach(var o in m.Objects[0].Where(o=>o.ObjectType==ObjectType.Critter&&o.Sid!=-1)) if(!Index.ContainsValue(m.FindScriptBySid(o.Sid).Index)) Say("other script on "+Town.Art(o)+": "+Db.ScriptNames[m.FindScriptBySid(o.Sid).Index]);
  // ---- lists of the game
  m.ScriptIndex=Index["BOULON"]+1; m.Name=MapFile; vault.M.MapIndex=number[1]; vault.M.ScriptIndex=Index["ABRI47"]+1; be.M.ScriptIndex=Index["BONENT"]+1; for(int i=0;i<3;i++) three[i].M.ScriptIndex=Index[files[3+i].Replace(".MAP","")]+1; for(int i=0;i<5;i++) four[i].M.ScriptIndex=Index[files[6+i].Replace(".MAP","")]+1; camp.M.ScriptIndex=Index["RELAIS"]+1; post.M.ScriptIndex=Index["AVANT"]+1; church.M.ScriptIndex=Index["EGLISE"]+1; fair.M.ScriptIndex=Index["KERMES"]+1; under.M.ScriptIndex=Index["STATION"]+1; deep.M.ScriptIndex=Index["FOND1"]+1; string[] titles={Place,"Abri 47","Bonne-Entente","Vis-a-Vis","Providence","Le Peage","Les Rivets","Le Zero","Les Pas-Encore","Bunker de la Confrerie","Neuf-Cents","Le Relais","Poste avance","Church-City","Station 61","Sous l'abri","La copie","La Kermesse"}, music={"18modoc","10labone","14necro","12junktn","22vcity","05raider","18modoc","12junktn","14necro","04brothh","18modoc","05raider","04brothh","14necro","10labone","14necro","18modoc","05raider"};
  string wind="gntlwin1:20, gntlwind:20, gustwind:10, dogbark:10, animal:10, vulture:10";
  for(int i=0;i<files.Length;i++){ maps.Put(files[i],"lookup_name",titles[i]); maps.Set(files[i],music[i]); maps.Put(files[i],"can_rest_here",i==1||i==9||i>=14&&i!=17?"No,No,No":"Yes,No,No"); if(i!=1&&(i<14||i==17)) maps.Put(files[i],"ambient_sfx",i!=2?wind:"gntlwin1:30, gntlwind:30, gustwind:20, gustwin1:20"); } GameList.Write(Fs,MapMusic.ListPath,L1.GetBytes(maps.Text),false,false);
  // The valley south of the Den: the towns stand on the open ground between the two ridges, a day or two apart.
  int Art(string file){ const string list="art/intrface/intrface.lst"; string[] l=ProtoDatabase.SplitLines(Fs.ReadFile(list)); int n=l.Length; GameList.Write(Fs,"art/intrface/"+file+".frm",File.ReadAllBytes("art/"+file+".frm"),false,true); if(File.Exists("art/french/"+file+".frm")) GameList.Write(Fs,"art/french/intrface/"+file+".frm",File.ReadAllBytes("art/french/"+file+".frm"),false,true); GameList.Append(Fs,list,new[]{file+".frm"}); return n; }
  // The button of each place in the town list of the world map: the label SHELTER draws (TownLabel, 82 x 18 on the game's own blue plate), in English and in French.
  var words=new Dictionary<string,(string fr,string en)>{{"wm_boul",("DERNIER BOULON","LAST BOLT")},{"wm_abr47",("ABRI 47","VAULT 47")},{"wm_bonne",("BONNE-ENTENTE","HARMONY")},{"wm_visav",("VIS-A-VIS","LOGGERHEADS")},{"wm_provi",("PROVIDENCE","PROVIDENCE")},{"wm_peage",("LE PEAGE","THE TOLLHOUSE")},{"wm_bunkr",("BUNKER","BUNKER")},{"wm_neufc",("NEUF-CENTS","NINE HUNDRED")},{"wm_relai",("LE RELAIS","THE RELAY")},{"wm_avant",("POSTE AVANCE","OUTPOST")},{"wm_egli",("CHURCH-CITY","CHURCH-CITY")},{"wm_kerme",("LA KERMESSE","THE FUNFAIR")}};
  int Label(string key){ var w=words[key]; uint[] pal=T.Art.PaletteArgb; int n=TownLabel.Add(Fs,w.en,pal); string file=ProtoDatabase.SplitLines(Fs.ReadFile("art/intrface/intrface.lst"))[n].Split(',',';',' ','\t')[0].Trim();
   GameList.Write(Fs,"art/french/intrface/"+file,FrmPicture.Pack(TownLabel.Draw(w.fr,Fs,pal),TownLabel.Width,TownLabel.Height,0,0,0,0),false,true); Say("label "+n+" "+file+" : "+w.fr+" / "+w.en); return n; }
  string Area(int n,string name,int x,int y,bool on,string size,string map,string label,params (string look,int x,int y)[] zones)=>string.Join("\r\n",new[]{"","[Area "+n+"]","area_name="+name,"world_pos="+x+","+y,"start_state="+(on?"On":"Off"),"size="+size,"townmap_art_idx="+(map==null?-1:Art(map)),"townmap_label_art_idx="+(label==null?-1:Label(label))}.Concat(zones.Select((z,i)=>"entrance_"+i+"="+(z.look[0]=='?'?"Off":"On")+","+z.x+","+z.y+","+z.look.TrimStart('?')+",-1,-1,0")));   // "?name": an entrance one has to find first (mark_area_known(1, map, 1))
  int[,] at={{430,365},{378,408},{438,452},{300,540},{415,560},{362,478},{478,640},{262,455},{650,770},{560,680},{540,560},{345,650}};
  GameList.Append(Fs,WorldLocations.CityPath,new[]{Area(area,Place,at[0,0],at[0,1],true,"Medium","twnboul","wm_boul",(Place,150,150),("Les Rivets",290,320),("?Abri 47",90,395)),Area(area+1,"Abri 47",at[1,0],at[1,1],false,"Small",null,"wm_abr47",("Abri 47",-1,-1)),Area(area+2,"Bonne-Entente",at[2,0],at[2,1],false,"Small",null,"wm_bonne",("Bonne-Entente",-1,-1)),Area(area+3,"Vis-a-Vis",at[3,0],at[3,1],false,"Medium","twnvisv","wm_visav",("Vis-a-Vis",150,150),("Le Zero",290,320)),Area(area+4,"Providence",at[4,0],at[4,1],false,"Medium","twnprov","wm_provi",("Providence",150,150),("Les Pas-Encore",290,320)),Area(area+5,"Le Peage",at[5,0],at[5,1],false,"Small",null,"wm_peage",("Le Peage",-1,-1)),Area(area+6,"Bunker de la Confrerie",at[6,0],at[6,1],false,"Small",null,"wm_bunkr",("Bunker de la Confrerie",-1,-1)),Area(area+7,"Neuf-Cents",at[7,0],at[7,1],false,"Medium",null,"wm_neufc",("Neuf-Cents",-1,-1)),Area(area+8,"Le Relais",at[8,0],at[8,1],false,"Small",null,"wm_relai",("Le Relais",-1,-1)),Area(area+9,"Poste avance",at[9,0],at[9,1],false,"Small",null,"wm_avant",("Poste avance",-1,-1)),Area(area+10,"Church-City",at[10,0],at[10,1],false,"Small",null,"wm_egli",("Church-City",-1,-1)),Area(area+11,"La Kermesse",at[11,0],at[11,1],false,"Small",null,"wm_kerme",("La Kermesse",-1,-1))});
  Lists("worldmap",new Dictionary<int,string>{{200+10*area,"Grand-rue¦Main Street"},{201+10*area,"Les Rivets¦The Rivets"},{202+10*area,"Abri 47¦Vault 47"},{230+10*area,"La route¦The road"},{231+10*area,"Le Zéro¦The Zero"},{240+10*area,"Le village¦The village"},{241+10*area,"Les Pas-Encore¦The Not-Yets"}});
  // A game saved with an older version of the mod remembers where the towns were: they are put back in their place each time a game is loaded.
  { var sb=new StringBuilder("/* GL_BOULON - Place des villes sur la carte du monde. Script global de sfall. Il surveille aussi les reputations (Fame.cs). */\r\nprocedure start;\r\n"+(Fame.Watch(Index["BOREPUT"]+1)+Fair.Watch(Index["BOKARTE"]+1)).Replace("\n","\r\n")+"procedure start begin\r\n   if (game_loaded) then begin\r\n      set_global_script_repeat(30);\r\n"); for(int i=0;i<12;i++) sb.Append("      wm_area_set_pos("+(area+i)+", "+at[i,0]+", "+at[i,1]+");\r\n"); sb.Append("      // L'abri n'est plus un lieu de la carte du monde : c'est une entree de Dernier Boulon. -66 le cache ; 0 voudrait dire connu mais pas visite, donc un cercle.\r\n      mark_area_known(0, "+(area+1)+", -66);\r\n      set_sfall_global(\"boaccsid\", "+(Index["BOACCUE"]+1)+");\r\n      set_sfall_global(\"bobrosid\", "+(Index["BOBROUE"]+1)+");\r\n      set_sfall_global(\"bopomsid\", "+(Index["BOPOMPE"]+1)+");\r\n      set_sfall_global(\"boprasid\", "+(Index["BOPRADE"]+1)+");\r\n      set_sfall_global(\"boporsid\", "+(Index["BOPORTC"]+1)+");\r\n      set_sfall_global(\"bopuisid\", "+(Index["BOPUIT2"]+1)+");\r\n      set_sfall_global(\"bopuizid\", "+(Index["BOPUIZE"]+1)+");\r\n      set_sfall_global(\"bopalsid\", "+(Index["BOPALAD"]+1)+");\r\n      set_sfall_global(\"boscbsid\", "+(Index["BOSCRIB"]+1)+");\r\n      set_sfall_global(\"boviosid\", "+(Index["BOVIOLE"]+1)+");\r\n      set_sfall_global(\"bololsid\", "+(Index["BOLOLAA"]+1)+");\r\n      set_sfall_global(\"bobeasid\", "+(Index["BOBEAUF"]+1)+");\r\n      set_sfall_global(\"botrasid\", "+(Index["BOTRAP2"]+1)+");\r\n      "+string.Concat(Quests.Late.Union(Quests.Asked).Select(z=>"set_sfall_global(\"" +Quests.Sid(z)+"\", "+(Index[z]+1)+");\r\n      "))+"set_sfall_global(\"bodoosid\", "+(Index["BOPORTB"]+1)+");\r\n      set_sfall_global(\"bocofsid\", "+(Index["BODISQU"]+1)+");\r\n      set_sfall_global(\"borecsid\", "+(Index["BORECAL"]+1)+");\r\n      set_sfall_global(\"boscrsid\", "+(Index["BOSCRIV"]+1)+");\r\n      set_sfall_global(\"bopresid\", "+(Index["BOPRESS"]+1)+");   // lu par la carte de l'abri, pour les parties ou il est deja visite\r\n   end else call bo_fame;\r\n   call bo_poster;\r\nend\r\n"); Compile("GL_BOULON",sb.ToString()); }
  // The panel of the bunker's lift, for mods/elevators.ini (install.sh): the picture of a three-button one, our map and our three floors.
  File.WriteAllText(Paths.Full("work/elevators_boulon.ini"),"["+Panel+"]\r\nImage=4\r\nMainFrm=146\r\nButtonCount=3\r\n"+string.Concat(Enumerable.Range(0,3).Select(e=>"ID"+(e+1)+"="+Gates.Number["BUNKER"]+"\r\nElevation"+(e+1)+"="+e+"\r\nTile"+(e+1)+"="+Quarters.Lift[e]+"\r\n")));
  var world=WorldLocations.Load(Fs); foreach(string p in world.Validate()) Say("world: "+p); foreach(var l in world.Locations.Where(l=>l.AreaNumber>=area)) Say($"area {l.AreaNumber} {l.Name} {l.X},{l.Y} on {l.StartOn} -> {l.Entrances[0].Map}"); Say("maps "+string.Join(",",number));
  var where=new Dictionary<int,string>{{1500+area,"Dernier Boulon¦Last Bolt"},{1501+area,"Abri 47¦Vault 47"},{1502+area,"Bonne-Entente¦Harmony"},{1503+area,"Vis-à-Vis¦Loggerheads"},{1504+area,"Providence¦Providence"},{1505+area,"Le Péage¦The Tollhouse"},{1506+area,"Bunker de la Confrérie¦Brotherhood bunker"},{1507+area,"Neuf-Cents¦Nine Hundred"},{1508+area,"Le Relais¦The Relay"},{1509+area,"Poste avancé¦Forward post"},{1510+area,"Church-City¦Church-City"},{1511+area,"La Kermesse¦The Funfair"},{1590,"La vallée du Boulon¦The Bolt valley"},{1591,"L'abri et la Confrérie¦Vault and Brotherhood"}}; string[][] floors={new[]{"Grand-rue¦Main Street","Cave de l'usine¦Factory cellar","Galeries des rats¦Rat tunnels"},new[]{"Entrée¦Entrance","Quartiers¦Living quarters","Niveau scientifique¦Science level"},new[]{"Le village¦The village"},new[]{"La route¦The road"},new[]{"Le village¦The village"},new[]{"La barrière¦The barrier"},new[]{"Les Rivets¦The Rivets"},new[]{"Le Zéro¦The Zero"},new[]{"Les Pas-Encore¦The Not-Yets"},new[]{"Surface¦Surface","Niveau 1¦Level 1","Niveau 2¦Level 2"},new[]{"La rue¦The street"},new[]{"Le camp¦The camp"},new[]{"Le poste¦The post"},new[]{"Le parvis¦The churchyard"},new[]{"La station¦The station","La galerie¦The gallery"},new[]{"Quartiers¦Quarters","Sécurité¦Security","Laboratoires¦Laboratories"},new[]{"Répétitions¦Rehearsals","Salle de lecture¦Reading room"},new[]{"Le camp¦The camp"}}; for(int i=0;i<files.Length;i++) for(int e=0;e<floors[i].Length;e++) where[200+number[i]*3+e]=floors[i][e];
  Both(en=>{ foreach(var e in DialogueDocument.Read("map.msg",Fs.ReadFile("text/english/game/map.msg")).Entries) if(where.ContainsKey(e.Id)) throw new Exception("map.msg taken "+e.Id+" "+e.Text); }); Lists("map",where);
  Lists("scrname",Names); Disks();
  var qs=new[]{(area,Q.Rats,3,"Débarrasse la cave de l'usine de ses rats, pour Basile."),(area,Q.Leo,3,"Retrouve Léo, le fils de Firmin le marchand."),(area,Q.Gen,3,"Remets en marche la génératrice de l'usine, pour Odile."),(area,Q.Vol,3,"Découvre qui vole des pièces à l'usine."),
   (area,684,3,"Découvre ce que cache la trappe, au fond des galeries, puis dis-le à Basile.¦Find out what's behind the hatch at the far end of the tunnels, then tell Basile."),(area,679,3,"Fais la lumière sur les remèdes de Ferdinand, le caravanier.¦Get to the bottom of the trader Ferdinand's remedies."),(area,691,3,"Trouve le vrai remède contre la toux de Josette.¦Find the real cure for Josette's cough."),(area+6,672,3,"La Confrérie de l'Acier cherche un abri. Décide si elle le trouvera.¦The Brotherhood of Steel is looking for a Vault. Decide whether they'll find it."),
   (area+1,685,10,"Décide du sort du programme Bon Voisin.¦Decide the fate of the Good Neighbor Program."),(area+1,686,4,"Verse la Sérénité-7 dans le puits de Dernier Boulon, pour le docteur Corbin.¦Pour the Serenity-7 into Last Bolt's well, for Doctor Corbin."),(area+1,687,3,"Prends le dossier de Vasseur aux archives, pour Brandt.¦Take Vasseur's file from the archives, for Brandt."),(area+1,688,3,"Aide Iris Delmas à quitter l'abri.¦Help Iris Delmas leave the Vault."),(area+1,689,2,"Apporte trois brochettes d'iguane à Paulin, le cuisinier.¦Bring three iguanas-on-a-stick to Paulin, the cook."),(area+1,690,3,"Retrouve le journal de l'observateur de Bonne-Entente, pour Auguste.¦Find the Harmony observer's log, for Auguste."),(area+1,662,3,"Découvre pourquoi Iris Delmas refuse de quitter l'abri.¦Find out why Iris Delmas refuses to leave the Vault."),(area+1,663,2,"Réunis les rapports des quatre sites, pour Auguste.¦Gather the reports from all four sites, for Auguste."),
   (area,661,2,"Aide Iris à dire la vérité à Firmin.¦Help Iris tell Firmin the truth."),(area+3,666,3,"Découvre qui écrit les lettres anonymes de Vis-à-Vis.¦Find out who writes the anonymous letters in Loggerheads."),(area+4,668,3,"Trouve un remède pour les malades de Providence.¦Find a cure for the sick of Providence."),(area+4,669,3,"Découvre d'où vient la Manne de Providence, et décide où elle ira.¦Find out where Providence's Manna comes from, and decide where it will go."),(area+5,665,4,"Règle les trois mois de salaire en retard des Imprévus.¦Settle the Contingencies' three months of back pay."),
   (area,654,3,"Découvre où passent les morts d'Anselme, le fossoyeur.¦Find out where the gravedigger Anselme's bodies keep going."),(area,653,3,"Les voisins veulent chasser Blaise, une goule. Va lui parler.¦The neighbors want to be rid of Blaise, a ghoul. Go talk to him."),(area+3,652,5,"Fais payer aux deux côtés la séparation de Zoé et de Zéphyrin.¦Get both sides to pay for Zoé and Zéphyrin's breakup."),(area+3,651,2,"Fais sortir les deux prisonniers de Malor, l'esclavagiste.¦Free the two prisoners held by Malor, the slaver."),(area+4,650,2,"Découvre pourquoi la Réserve n'ouvre jamais.¦Find out why the storehouse never opens."),(area+4,649,2,"Aide Dame Charité : son pauvre est trop propre.¦Help Sister Charity: her poor man is too clean."),(area+5,648,2,"Aide Colin à réussir sa première attaque.¦Help Colin pull off his first robbery."),(area+6,645,3,"Retrouve la relique 213, un grille-pain.¦Find Relic 213, a toaster."),(area+6,644,3,"Trouve une recrue pour la Confrérie de l'Acier.¦Find the Brotherhood of Steel a recruit."),(area+7,643,4,"Porte la pétition de la vallée aux goules de Neuf-Cents.¦Deliver the valley's petition to the ghouls of Nine Hundred."),(area+7,642,3,"Dis à Firmin qui a réparé la pompe de Dernier Boulon.¦Tell Firmin who fixed Last Bolt's pump."),(area+7,641,3,"Découvre si la dame au chapeau vert s'est souvenue du numéro 44.¦Find out whether the lady in the green hat remembered number 44."),(area+7,640,2,"Soixante goules ont payé leur place à l'Abri 47, en 2077. Trouve-leur quarante-trois lits.¦Sixty ghouls paid for a spot in Vault 47, back in 2077. Find them forty-three beds."),(area+5,639,2,"Au Péage, un homme attaché a déjà eu trois rappels. Décide s'il aura le quatrième.¦At the Tollhouse, a man tied to a post has already had three reminders. Decide whether he gets a fourth."),(area+6,638,2,"Un frère du bunker a pris un coup de soleil au plasma. Fais-le soigner.¦A brother in the bunker has a plasma sunburn. Get him treated."),(area+3,634,3,"A Vis-à-Vis, trois frères ont trois bottes, et une veuve a la quatrième.¦In Loggerheads, three brothers have three boots, and a widow has the fourth."),(area,635,2,"Aux Rivets, Clovis attend sous une tente qu'un lit se libère.¦In the Rivets, Clovis is waiting in a tent for a bunk to come free."),(area+7,636,3,"A Neuf-Cents, Hector et Hermine veulent divorcer après cent soixante-quatre ans. Il leur faut un tampon.¦In Nine Hundred, Hector and Hermine want a divorce after a hundred and sixty-four years. They need a stamp."),(area+1,637,2,"Départage les docteurs Edmée et Octave, au niveau scientifique de l'abri.¦Settle the dispute between Doctors Edmée and Octave, on the science level of the Vault."),
   // the stories kept in sfall's globals: Dsl.Follow copies each into a free variable of the game
   (area+6,495,2,"Au Tribut, il manque une brahmine. Trouve-la, remplace-la, ou fais-la disparaître du registre.¦Tribute is one brahmin short. Find it, replace it, or make it vanish from the ledger."),(area+6,694,3,"Les Coupe-Route bloquent les caravanes du Tribut. Le Relais est loin, au sud-est.¦The Roadcutters are holding up Tribute's caravans. The Relay is far to the southeast."),(area+3,514,2,"Au Zéro, on est sept, et jeudi ils viendront avec des cordes. Aide Gédéon à compter.¦There are seven people at the Zero, and on Thursday they're coming with ropes. Help Gédéon count."),(area,515,2,"Aux Rivets, Rosalie vend l'eau un dollar le seau. La pompe de la rue est en panne.¦In the Rivets, Rosalie sells water at a dollar a bucket. The street pump is broken."),
   (area+4,727,2,"Le maire de Providence a perdu un bouton, la veille du vote.¦Providence's mayor has lost a button, the day before the vote."),(area+4,297,2,"Aux Pas-Encore, le numéro 3 de la file est mort. Debout.¦In the Not-Yets, number 3 in the line is dead. On his feet."),(area+10,695,2,"A Church-City, ils prient une cabine bleue. Découvre ce qu'il y a dedans.¦In Church-City they pray to a blue box. Find out what's inside."),
   (area+10,374,3,"Vasseur veut faire de Church-City son site 7. Décide qui parlera dans la Cabine.¦Vasseur wants to make Church-City her Site 7. Decide who gets to speak in the Box."),
   (area+6,375,3,"Le bunker se déchire entre les Portes et les Fenêtres. Fais-toi accepter, puis choisis.¦The bunker is torn between the Doors and the Windows. Win a place there, then choose."),
   (area+6,376,4,"Le bunker n'ouvre qu'à ceux qui rapportent le disque de l'épreuve. Il est à Bonne-Entente. En principe.¦The bunker only opens to those who bring back the disk of the trial. It is in Harmony. In theory."),
   (area+1,93,3,"L'abri attend un inspecteur de Vault-Tec depuis 2077. Fais l'inspection, pour Auguste.¦The Vault has been waiting for a Vault-Tec inspector since 2077. Carry out the inspection, for Auguste."),(area+1,96,5,"Odilon a compté quarante-trois articles dans le règlement. Vasseur aimerait qu'il s'arrête de compter.¦Odilon counted forty-three articles in the regulations. Vasseur would like him to stop counting."),(area+1,98,2,"L'abri n'a plus de peinture grise. Trouve à Bruno de quoi peindre, ou de quoi ne plus peindre.¦The Vault is out of gray paint. Find Bruno something to paint with, or a way to stop painting."),
   (area+6,171,4,"Trois frères de la Confrérie sont descendus sous Bonne-Entente. Ca sentait la menthe.¦Three Brotherhood brothers went down under Harmony. It smelled of mint."),(area+6,239,3,"La relique 214 pose des questions. Elle attend des élèves depuis le 24 octobre 2077.¦Relic 214 asks questions. It has been waiting for pupils since October 24, 2077."),
   (area+4,378,4,"Deviens quelqu'un, à Providence. Ca commence par une quête.¦Become somebody in Providence. It starts with a collection."),(area+4,94,4,"Des gens très polis ont écrit qu'ils viendraient piller Providence. Prépare sa défense, avec le maire.¦Some very polite people wrote that they were coming to raid Providence. Prepare its defense, with the mayor."),(area+4,95,3,"A Providence, une caisse est arrivée ouverte. Trouve qui a pris le sucre, avant qu'on trouve quelqu'un d'autre.¦In Providence, a crate arrived open. Find out who took the sugar, before they find somebody else."),
   (area+1,90,2,"Le siège a répondu. Il y a un quatrième bouton dans l'ascenseur de l'abri.¦Headquarters has answered. There is a fourth button in the Vault's lift."),(area+8,97,3,"Carmin veut une troisième colonne : l'itinéraire du caravanier Théobald.¦Carmin wants a third column: the route of Théobald the caravaneer."),(area+6,91,3,"Au Relais, on garde Rémi, le fils de Théobald. Six cents dollars, quatre jours.¦At the Relay they're holding Rémi, Théobald's son. Six hundred dollars, four days."),(area+11,446,3,"La Kermesse tue pour rire. Réunis les quatre quarts de son affiche : la carte est au dos.¦The Funfair kills for laughs. Put together the four quarters of its poster: the map is on the back."),(area+5,351,2,"Au Péage, Sidonie ne dort plus : il manque trois signatures dans son registre.¦At the Tollhouse, Sidonie no longer sleeps: three signatures are missing from her register."),(area+1,447,2,"Sous l'Abri 47, un robot d'archives attend sa relève depuis 2151.¦Under Vault 47, an archive robot has been waiting to be relieved since 2151."),(area+10,372,2,"A Church-City, Blandine attend le Docteur, les chaussures aux pieds. Elle ne suivra que quelqu'un de très savant.¦In Church-City, Blandine is waiting for the Doctor with her shoes on. She will only follow somebody very learned.")}; int id=3300; var qt=new Dictionary<int,string>(); var ql=new List<string>{"","# Dernier Boulon"}; 
  // The first page of the Pip-Boy has room for 20 places: the game and the Restoration Project take 17. From the 23rd on the engine writes beyond the screen, then beyond its own memory, and crashes
  // when the Pip-Boy closes (Fabien). So three headings only, and the village in front of each quest; inside a heading, sfall turns the pages.
  var village=new (int at,string fr,string en)[]{(0,"",""),(3,"Vis-à-Vis","Loggerheads"),(4,"Providence","Providence"),(5,"Le Péage","The Tollhouse"),(7,"Neuf-Cents","Nine Hundred"),(8,"Le Relais","The Relay"),(10,"Church-City","Church-City"),(11,"La Kermesse","The Funfair"),(1,"Abri 47","Vault 47"),(6,"Bunker","Bunker")};
  foreach(var q in qs.Select((q,k)=>(q,k)).OrderBy(z=>Array.FindIndex(village,v=>v.at==z.q.Item1-area)).ThenBy(z=>z.k).Select(z=>z.q)){ var v=village.First(z=>z.at==q.Item1-area); var said=Two(q.Item4); bool named(string text,string name)=>Regex.IsMatch(text,"^(Au|Aux|A|At|In|L'abri|The Vault) ")||text.Contains(name.Replace("Le ","").Replace("La ","").Replace("The ",""),StringComparison.OrdinalIgnoreCase);
   qt[id]=v.at==0?q.Item4:(named(said.fr,v.fr)?said.fr:v.fr+" - "+said.fr)+"¦"+(named(said.en,v.en)?said.en:v.en+" - "+said.en); ql.Add($"{(v.at==0?1500+area:v.at is 1 or 6?1591:1590)}, {id}, {q.Item2}, 1, {q.Item3}"); id++; }
  Both(en=>{ if(DialogueDocument.Read("quests.msg",Fs.ReadFile("text/english/game/quests.msg")).Entries.Any(e=>qt.ContainsKey(e.Id))) throw new Exception("quest texts taken"); }); var book=QuestBook.Load(Fs); if(book.Quests.Any(q=>qs.Any(z=>z.Item2==q.Gvar))) throw new Exception("quest numbers taken"); Lists("quests",qt); GameList.Append(Fs,QuestBook.ListPath,ql); book=QuestBook.Load(Fs); { int places=L1.GetString(Fs.ReadFile("data/quests.txt")).Split('\n').Select(l=>l.Split(',')[0].Trim()).Where(z=>int.TryParse(z,out _)).Distinct().Count(); Say("lieux dans le Pip-Boy "+places+" sur 20"); if(places>20) throw new Exception("Pip-Boy: "+places+" lieux, 20 au plus"); } foreach(string p in book.Validate(GameNames.Load(Fs))) if(qt.Values.Any(q=>p.Contains(Two(q).fr.Substring(0,12)))) Say("quest: "+p);
  // ---- checks and the maps themselves
  Fresh(); File.Delete("work/acces.txt");
  foreach(var w in new[]{t}.Concat(three).Concat(four).Append(camp).Append(post).Append(church).Append(fair)){ w.Snug(); w.OpenWays(); } be.Snug();
  Save(m,"boulon2","Dernier Boulon",new[]{"MVAR_RATS_CAVE","MVAR_RATS_GALERIES","MVAR_GENERATRICE","MVAR_CAISSE_TROUVEE","MVAR_NINO","MVAR_LEO","MVAR_VILLE_HOSTILE","MVAR_CONFRERIE_HOSTILE"}); Save(vault.M,"abri47","Abri 47",new[]{"MVAR_PROTOCOLE_9","MVAR_MAIN_DETECTEE","MVAR_PARI","MVAR_PART_DU_CHEVAL","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_ABRI_HOSTILE","MVAR_CONFRERIE_HOSTILE","MVAR_ARMOIRE","MVAR_MOT_DE_PASSE","MVAR_PANNE","MVAR_VASSEUR_ECARTEE"}); Save(be.M,"bonent","Bonne-Entente",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_CLOTURE","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_CONFRERIE_HOSTILE"});
  for(int i=0;i<3;i++) Save(three[i].M,files[3+i].Replace(".MAP","").ToLowerInvariant(),titles[3+i],new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_CONFRERIE_HOSTILE"});
  for(int i=0;i<5;i++) Save(four[i].M,files[6+i].Replace(".MAP","").ToLowerInvariant(),titles[6+i],new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_ESCLAVAGISTE_HOSTILE","MVAR_HOSTILE","MVAR_CONFRERIE_HOSTILE"});
  Save(camp.M,"relais","Le Relais",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); Grid.Shot(camp.M,0,"shots/q7.png",1900,1200,H(98,102),0.75f,false,10); Save(post.M,"avant","Poste avance",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); Grid.Shot(post.M,0,"shots/q8.png",1900,1200,H(98,102),0.75f,false,10); Save(fair.M,"kermes2","La Kermesse",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_FANFARE","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_ARENE"}); Grid.Shot(fair.M,0,"shots/ke.png",1900,1200,H(98,106),0.75f,false,10); Save(deep.M,"fond1","Sous l'abri",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); for(int e=0;e<3;e++) Grid.Shot(deep.M,e,"shots/fo"+e+".png",1900,1200,H(100,98),0.75f,false,50); { var copy=Quarters.Deep2(); copy.M.ScriptIndex=Index["FOND2"]+1; CopyFolk(copy); Save(copy.M,"fond2","La copie",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); for(int e=0;e<2;e++) Grid.Shot(copy.M,e,"shots/fo"+(3+e)+".png",1900,1200,H(100,98),0.75f,false,50); } Save(under.M,"station","Station 61",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); Grid.Shot(under.M,0,"shots/st0.png",1900,1200,H(100,98),0.75f,false,50); Grid.Shot(under.M,1,"shots/st1.png",1900,1200,H(100,98),0.75f,false,50); Save(church.M,"eglise","Church-City",new[]{"MVAR_LIBRE_0","MVAR_LIBRE_1","MVAR_LIBRE_2","MVAR_LIBRE_3","MVAR_LIBRE_4","MVAR_LIBRE_5","MVAR_HOSTILE","MVAR_LIBRE_7"}); Grid.Shot(church.M,0,"shots/q9.png",1900,1200,H(98,102),0.75f,false,10);
  Gates.Arrivals(built);
  foreach(string b in Directory.GetFiles(dir,"*.bak*",SearchOption.AllDirectories)) File.Delete(b);
  if(Untold.Count>0){ File.WriteAllLines("work/untold.txt",Untold); Say("NO ENGLISH for "+Untold.Count+" texts"); }
  Grid.Shot(four[4].M,0,"shots/q6.png",1900,1200,H(98,102),0.75f,false,10); for(int i=0;i<4;i++) Grid.Shot(four[i].M,0,"shots/q"+i+".png",1900,1200,H(98,102),0.75f,false,10); for(int e=1;e<3;e++) Grid.Shot(four[3].M,e,"shots/q"+(3+e)+".png",1900,1200,H(100,98),0.75f,false,10); T.Shot(m,0,"shots/z0.png",1520,900,H(98,102),0.6f); T.Shot(four[0].M,0,"shots/z1.png",1520,900,H(98,102),0.6f); T.Shot(three[0].M,0,"shots/z2.png",1520,900,H(98,102),0.6f); T.Shot(four[1].M,0,"shots/z3.png",1520,900,H(98,102),0.6f); T.Shot(three[1].M,0,"shots/z4.png",1520,900,H(98,102),0.6f); T.Shot(four[2].M,0,"shots/z5.png",1520,900,H(98,102),0.6f);
  for(int i=0;i<3;i++) Grid.Shot(three[i].M,0,"shots/n"+i+".png",1900,1200,H(98,102),0.75f,false,10); VaultBuild.Shots(vault); Grid.Shot(be.M,0,"shots/be.png",1900,1200,H(98,102),0.75f,false,10); Grid.Shot(m,0,"shots/final0.png",1900,1200,H(99,95),0.75f,false,10); Grid.Shot(m,2,"shots/final2.png",1300,850,H(103,85),0.62f,false,10);
 }
 static readonly Dictionary<string,FalloutMap> built=new Dictionary<string,FalloutMap>();
 static void Save(FalloutMap m,string name,string title,string[] vars){ Gates.Apply(m,name); Retouch.Apply(m,name); Stage.Apply(m,name); StepOut(m,name,name=="station"); LineUp(m,name); Settle.Check(name,m); Courage.Apply(m,name); Ghosts(m,name); Trades(m,name); Fair.Check(name.ToUpperInvariant(),m); built[name.ToUpperInvariant()]=m; if(Wells.TryGetValue(name.ToUpperInvariant(),out var well)){ var w=m.Objects[0].FirstOrDefault(o=>o.Pid==(2<<24|well.pid)&&o.Tile==BuildingGeometry.Tile(well.x,well.y)); if(w==null) Say("!!! puits absent "+name); else if(w.ScriptIndex<0) m.AttachObjectScript(w,Index[name.ToUpperInvariant()=="ZERO"?"BOPUIZE":"BOPUIT2"]); if(name.ToUpperInvariant()=="ZERO") foreach(var o in m.Objects[0].Where(o=>o.Tile==BuildingGeometry.Tile(WellDoor.x,WellDoor.y)&&(o.Pid==(2<<24|67)||o.Pid==(2<<24|344))).ToList()) m.RemoveObject(o); } Loot.Fill(m,name); CheckUsable(m,name); DoorsSeen(m,name); Buried(m,name,75,false); var edges=MapEdgeFile.CreateDefault(m); var issues=MapValidator.Validate(m,CompatibilityOptions.Sfall|CompatibilityOptions.HiResPatch,Db,edges); Say("== "+title); foreach(var i in issues.GroupBy(i=>i.Severity+" "+i.Category+" "+i.Message).Take(40)) Say(i.Key+(i.Count()>1?" x"+i.Count():"")); Reach(m); Gates.Check(m,name); if(vars.Length!=m.GlobalVars.Count) throw new Exception("map vars "+name);
  byte[] data=FalloutMapIO.WriteBytes(m,Db.SubtypeOf); GameList.Write(Fs,"maps/"+name+".map",data,false,false); GameList.Write(Fs,"maps/"+name+".edg",Edges(MapEdgeFile.Write(edges,m)),false,false);
  GameList.Write(Fs,"maps/"+name+".gam",L1.GetBytes("// Variables de la carte "+title+"\r\n\r\nMAP_GLOBAL_VARS:\r\n\r\n"+string.Concat(vars.Select((v,i)=>v.PadRight(28)+":="+m.GlobalVars[i]+";    //      ("+i+")\r\n"))),false,false);
  var back=FalloutMapIO.ReadBytes(File.ReadAllBytes(Path.Combine(ModWork.FolderOf(T.Root,Mod),"maps/"+name+".map")),Db.SubtypeOf); Say(name+" "+data.Length+" bytes, objects "+string.Join("/",back.Objects.Select(o=>o.Count))+", scripts "+back.Scripts.Sum(s=>s.Count)); }
 static void Reach(FalloutMap m){ var r=MapReach.Check(m,Db); Say($"reach: start blocked {r.StartBlocked}, walk {r.Walkable}, exits {r.ExitsReached}/{r.Exits}, critters cut off {r.CrittersCutOff}: "+string.Join(" ",r.CutOff.Select(o=>Town.Art(o)+"@"+BuildingGeometry.Hx(o.Tile)+","+BuildingGeometry.Hy(o.Tile)))); }
 static void Under(Town t,int c1,int g){ var m=t.M;
  // the cellar: a stone room for the stock, and one the rats have taken
  t.E=1; foreach(var o in m.Objects[1].Where(o=>BuildingTemplate.IsDoor(Db,o.Pid)).ToList()) m.RemoveObject(o);
  t.S(2319,101,93); t.S(569,105,93,0); t.S(399,92,92); t.S(398,93,92); t.S(396,92,94); t.S(5,105,95); t.S(222,98,93); t.S(220,105,107); t.S(223,92,106); t.S(275,105,105); t.S(401,94,107);
  t.S(276,119,93); t.S(221,117,92); t.S(274,110,92); t.S(273,113,93); t.S(2068,119,100); t.S(222,110,107); t.S(397,109,93); t.S(551,120,107); t.S(83,112,103,0,false); t.S(84,118,103,0,false); t.S(278,111,102,0,false); t.S(279,117,106,0,false);
  var box=t.Put(0,197,119,96); t.Item(box,229,1); t.Item(box,79,3); t.Item(box,127,1); var crate=t.Put(0,180,94,105); t.Item(crate,124,3); t.Item(crate,126,2); var crate2=t.Put(0,180,111,94); t.Item(crate2,98,1); t.Item(crate2,41,17);
  foreach(var (x,y) in new[]{(96,94),(102,104),(113,96),(116,104)}) t.S(141,x,y,0,false);
  // the galleries
  t.E=2; t.S(82,124,70,0,false); t.S(85,128,96,0,false); t.S(83,82,82,0,false); t.S(86,76,104,0,false); t.S(84,134,88,0,false); t.S(278,90,78,0,false); t.S(280,120,68,0,false); t.S(279,78,98,0,false); t.S(278,132,98,0,false);
  int at=Near(m,2,g,133,103); var bag=t.Put(0,46,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at)); t.Item(bag,40,2); t.Item(bag,45,3); t.Item(bag,41,62); t.Item(bag,79,2); t.S(82,BuildingGeometry.Hx(at)-1,BuildingGeometry.Hy(at),0,false);
  at=Near(m,2,g,121,62); var nest=t.Put(0,107,BuildingGeometry.Hx(at),BuildingGeometry.Hy(at)); t.Item(nest,41,38); t.Item(nest,325,1); t.Item(nest,8,1); t.Item(nest,29,1);
  foreach(var (x,y) in new[]{(100,97),(84,80),(74,106),(120,66),(134,92)}) t.S(141,x,y,0,false);
  foreach(var o in new[]{box,crate,crate2}) o.Elevation=1; t.E=0; }
}
