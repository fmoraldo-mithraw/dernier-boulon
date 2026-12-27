using System; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// When Moïse takes in the ghouls (GVAR 640 = 7), they really move (Fabien): a dozen of them live in Harmony, and half of Nine Hundred is empty. In a game already begun too: all by script.
static class Settle{
 const string Moved="(global_var(640) == 7)";
 /// Where each stands in Harmony, and what he looks at: in the houses, before Moïse's coffee, on the street, among the graves. Art: 0 thin ghoul, 1 the other.
 static readonly (int x,int y,int rot,int art)[] places={(68,89,2,0),(72,90,5,1),(84,97,5,0),(87,97,5,1),(90,97,5,0),(93,89,4,1),(107,90,3,0),(111,92,2,1),(122,91,3,0),(99,99,2,1),(96,121,5,0),(76,101,1,1)};
 public const int FortyX=93, FortyY=98;
 public static readonly string[] Lines={
  "Il y a des noms sur ma porte. J'ai ajouté le mien en dessous, en plus petit, pour ne pas déranger.¦There are names on my door. I added mine underneath, smaller, so as not to be in the way.",
  "Moïse nous compte tous les matins. Hier, j'étais aux cabinets, et il a pleuré jusqu'à ce que je revienne.¦Moïse counts us every morning. Yesterday I was in the outhouse, and he cried until I came back.",
  "Un lit, avec des draps propres ! Je me suis couché dessus, pas dedans. On verra le mois prochain.¦A bed, with clean sheets! I lay down on it, not in it. We'll see about next month.",
  "La petite tombe, au fond, c'est moi qui m'en occupe. Personne ne me l'a demandé.¦The little grave at the back, I'm the one who looks after it. Nobody asked me to.",
  "J'ai gardé mon reçu de Vault-Tec. Moïse dit que je peux le jeter, maintenant. Je vais attendre encore un peu.¦I kept my Vault-Tec receipt. Moïse says I can throw it away now. I'm going to wait a little longer.",
  "A neuf heures, ça chante sous le plancher. On chante avec eux. Comme on ne connaît pas les paroles, on dit nos anciennes adresses.¦At nine o'clock there's singing under the floor. We sing along. We don't know the words, so we say our old addresses."};
 static string Flag(string f)=>"get_sfall_global_int(\""+f+"\")";
 /// The Protocol 9 kills the Vault, not the village: the first version counted it the other way round (Fabien). Put right once in the games where it was done.
 /// Protocol 9 used to cost a hundred points in Last Bolt for the dead of the Vault: given back once, wherever one is (gl_boulon), with the open doors that went with them.
 public static string Repair()=>"   if ((global_var(685) == 14) and ("+Dsl.Sg("NEUFOK")+" == 0)) then begin\n      set_sfall_global(\""+Dsl.Key("NEUFOK")+"\", 1);\n      set_sfall_global(\"borepdb_\", get_sfall_global_int(\"borepdb_\") + 100);\n      if (get_sfall_global_int(\"borepdb_\") > -20) then set_sfall_global(\"bobandb_\", 0);   // the town had shut its doors for those hundred points\n      set_sfall_global(\"borepab_\", get_sfall_global_int(\"borepab_\") - 90);\n      set_sfall_global(\"bolasab_\", get_sfall_global_int(\"borepab_\"));   // unsaid: there is nobody left up there to think anything\n   end\n";
 public static string Enter(string map){ var sb=new StringBuilder(); 
  if(map=="BONENT"){ int ghoul=Make.ArtNumber("naghul"), other=Make.ArtNumber("navgul"); sb.Append("   if ("+Moved+" and ("+Flag("bogoulin")+" == 0) and ("+Echo.Sid("BOGOULE")+" > 0)) then begin\n      set_sfall_global(\"bogoulin\", 1);\n"); foreach(var p in places) sb.Append("      call bo_come("+Echo.Sid("BOGOULE")+", "+(1<<24|(p.art==0?159:179))+", "+BuildingGeometry.Tile(p.x,p.y)+", 0, 234, "+(p.art==0?ghoul:other)+");\n      if (bo_one != 0) then anim(bo_one, 1000, "+p.rot+");\n");
   sb.Append("      call bo_come("+Echo.Sid("BOTICKE")+", "+(1<<24|258)+", "+BuildingGeometry.Tile(FortyX,FortyY)+", 0, 234, "+ghoul+");\n      if (bo_one != 0) then anim(bo_one, 1000, 5);\n      display_msg(mstr({SETTLE}));\n   end\n"); }
  if(map=="NEUFCENT") sb.Append("   if ("+Moved+" and ("+Flag("bogoulou")+" == 0)) then begin\n      variable all; variable n; variable o; variable odd := 0;\n      set_sfall_global(\"bogoulou\", 1);\n      all := list_as_array(0); n := 0;\n      while (n < len_array(all)) do begin\n         o := get_array(all, n);\n         if (get_script(o) == "+Echo.Sid("BOTICKE")+") then destroy_object(o);\n         else if (get_script(o) == "+Echo.Sid("BONEUF")+") then begin\n            odd := 1 - odd;\n            if (odd == 1) then destroy_object(o);\n         end\n         n := n + 1;\n      end\n   end\n");
  return sb.ToString(); }
 public static string[] Texts(string map)=>map=="BONENT"?new[]{"Il y a de la lumière aux fenêtres, du linge sur les clôtures, et une file devant le café. Bonne-Entente est de nouveau habitée. On a ajouté des noms sur les portes, sous les anciens, sans rien effacer.¦There are lights in the windows, washing on the fences, and a line outside the coffee house. Harmony is lived in again. Names have been added to the doors, under the old ones, and nothing has been rubbed out."}:new string[0];
 /// The places are free, and there is a way to them.
 public static void Check(string name,FalloutMap m){ if(name.ToUpperInvariant()!="BONENT") return; var bad=CaveCheck.Blocked(m,0,T.Db); foreach(var p in places.Select(p=>(p.x,p.y)).Append((FortyX,FortyY))) if(bad.Contains(BuildingGeometry.Tile(p.Item1,p.Item2))) Console.WriteLine("!!! goule de Bonne-Entente : case prise "+p.Item1+","+p.Item2); }
}
