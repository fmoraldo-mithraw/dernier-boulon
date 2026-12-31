using System; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// What comes of the choices of La Soif a few days later, in the streets of Junktown (Fabien, "1 2 3 4 6" of the 31st of December). The days and the messages are in Echo.cs; here, the people it brings, and what one reads on them.
/// Each is on his own tile, and that tile says who he is. Nobody comes by chance into a disaster: the message tells it at the gate, and it is there to be seen.
static class Aftermath{
 public const string Script="BOSUITE";
 public static readonly (string key,string map,int x,int y,int rot,string art,int how)[] Folk={ // how: 0 on his feet, 1 dead, 2 lying down, alive
  ("ECPIKE","DEPOT2",134,116,4,"nmbrlp",0), ("ECCRAN","DEPOT1",97,111,2,"nmbsnp",0), ("ECDOLL","DEPOT2",106,79,2,"nmoldd",1), ("ECRHUM","DEPOT1",89,79,2,"nmvalt",2), ("ECRHUM","DEPOT1",92,80,2,"nfvalt",2), ("ECRHUM","DEPOT1",85,78,2,"nmvalt",2) };
 static int H(int x,int y)=>BuildingGeometry.Tile(x,y); static string Sid=>"get_sfall_global_int(\""+Quests.Sid(Script)+"\")";
 /// In Echo: they come.
 public static string Come(string key)=>string.Concat(Folk.Where(f=>f.key==key).Select(f=>"         call bo_come("+Sid+", "+(1<<24|(f.art[1]=='f'?66:65))+", "+H(f.x,f.y)+", 0, 247, "+Make.ArtNumber(f.art)+(f.art is "nmvalt" or "nfvalt"?" bwor "+(Suits.Pose<<12):"")+");\n         if (bo_one != 0) then "+(f.how==1?"kill_critter(bo_one, 48)":"anim(bo_one, 1000, "+f.rot+")")+";\n"));
 public static readonly string[] Texts={
  "Harlan Pike, à la place de Samuel Ott. Il lit le règlement des eaux, et il suit les lignes avec le doigt.¦Harlan Pike, in Samuel Ott's place. He's reading the water regulations, following the lines with his finger.",
  "Page quarante. La vanne jaune : un quart de tour. Un quart, pas un demi.¦Page forty. The yellow valve: a quarter turn. A quarter, not a half.",
  "Il a laissé des notes dans les marges. Pour celui qui viendrait après. Il écrivait bien.¦He left notes in the margins. For whoever came after him. He had good handwriting.",
  "Un homme en costume clair, avec une liste. Il sourit à ceux qui regardent par terre.¦A man in a light suit, with a list. He smiles at the people who are looking at the ground.",
  "Monsieur Crane rachète les ardoises d'eau. Il paie comptant, et il ne demande pas de noms. Il les a déjà.¦Mr. Crane is buying up water tabs. He pays cash, and he doesn't ask for names. He already has them.",
  "Vous ? Vous ne devez rien. Monsieur Crane m'a dit que c'était plutôt lui.¦You? You don't owe anything. Mr. Crane told me it was more the other way around.",
  "Un vieil homme, couché à côté du seau. Il a la main fermée. Dedans, il y a quatre-vingt-quatorze cents.¦An old man, lying next to the bucket. His hand is closed. In it there are ninety-four cents.",
  "Il ne répond pas.¦He doesn't answer.",
  "Quelqu'un de l'Abri 48, couché à l'ombre de l'hôpital. Il a le nez rouge, trois couvertures, et un grand sourire.¦Somebody from Vault 48, lying in the shade of the hospital, with a red nose, three blankets and a big smile.",
  "C'est un rhume. Un vrai ! La docteure dit que chez nous, personne n'en avait eu depuis 2077.¦It's a cold. A real one! The doctor says nobody back home had had one since 2077.",
  "Ne vous approchez pas trop. Enfin, si. Il paraît que vous, vous ne risquez rien.¦Don't come too close. Well, do. They say you people aren't in any danger."};
 static string Which(string v,int man,int suit,int old,int blue)=>"   "+v+" := "+blue+";\n   if (tile_num(self_obj) == "+H(134,116)+") then "+v+" := "+man+";\n   else if (tile_num(self_obj) == "+H(97,111)+") then "+v+" := "+suit+";\n   else if (tile_num(self_obj) == "+H(106,79)+") then "+v+" := "+old+";\n";
 public static string Ssl()=>"\nprocedure start;\nprocedure talk_p_proc;\nprocedure description_p_proc;\nprocedure map_enter_p_proc;\nprocedure critter_p_proc;\nvariable bo_down := 0;\n\nprocedure start begin\nend\n\nprocedure talk_p_proc begin\n   variable n;\n   script_overrides;\n"+Which("n",101,104,107,109)+"   if (n != 107) then n := n + random(0, 1);\n   float_msg(self_obj, message_str(NAME, n), 0);\nend\n\nprocedure description_p_proc begin\n   variable n;\n   script_overrides;\n"+Which("n",100,103,106,108)+"   display_msg(message_str(NAME, n));\nend\n\n"
  +"// those of the Vault lie in the shade; the man of Crane's leaves with his master, and Pike goes home if somebody takes over\nprocedure critter_p_proc begin\n   if ((bo_down == 0) and (combat_is_initialized == 0) and (("+string.Join(") or (",Folk.Where(f=>f.how==2).Select(f=>"tile_num(self_obj) == "+H(f.x,f.y)))+"))) then begin\n      bo_down := 1;\n      anim(self_obj, 20, 0);\n   end\nend\n\nprocedure map_enter_p_proc begin\n   bo_down := 0;\n   if ((tile_num(self_obj) == "+H(97,111)+") and (("+Dsl.Sg("CARRBA")+" == 3) or ("+Dsl.Sg("EVADES")+" >= 1))) then set_obj_visibility(self_obj, 1);\nend\n";
}
