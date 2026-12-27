using System; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// What our companions wear shows on them (Fabien), as the mod npc_armor does for those of the game, with the same kinds of armor (mods/npcarmor.ini) but without touching its files.
/// The robobrain wears nothing: the game has no such drawing.
static class Wear{
 static readonly (string art,int[] pids)[] kinds={ ("hfmaxx",new[]{74,265}), ("hflthr",new[]{1,379}), ("hfmetl",new[]{2,240,380}), ("hfcmbt",new[]{17,239,381}), ("hapowr",new[]{3,232}), ("hanpwr",new[]{348,349}), ("harobe",new[]{113,524}) };
 /// Their own clothes, and what they can hold in them: 1 knife, 2 club, 3 sledge, 4 spear, 5 pistol, 6 submachine gun, 7 rifle, 8 big gun, 9 minigun, 10 rocket launcher.
 static readonly Dictionary<string,(string art,int[] hands)> own=new(StringComparer.OrdinalIgnoreCase){ ["BOIRIS"]=("nfvalt",new[]{0,1,5}), ["BOSIDON"]=("hflthr",null), ["BOBLAND"]=("nfbrlp",new[]{0,5,7}) };
 public static string Script(string name,string ssl){ if(!own.TryGetValue(name,out var me)) return ssl; ssl=ssl.Replace("\r",""); const string at="procedure critter_p_proc begin\n"; int i=ssl.IndexOf(at); if(i<0) throw new Exception("Wear: "+name);
  int Art(string a)=>Make.ArtNumber(a)&0xfff; var sb=new StringBuilder("// L'armure se voit sur elle (src/Wear.cs).\nprocedure bo_wear begin\n   variable worn; variable pid := 0; variable want := "+Art(me.art)+"; variable now; variable hand;\n   if ((critter_state(self_obj) bwand 1) == 1) then return;\n   worn := critter_inven_obj(self_obj, 0);\n   if (worn != 0) then pid := obj_pid(worn);\n");
  foreach(var k in kinds) sb.Append("   if ("+string.Join(" or ",k.pids.Select(p=>"pid == "+p))+") then want := "+Art(k.art)+";\n");
  sb.Append("   now := obj_art_fid(self_obj);\n   if ((now bwand 4095) == want) then return;\n   hand := (now / 4096) bwand 15;\n");
  if(me.hands!=null) sb.Append("   if ((want == "+Art(me.art)+") and not ("+string.Join(" or ",me.hands.Select(h=>"hand == "+h))+")) then begin   // no such drawing in her own clothes\n      metarule(43, self_obj);\n   end\n");
  sb.Append("   metarule3(107, self_obj, 16777216 + want, 0);   // the weapon in hand stays\nend\n\n"); return ssl.Insert(i+at.Length,"   call bo_wear;\n").Insert(i,sb.ToString()); }
}
