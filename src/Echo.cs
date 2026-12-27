using System; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// What the player did comes back days later, somewhere else, without a word of warning. Each echo has one shared value: 0 nothing yet, more than 1 the day it falls due,
/// 1 it has happened (what the dialogues and the crowds read: &ECNINO=1). The day is set at the first map entered after the deed; the thing itself waits for the player on its own map.
static class Echo{
 static string G(string n)=>"global_var("+Dsl.G[n]+")";
 public static string Runs=>"("+G("PROG")+" < 12 or "+G("PROG")+" == 13 or "+G("PROG")+" == 17 or "+G("PROG")+" == 18)";
 static int Sid(string s)=>Make.SidOf(s);
 /// key, what starts it, days, the map where it shows, what the player reads there, what happens there.
 static List<(string key,string when,int days,string map,string fr,string en,Func<string> scene)> All=>new(){
  ("ECNINO",G("JOS")+" == 3 and "+Runs,7,"BOULON2","Josette ne tousse plus. Quelqu'un tousse, pourtant, tout près de chez elle, à la même heure et sur le même rythme.","Josette isn't coughing anymore. Somebody is, though, right by her house, at the same time of day and to the same beat.",()=>""),
  ("ECODET",G("CAGE")+" >= 2 and "+Dsl.Sg("CORDES")+" != 4",6,"ZERO","La cage de Malor n'est plus vide. Il y a un homme dedans, et une dame devant, assise sur une chaise.","Malor's cage isn't empty anymore. There's a man inside, and a lady in front of it, sitting on a chair.",
    ()=>"         call bo_echo_who("+Sid("BOODETT")+", 1, 2);\n         if (get_sfall_global_int(\"bobeasid\") > 0) then begin\n            bo_one := create_object_sid("+(1<<24|65)+", "+BuildingGeometry.Tile(105,119)+", 0, get_sfall_global_int(\"bobeasid\"));\n            if (bo_one != 0) then critter_add_trait(bo_one, 1, 6, 234);\n         end\n"),
  ("ECCORD",G("TROI")+" == 6",3,"PEAGE","Il y a de nouveau quelqu'un au poteau. Ce n'est pas Fulbert. Le formulaire porte la mention \"Remplacement\", et il a déjà été appliqué.","There is somebody at the post again. It isn't Fulbert. The form is marked \"Replacement,\" and it has already been carried out.",
    ()=>"         bo_one := create_object_sid("+(1<<24|65)+", "+BuildingGeometry.Tile(80,109)+", 0, -1);\n         if (bo_one != 0) then kill_critter(bo_one, 48);\n"),
  ("ECCOUV","("+G("FILA")+" == 3 or "+G("FILA")+" == 5) and "+Dsl.Sg("COUBRU")+" != 1",7,"PASENC","La file s'est reformée, plus courte. Elle va maintenant de la Réserve jusqu'au cimetière, et ceux du devant sont couchés. Ils ont tous une couverture neuve.","The line has formed again, shorter. It now runs from the storehouse to the graveyard, and the ones at the front are lying down. They all have a new blanket.",
    ()=>"         call bo_echo_who("+Sid("BOPASE")+", 3, 0);\n"),
  ("ECCABI",Dsl.Sg("CABINE")+" == 3",5,"EGLISE","Il manque du monde devant la Cabine. La porte est fermée de l'intérieur. Par terre, il y a six paires de chaussures bien rangées, et six serviettes de moins sur la corde à linge.","There are people missing in front of the Box. The door is locked from the inside. On the ground there are six pairs of shoes in a neat row, and six fewer towels on the clothesline.",
    ()=>"         call bo_echo_who("+Sid("BOZELOT")+", 6, 1);\n"),
  ("ECPOMP",Dsl.Sg("SEAU")+" == 2 and "+Runs,8,"RIVETS","L'eau de la pompe fume un peu, le matin. Un chien est couché à côté, la gueule dans la flaque, et il ne lève pas la tête.","The water from the pump steams a little in the morning. A dog is lying next to it with its muzzle in the puddle, and it doesn't lift its head.",
    ()=>"         bo_one := create_object_sid("+(1<<24|9)+", "+BuildingGeometry.Tile(113,130)+", 0, -1);\n         if (bo_one != 0) then kill_critter(bo_one, 48);\n"),
  ("ECNAVE",Dsl.Sg("NAVETS")+" == 1 and "+Dsl.Sg("RELAIS")+" != 6 and "+Dsl.Sg("RELAIS")+" != 7 and "+Dsl.Sg("RELAIS")+" < 10",9,"BUNKER","Au Tribut, il y a deux personnes de moins qu'à ta dernière visite. Au bord du chemin, on a jeté dix geckos décousus, et des navets.","In Tribute there are two fewer people than on your last visit. By the path somebody has dumped ten geckos with their seams cut open, and some turnips.",
    ()=>"         call bo_echo_who("+Sid("BOTRIBU")+", 2, 1);\n"),
  ("ECCOLI",G("APPR")+" == 3 and "+Dsl.Sg("RELAIS")+" != 6 and "+Dsl.Sg("RELAIS")+" != 7 and "+Dsl.Sg("RELAIS")+" < 10",12,"BUNKER","Une armure neuve attend devant la porte du bunker, posée debout, vide. L'étiquette dit : \"Initié Colin. Retour au magasin.\"","A new suit of armor is waiting by the bunker door, standing up, empty. The tag says: \"Initiate Colin. Return to stores.\"",
    ()=>"         call bo_echo_who("+Sid("BOCOLI2")+", 1, 1);\n") };
 public static string[] Texts(string map)=>All.Where(e=>e.map==map+".MAP"||e.map==map).Select(e=>e.fr+"¦"+e.en).ToArray();
 /// At every map: the days. On its own map: the thing itself. "first" is the number of its first text in the map script.
 public static string Enter(string map,int first){ var sb=new StringBuilder(); int line=first; foreach(var e in All){ string v=Dsl.Sg(e.key),set="set_sfall_global(\""+Dsl.Key(e.key)+"\", ";
   sb.Append("   if (("+v+" == 0) and ("+e.when+")) then "+set+"(game_time / 864000) + "+(e.days+1)+");\n");
   if(e.map!=map) continue;
   sb.Append("   if (("+v+" > 1) and ((game_time / 864000) >= "+v+") and ("+e.when+")) then begin\n         "+set+"1);\n         display_msg(mstr("+line+++"));\n"+e.scene()+"   end\n"); } return sb.ToString(); }
 /// how: 0 dead where they stand, 1 gone, 2 moved out of the cage, in front of it.
 public static string Procs=>"variable bo_one;\nprocedure bo_echo_who(variable sid, variable many, variable how) begin\n   variable all; variable n; variable o; variable done;\n   all := list_as_array(0); n := 0; done := 0;\n   while (n < len_array(all)) do begin\n      o := get_array(all, n);\n      if ((done < many) and (get_script(o) == sid) and ((critter_state(o) bwand 1) == 0)) then begin\n         done := done + 1;\n         if (how == 0) then kill_critter(o, 48 + (done % 2));\n         else if (how == 1) then destroy_object(o);\n         else critter_attempt_placement(o, "+BuildingGeometry.Tile(104,127)+", 0);\n      end\n      n := n + 1;\n   end\nend\n";
}
