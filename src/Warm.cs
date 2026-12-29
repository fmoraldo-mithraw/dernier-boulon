using System; using System.IO; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// What a very good name does (Fabien): from 50 on, the people of a place hail the player from afar and say it when spoken to (chaleur.txt); and the villages saved at the end of Vault 47-B know who saved them.
/// All the lines are in one message file of their own (BOCHALE), so that a crowd or a talker only needs its number.
static class Warm{
 public const string Script="BOCHALE"; public const int From=50;
 static List<(string code,string text)> all; static List<(string code,string text)> All{ get{ if(all==null){ all=new(); foreach(string raw in File.ReadAllLines(Paths.Full("chaleur.txt"))){ if(raw.StartsWith("#")||raw.Trim().Length==0) continue; var p=raw.Split('|').Select(x=>x.Trim()).ToArray(); if(p.Length!=3) throw new Exception("chaleur : "+raw); all.Add((p[0],p[1]+"¦"+p[2])); }
   foreach(var p in Fame.All) if(!all.Any(z=>z.code==p.Code)) throw new Exception("chaleur : rien pour "+p.Code); } return all; } }
 public static string[] Texts()=>All.Select(z=>z.text).ToArray();
 static string Sid=>"get_sfall_global_int(\""+Quests.Sid(Script)+"\")"; static string Rep(string c)=>"get_sfall_global_int(\"borep"+c.ToLowerInvariant()+"_\")"; static string V(string n)=>Dsl.Sg(n);
 static string Line(string code){ int a=All.FindIndex(z=>z.code==code),b=All.FindLastIndex(z=>z.code==code); return "message_str("+Sid+", random("+(100+a)+", "+(100+b)+"))"; }
 /// Under Protocol 9 the Vault no longer greets anybody.
 static string Loved(string c)=>"("+Rep(c)+" >= "+From+") and ("+Sid+" > 0) and (combat_is_initialized == 0)"+(c=="AB"?" and (global_var(685) != 14)":"");
 /// In Fame.Guard, for everybody of a place: a word from afar, once a visit, not all of them and not all at the same time; and for a crowd, two times out of three when one speaks to them.
 public static string Hail(string name,string c,string ssl){ bool crowd=!ssl.Contains("start_gdialog")&&!ssl.Contains("gSay_Start");
  if(crowd) ssl=Fame.Into(ssl,"talk_p_proc","   if ("+Loved(c)+" and (random(1, 3) > 1)) then begin\n      float_msg(self_obj, "+Line(c)+", 0);\n      return;\n   end\n",false);
  ssl=Fame.Into(ssl,"critter_p_proc","   if ((bo_warm == 0) and (elevation(self_obj) == elevation(dude_obj)) and (tile_distance_objs(self_obj, dude_obj) < 9)) then begin\n      if ("+Loved(c)+" and (game_time > get_sfall_global_int(\"bochaudt\"))) then begin\n         if (obj_can_see_obj(self_obj, dude_obj)) then begin\n            bo_warm := 1;\n            if (random(1, 4) > 1) then begin\n               set_sfall_global(\"bochaudt\", game_time + 35);\n               float_msg(self_obj, "+Line(c)+", 0);\n            end\n         end\n      end\n   end\n",true);
  int i=ssl.IndexOf("procedure talk_p_proc begin\n"),j=ssl.IndexOf("procedure critter_p_proc begin\n"); return ssl.Insert(Math.Min(i,j),"variable bo_warm := 0;\n"); }
 // ---- the four villages of Protocol 9, once it is over (&FINALE 1 the microphone, 2 one given up for the others, 3 "How are you?", 5 the chair left to the Vault; 4, "Carry on", saves nobody)
 static readonly (string dead,string[] codes,string[] maps)[] Four={ ("MORTDB",new[]{"DB","RI"},new[]{"M_DB","M_RI"}), ("MORTBE",new[]{"BE"},new[]{"M_BE"}), ("MORTVV",new[]{"PA","IM","ZE"},new[]{"M_VV","M_ZE"}), ("MORTPR",new[]{"PR","NY"},new[]{"M_PR","M_PA"}) };
 static readonly Dictionary<string,string> Arrival=new(){ ["M_DB"]="BOULON2>",["M_RI"]="RIVETS>",["M_BE"]="BONENT>",["M_VV"]="VISAVIS>",["M_ZE"]="ZERO>",["M_PR"]="PROVID>",["M_PA"]="PASENC>" };
 /// In gl_boulon: the great leap in their opinion, once, also in a game where the end was already played; whoever was banished is forgiven. Then a sentence at the first return to each place.
 public static string Watch(){ string saved="(("+V("FINALE")+" >= 1) and ("+V("FINALE")+" != 4))"; var sb=new StringBuilder("procedure bo_saved begin\n   if (not "+saved+") then return;\n   if (get_sfall_global_int(\"bosauves\") == 0) then begin\n      set_sfall_global(\"bosauves\", 1);\n");
  foreach(var f in Four){ sb.Append("      if ("+V(f.dead)+" != 1) then begin\n"); foreach(string c in f.codes){ string k=c.ToLowerInvariant(),r="\"borep"+k+"_\""; sb.Append("         set_sfall_global(\"boban"+k+"_\", 0);\n         if (get_sfall_global_int("+r+") < 0) then set_sfall_global("+r+", 0);\n         set_sfall_global("+r+", get_sfall_global_int("+r+") + 60);\n"); } sb.Append("      end\n"); }
  sb.Append("      return;\n   end\n"); int bit=1;
  foreach(var f in Four) foreach(string m in f.maps){ int at=100+All.FindIndex(z=>z.code==Arrival[m]); sb.Append("   if ((cur_map_index == "+Dsl.Numbers[m]+") and ("+V(f.dead)+" != 1) and ((get_sfall_global_int(\"bosauvus\") bwand "+bit+") == 0)) then begin\n      set_sfall_global(\"bosauvus\", get_sfall_global_int(\"bosauvus\") + "+bit+");\n      display_msg(message_str("+Sid+", "+at+"));\n   end\n"); bit*=2; }
  return sb+"end\n"; }
}
