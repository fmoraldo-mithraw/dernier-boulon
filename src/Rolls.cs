using System; using System.Linq; using System.Text.RegularExpressions;
/// A check that fails says which skill was tried, and the lowest value that had a chance (Fabien): in the message window, and in short at the head of the answer when it happened in a conversation, where that window is hidden.
/// Every roll of our scripts goes through here (Make.Compile), dialogues, locks and traps alike.
static class Rolls{
 public const string Tomorrow="Tu pourras réessayer demain.¦You can try again tomorrow.";
 /// Added at the very end of the texts of BOREPUT.
 public static readonly string[] Texts={"Raté. Compétence testée :¦Failed. Skill tested:","Raté. Caractéristique testée :¦Failed. Attribute tested:",". Minimum pour avoir une chance :¦. Minimum to stand a chance:",". Tu es à¦. You're at",", soit¦, which makes a","% de chances.¦% chance.","[Raté :¦[Failed:",", minimum¦, minimum"};
 static int first=>100+Fame.Texts().Length-Texts.Length;
 static string T(int k)=>"message_str("+Echo.Sid("BOREPUT")+", "+(first+k)+")";
 public static string Script(string name,string ssl){
  bool skill=ssl.Contains("roll_vs_skill(dude_obj, "), stat=ssl.Contains("do_check(dude_obj, "); if(!skill&&!stat) return ssl; ssl=ssl.Replace("\r","");
  ssl=ssl.Replace("roll_vs_skill(dude_obj, ","bo_roll(").Replace("do_check(dude_obj, ","bo_test(");
  bool talks=Regex.IsMatch(ssl,@"gsay_reply\(NAME, ",RegexOptions.IgnoreCase); ssl=Regex.Replace(ssl,@"gsay_reply\(NAME, (\d+)\);","call bo_reply($1);",RegexOptions.IgnoreCase); ssl=Regex.Replace(ssl,@"^( *)(gsay_start;)","$1bo_miss := \"\";\n$1$2",RegexOptions.IgnoreCase|RegexOptions.Multiline);
  string help="variable bo_miss := \"\";\nvariable bo_court := \"\";\n";
  if(skill) help+="procedure bo_roll(variable skill, variable bonus) begin\n   variable r; variable v; variable c;\n   bo_miss := \"\";\n   r := roll_vs_skill(dude_obj, skill, bonus);\n   if (not is_success(r)) then begin\n      v := has_skill(dude_obj, skill);\n      c := v + bonus;\n      if (c > 95) then c := 95;\n      bo_miss := "+T(0)+" + \" \" + message_str_game(15, 100 + skill);\n      if (bonus < 0) then bo_miss := bo_miss + "+T(2)+" + \" \" + (1 - bonus) + \"%\";\n      bo_miss := bo_miss + "+T(3)+" + \" \" + v + \"%\";\n      if (c > 0) then bo_miss := bo_miss + "+T(4)+" + \" \" + c + "+T(5)+";\n      else bo_miss := bo_miss + \".\";\n      display_msg(bo_miss);\n      bo_court := "+T(6)+" + \" \" + message_str_game(15, 100 + skill);\n      if (bonus < 0) then bo_court := bo_court + "+T(7)+" + \" \" + (1 - bonus) + \"%\";\n   end\n   return r;\nend\n";
  if(stat) help+="procedure bo_test(variable stat, variable bonus) begin\n   variable r; variable v; variable c;\n   bo_miss := \"\";\n   r := do_check(dude_obj, stat, bonus);\n   if (not is_success(r)) then begin\n      v := get_critter_stat(dude_obj, stat);\n      c := (v + bonus) * 10;\n      bo_miss := "+T(1)+" + \" \" + message_str_game(17, 100 + stat);\n      if (bonus < 0) then bo_miss := bo_miss + "+T(2)+" + \" \" + (1 - bonus);\n      bo_miss := bo_miss + "+T(3)+" + \" \" + v;\n      if (c > 0) then bo_miss := bo_miss + "+T(4)+" + \" \" + c + "+T(5)+";\n      else bo_miss := bo_miss + \".\";\n      display_msg(bo_miss);\n      bo_court := "+T(6)+" + \" \" + message_str_game(17, 100 + stat);\n      if (bonus < 0) then bo_court := bo_court + "+T(7)+" + \" \" + (1 - bonus);\n   end\n   return r;\nend\n";
  if(talks) help+="procedure bo_reply(variable line) begin\n   if (bo_miss != \"\") then begin\n      gsay_reply(NAME, bo_court + \"] \" + message_str(NAME, line));\n      bo_miss := \"\";\n   end else gsay_reply(NAME, line);\nend\n";
  int i=ssl.StartsWith("procedure ")?0:ssl.IndexOf("\nprocedure ")+1; ssl=ssl.Insert(i,help);
  if(Regex.IsMatch(ssl.Remove(i,help.Length),@"roll_vs_skill\(|do_check\(")) Make.Say("!!! jet non expliqué : "+name); return ssl.Replace("\n","\r\n"); }
}
