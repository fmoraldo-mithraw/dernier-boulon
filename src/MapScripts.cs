using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using System.Text.RegularExpressions; using OFFalloutEditor;
/// The scripts of the maps.
public static partial class Make {
 /// While a saved game is being read, the engine refuses to make any object (create_object_sid gives 0), and it runs map_enter all the same. What is added to a map once was marked as done without being there; and whoever used the 0 crashed the game
 /// (the new ways out of Junktown, on a game saved in Junktown). So nothing is added then: it waits until one really comes in.
 public static string Arriving(string s)=>s.Trim().Length==0?s:"   if (metarule(22, 0) == 0) then begin\n"+s+"   end\n";
 static void MapScript(string name,string about,int locals,string body,params string[] texts){ body=Depths.Hush(name,body.Replace("\r","")); int echo=100+texts.Length+(name=="PEAGE"?1:0); int mute=echo+Echo.Texts(name=="BOULON"?"BOULON2":name).Length; if(name=="PEAGE") texts=texts.Append("Il n'y a plus personne debout contre le poteau. Le formulaire est resté par terre, avec trois trous dedans, et quelqu'un a déjà coché la case \"Traité\".¦Nobody is standing at the post anymore. The form is still lying on the ground with three holes in it, and somebody has already checked the box marked \"Processed.\"").ToArray(); texts=texts.Concat(Echo.Texts(name=="BOULON"?"BOULON2":name)).Concat(Depths.SilentText(name)).ToArray(); int settle=100+texts.Length; texts=texts.Concat(Settle.Texts(name)).ToArray(); int fair=100+texts.Length; { string own=name=="BOULON"?"BOULON2":name; texts=texts.Concat(Fair.Texts(own)).ToArray(); } int trial=100+texts.Length; texts=texts.Concat(Trials.Texts(name)).ToArray(); if(name=="BUNKER"){ int up=body.IndexOf("procedure map_enter_p_proc begin\n"); if(up<0) throw new Exception("bunker map script"); body=body.Insert(up,Armed); } { int up=body.IndexOf("procedure map_enter_p_proc begin\n"); if(up>=0) body=body.Insert(up,Fair.Procs+Fair.RazeProcs(name)+Siege.Procs(name)+(name is "BUNKER" or "ABRI47"?Courage.Procs:"")+Echo.Procs+(Trials.Has(name)?Trials.Procs:"")+(name=="PROVID"?Quests.Procs(name).Substring(Quests.Come.Length+Quests.Tough.Length):"")); if(Trials.Has(name)){ const string upt="procedure map_update_p_proc begin\n"; if(!body.Contains(upt)) throw new Exception("map_update "+name); body=body.Replace(upt,upt+Trials.Update(name,trial)); } if(name=="BUNKER"){ const string ups="procedure map_update_p_proc begin\n"; if(!body.Contains(ups)) throw new Exception("map_update "+name); body=body.Replace(ups,ups+Siege.Update(name)); } if(Quests.Update(name).Length>0){ const string upd="procedure map_update_p_proc begin\n"; if(!body.Contains(upd)) throw new Exception("map_update "+name); body=body.Replace(upd,upd+Quests.Update(name)); } } if(body.Contains("procedure map_enter_p_proc begin\n")) body=body.Replace("procedure map_enter_p_proc begin\n","procedure map_enter_p_proc begin\n"+Dsl.FollowAll()+Arriving(Echo.Enter(name=="BOULON"?"BOULON2":name,echo))+Fame.Enter(name)+Usable("   ",name)+Arriving(Quests.Enter(name)+Sheriff.Enter(name)+Gates.Enter(name))+Depths.SilentEnter(name,mute)+Arriving(Fair.Enter(name=="BOULON"?"BOULON2":name,fair))+Courage.Arms(name)+Fair.RazeEnter(name)+Arriving(Trials.Enter(name,trial)+Siege.Enter(name))+(name=="PASENC"?InLine():"")+(name=="STATION"?Trays():"")+CabinDoors(name)+Arriving(Settle.Enter(name).Replace("{SETTLE}",settle.ToString())+Posted(name=="BOULON"?"BOULON2":name))+(name=="PEAGE"?Rope():"")+Drink(name)+(name=="PEAGE"?Dawn(echo-1):name=="RIVETS"?Arriving(Street()+Lady("bololafa","bololsid",LolaAt)):name=="NEUFCENT"?Arriving(Regular()+Lady("boviolfa","boviosid",VioletteAt,Ghoul.Name))+"   // the picture of the ghoul changed its place in the list (src/Ghoul.cs): a town already visited keeps the old number\n   if (map_first_run == 0) then begin\n      variable gha; variable ghn := 0;\n      gha := list_as_array(0);\n      while (ghn < len_array(gha)) do begin\n         if ((obj_art_fid(get_array(gha, ghn)) bwand 4095) == "+Ghoul.Before+" and (has_trait(1, get_array(gha, ghn), 6) == 234)) then metarule3(107, get_array(gha, ghn), "+(1<<24|Ghoul.Slot)+", 0);\n         ghn := ghn + 1;\n      end\n   end\n":name=="ZERO"?PenGate("bogatzer",104,124,"get_sfall_global_int(\"boporsid\")"):name=="BUNKER"?(Trial()+PenGate("bogatbun",86,118,"-1")):name=="BONENT"?Arriving(Chest("bocofbon",ChestAt.x,ChestAt.y)+Hatch()):"")+Arriving(Tidy(name))); else Say("NO map_enter in "+name); int me=Register(name,about,locals,null); Compile(name,("/* "+name+" - "+about+". Se compile avec les en-tetes du Restoration Project. */\n#define SCRIPT_REALNAME \""+name.ToLowerInvariant()+"\"\n#include \""+RpuHeaders+"/define.h\"\n#include \""+RpuHeaders+"/updatmap.h\"\n#define NAME ("+(me+1)+")   // ligne dans scripts.lst\n#include \""+RpuHeaders+"/command.h\"\n"+body).Replace("\r","").Replace("\n","\r\n")); var md=DialogueDocument.CreateNew(name+".MSG"); md.Entries.Clear(); for(int i=0;i<texts.Length;i++) md.Entries.Add(new DialogueEntry{Id=100+i,Text=texts[i]}); Text(name,md); }
/// The endings have no voice: without subtitles they are only pictures. Said once, when a story has just ended.
 public const string NoVoice="Les fins de cette histoire n'ont pas de voix. Pour pouvoir les lire à la fin du jeu, active les sous-titres dans les préférences.¦This story's endings have no voices. To read them when the game ends, turn on subtitles in the preferences.";
 public static string Once=>"   if ((global_var(685) >= 10) and (global_var(647) == 0)) then begin\n      set_global_var(647, 1);\n      if (get_ini_setting(\"fallout2.cfg|preferences|subtitles\") == 0) then display_msg(mstr(101));\n   end\n"+World;
 /// The vault no longer sends anything, and the errands of the dead are over: said at the door of every map.
 /// The men with the rope: they come to the Zero two days after Gedeon has made his count, and leave when they are talked, cut or bitten out of it.
 static string NoRope=>"(("+Dsl.Sg("COMPTE")+" < 2) or ("+Dsl.Sg("CORDES")+" == 2) or ("+Dsl.Sg("CORDES")+" == 4) or (((game_time / 864000) - "+Dsl.Sg("JEUDI")+") < 2))";
 static string Ropes(string destroy)=>Acts(4,NoRope,null,destroy,"   if ("+NoRope+") then call bo_state;\n");
 /// Errands for an Overseer who can no longer hear the answer: the loudspeaker of the Box, the auditor. They are closed on entering any map, so that no quest waits for a dead woman.
 static string Orphans(){ string p="global_var(685)",a=Dsl.Sg("ARTICL"),b=Dsl.Sg("SEPT"),gone="("+p+" == 11 or "+p+" == 14 or "+p+" == 15 or "+p+" == 16 or "+p+" == 19 or global_var(672) == 3 or global_var(672) == 8)",empty="("+p+" == 14 or "+p+" == 19 or global_var(672) == 3 or global_var(672) == 8)"; string Set(string k,string from,string to)=>"      if ("+from+") then begin\n         set_sfall_global(\""+Dsl.Key(k)+"\", "+to+");\n"+Dsl.Follow(k)+"      end\n";
  return "   if "+gone+" then begin\n"+Set("ARTICL",a+" == 2","6")+Set("ARTICL",a+" == 4","7")+Set("SEPT",b+" == 1 or "+b+" == 2","5")+"   end\n   if "+empty+" then begin\n"+Set("ARTICL",a+" == 1","8")+"   end\n   if (("+p+" == 12) and ("+b+" == 1 or "+b+" == 2)) then begin\n"+Set("SEPT","1","5")+"   end\n"; }
 static string World=>Orphans()+"   if ((global_var(685) == 12) or (global_var(685) == 14) or (global_var(685) == 15) or (global_var(685) == 16) or (global_var(685) == 19)) then begin\n      if ((global_var(669) >= 1) and (global_var(669) < 5)) then begin\n         set_global_var(669, 5);\n         set_global_var(657, game_time / 864000);\n      end\n   end\n   if ((global_var(685) == 14) or (global_var(672) == 3) or (global_var(672) == 8)) then begin\n      if (global_var(686) == 2) then set_global_var(686, 4);\n      if (global_var(687) == 1) then set_global_var(687, 4);\n      if (global_var(689) == 1) then set_global_var(689, 2);\n      if ((global_var(640) == 2) or (global_var(640) == 3) or (global_var(640) == 5)) then set_global_var(640, 6);\n   end\n   if ((global_var(685) == 14) or (global_var(685) == 19)) then begin\n      if ((global_var(690) == 1) or (global_var(690) == 2)) then set_global_var(690, 4);\n      if ((global_var(662) == 1) or (global_var(662) == 2)) then set_global_var(662, 5);\n      if ((global_var(688) == 1) or (global_var(688) == 2)) then set_global_var(688, 4);\n      if (global_var(663) == 1) then set_global_var(663, 5);\n   end\n   if ((global_var(685) == 14) or (global_var(685) == 15) or (global_var(685) == 19)) then begin\n      if (((global_var(668) == 1) or (global_var(668) == 2)) and ((global_var(691) < 2) or (global_var(691) == 4))) then set_global_var(668, 6);\n      if (global_var(691) == 1) then set_global_var(691, 4);\n   end\n";
 static void MapScripts(){
  MapScript("ABRI47","Carte de l'Abri 47",0,@"
procedure start;
procedure map_enter_p_proc;
procedure map_update_p_proc;
procedure day_light;
procedure welcome;
procedure bo_suits;

procedure start begin
end

"+Suits.Mend(69,74)+@"// Une partie ou l'abri est deja visite garde ses anciens gardes : celui qui est le plus pres de la grande porte recoit le script d'accueil (sfall).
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
   // la grande porte d'une partie deja commencee prend son numero
   if (tile_contains_pid_obj("+H(103,97)+@", 0, 33554605) != 0) then art_change_fid_num(tile_contains_pid_obj("+H(103,97)+@", 0, 33554605), "+(2<<24|Drawn.Door)+@");
   if (map_first_run) then display_msg(mstr(100));
   if (global_var(684) < 2) then set_global_var(684, 2);
   call welcome;
   call bo_suits;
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
}
