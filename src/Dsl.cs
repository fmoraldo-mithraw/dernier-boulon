using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text.RegularExpressions; using OFFalloutEditor;
/// Reads the bilingual dialogue files of content/. Texts stay together as "fr¦en" until they are written.
public class Talker { public D D; public string Kind="", Shown="", Look=""; }
public static class Dsl {
 public static readonly Dictionary<string,int> G=new Dictionary<string,int>{ ["RATS"]=680,["LEO"]=681,["PORTE"]=684,["PROG"]=685,["DOSE"]=686,["DOSSIER"]=687,["IRIS"]=688,["CUISINE"]=689,["LOG"]=690,["JOS"]=691,["FERDI"]=679,["EAU"]=677,["DIT"]=676,["ETHIQUE"]=675,["IRISP"]=674,["PAYE"]=673,["BOS"]=672,["LETTRES"]=666,["VIS"]=667,["LAZ"]=668,["MANNE"]=669,["PRUD"]=665,["RAID"]=664,["BILAN"]=663,["FICHE"]=662,["AVEU"]=661,["CONH"]=660,["CONA"]=659,["HLOG"]=671,["HDOS"]=670,["PLAN"]=658,["MANNEJ"]=657,["RAIDJ"]=656,["ONCE"]=655,["IGUA"]=654,["GOUL"]=653,["SEPA"]=652,["CAGE"]=651,["FILA"]=650,["SAVO"]=649,["APPR"]=648,["SUBT"]=647,["BUNK"]=646,["GPAI"]=645,["RECR"]=644,["PETI"]=643,["POMP"]=642,["BILL"]=641,["BOTTE"]=634,["LISTE"]=635,["DIVORCE"]=636,["LABO"]=637,["LITS"]=640,["TROI"]=639,["SOLE"]=638 };
 public static readonly Dictionary<string,int> Items=new Dictionary<string,int>(), Numbers=new Dictionary<string,int>();
 public static string Both(string s){ int i=s.IndexOf(" | "); if(i<0) throw new Exception("no English: "+s); return s.Substring(0,i).Trim()+"¦"+s.Substring(i+3).Trim(); }
 static string Var(string s)=>Regex.Replace(s,@"\$(M_[A-Z][0-9]|[A-Z_]+)",m=>G.TryGetValue(m.Groups[1].Value,out int n)?n.ToString():Numbers.TryGetValue(m.Groups[1].Value,out n)?n.ToString():throw new Exception("no variable "+m.Value)).Replace("%","%"); static string Shared(string s)=>Regex.Replace(s,@"&([A-Z]+)",m=>Sg(m.Groups[1].Value)); static string Pids(string s)=>Regex.Replace(s,@"%([A-Z]+)",m=>Items[m.Groups[1].Value].ToString());
 public static string When(string s)=>Shared(Regex.Replace(s,@"\$([A-Z]+)",m=>"global_var("+G[m.Groups[1].Value]+")"));
 static int Pid(string s)=>s[0]=='%'?Items[s.Substring(1)]:int.Parse(s);
 static CondOp Op(string s)=>s==">="?CondOp.AtLeast:s=="<="?CondOp.AtMost:s=="="?CondOp.Equal:s=="!="?CondOp.NotEqual:s=="<"?CondOp.LessThan:CondOp.MoreThan;
 class Parts { public List<DialogueCondition> If=new List<DialogueCondition>(); public List<DialogueAction> Do=new List<DialogueAction>(); public int Iq=int.MinValue; public object[] All=>If.Cast<object>().Concat(Do).ToArray(); }
 /// A story slot beyond the game's global variables: a global of sfall, saved with the game, as many as one likes. Its key is eight letters, "bo" and the first six of the name, so the first six letters of a name tell it apart.
 public static string Key(string name)=>("bo"+name.ToLowerInvariant()+"______").Substring(0,8);
 public static string Sg(string name)=>"get_sfall_global_int(\""+Key(name)+"\")";
 public static DialogueAction Rep(string code,int n)=>Run(Fame.Change(code,n));
 static DialogueAction Run(string code)=>new DialogueAction{Kind=ActionKind.RunScript,Text=code};
 static DialogueCondition Fresh(string bit)=>new DialogueCondition{Kind=CondKind.Script,Text="((global_var("+G["ONCE"]+") bwand "+(1<<int.Parse(bit))+") == 0)"}; static DialogueAction Mark(string bit)=>Run("set_global_var("+G["ONCE"]+", global_var("+G["ONCE"]+") bwor "+(1<<int.Parse(bit))+");");
 static Parts Read(string body,bool tests){
  var p=new Parts(); foreach(string raw in body.Split(';')){ string w=raw.Trim(); if(w.Length==0) continue; Match m; string[] a=w.Split(' ');
   if(w=="met"){ if(tests) p.If.Add(C.Met(true)); else p.Do.Add(A.Met()); }
   else if(w=="room"||w=="room=0") p.If.Add(new DialogueCondition{Kind=CondKind.RoomForFollower,Op=w=="room"?CondOp.NotEqual:CondOp.Equal,Value=0});
   else if(a[0]=="iq") p.Iq=int.Parse(a[1]);
   else if(a[0]=="area"&&a[1][0]=='$') p.Do.Add(new DialogueAction{Kind=ActionKind.MarkArea,Ref=Numbers[a[1].Substring(1)],Value=1});
   else if(a[0]=="area") p.If.Add(new DialogueCondition{Kind=CondKind.InTown,Ref=int.Parse(a[1]),Op=CondOp.Equal,Value=1});
   else if(w.StartsWith("x(")) p.If.Add(new DialogueCondition{Kind=CondKind.Script,Text=Pids(Shared(Var(w.Substring(1))))});
   else if((m=Regex.Match(w,@"^x\$([A-Z]+):=today$")).Success) p.Do.Add(new DialogueAction{Kind=ActionKind.SetGlobal,Ref=G[m.Groups[1].Value],Script="(game_time / 864000)"});
   // What pays only once: one bit of GVAR 655 for each. once 3 100 = 100 experience, the first time; fresh 3 = not done yet; mark 3 = done.
   else if(a[0]=="once"){ var x=A.Xp(int.Parse(a[2])); x.When.Add(Fresh(a[1])); p.Do.Add(x); p.Do.Add(Mark(a[1])); }
   else if(a[0]=="fresh") p.If.Add(Fresh(a[1])); else if(a[0]=="mark") p.Do.Add(Mark(a[1]));
   // Is any of the ambush still standing? Read once, when somebody asks: deaths that never reached destroy_p_proc (caravan, turrets) do not block the reward.
   else if(w=="embuscade") p.Do.Add(Run("variable all; variable n; variable o; variable left;\n   if ((get_sfall_global_int(\""+Key("EMBUS")+"\") >= 1) and (get_sfall_global_int(\""+Key("EMBUS")+"\") < 4)) then begin\n      left := 0; n := 0; all := list_as_array(0);\n      while (n < len_array(all)) do begin\n         o := all[n]; n := n + 1;\n         if ((has_trait(1, o, 6) == 237) and ((critter_state(o) bwand 1) == 0)) then left := left + 1;\n      end\n      if (left == 0) then set_sfall_global(\""+Key("EMBUS")+"\", 4);\n   end"));
   else if(w=="vanish1") p.Do.Add(Run("add_timer_event(self_obj, 1, 52);"));
   else if(a[0]=="xp") p.Do.Add(A.Xp(int.Parse(a[1]))); else if(a[0]=="caps") p.Do.Add(A.Caps(int.Parse(a[1]))); else if(a[0]=="karma") p.Do.Add(A.Karma(int.Parse(a[1])));
   // The Funfair: a poster handed over from one bag to the other; somebody of a crowd dies as they do it there; a fuse; a wound given to the one who speaks.
   else if(w=="desarme") p.Do.Add(Run("if (critter_inven_obj(self_obj, 1) != 0) then metarule(43, self_obj);"));   // the weapon goes back into the bag, where it can be taken in the trade window (Fabien)
   else if(w=="cede") p.Do.Add(Run("variable it;\n   it := obj_carrying_pid_obj(self_obj, "+Items["AFFICHE"]+");\n   if (it != 0) then begin\n      rm_obj_from_inven(self_obj, it);\n      add_obj_to_inven(dude_obj, it);\n   end"));
   else if(w=="sans_quart") p.If.Add(new DialogueCondition{Kind=CondKind.Script,Text="(obj_is_carrying_obj_pid(self_obj, "+Items["AFFICHE"]+") == 0)"});
   else if(a[0]=="tue") p.Do.Add(Run("variable all; variable n; variable left;\n   all := list_as_array(0); n := 0; left := "+a[2]+";\n   while (n < len_array(all)) do begin\n      if ((left > 0) and (get_script(get_array(all, n)) == get_sfall_global_int(\""+Quests.Sid(a[1])+"\")) and ((critter_state(get_array(all, n)) bwand 1) == 0)) then begin\n         kill_critter(get_array(all, n), 48 + (left % 2));\n         left := left - 1;\n      end\n      n := n + 1;\n   end"));
   else if(a[0]=="meche") p.Do.Add(Run("add_timer_event(self_obj, "+a[1]+", 90);")); else if(a[0]=="blesse") p.Do.Add(Run("critter_dmg(self_obj, "+a[1]+", 0);"));
   else if(a[0]=="etage") p.Do.Add(Run("add_timer_event(self_obj, 1, "+(70+int.Parse(a[1]))+");")); else if(w=="fond") p.Do.Add(Run("add_timer_event(self_obj, 1, 55);")); else if(w=="vannes") p.Do.Add(Run(Depths.Valves()));
   else if(a[0]=="hurt") p.Do.Add(Run("if (get_critter_stat(dude_obj, 35) > ("+a[1]+" + (get_critter_stat(dude_obj, 7) / 10))) then critter_dmg(dude_obj, "+a[1]+" + (get_critter_stat(dude_obj, 7) / 10), 0); else if (get_critter_stat(dude_obj, 35) > 1) then critter_dmg(dude_obj, get_critter_stat(dude_obj, 35) - 1, 0);"));   // it costs something, at any level
   else if(w=="acier") p.Do.Add(Run(Make.Uncovered())); else if(w=="aveu") p.Do.Add(Run(Make.Avowal()));   // Vault 48 hears the truth: what one sees of it (Soif.cs)
   else if(w=="coeurneuf") p.Do.Add(Run("variable bo_her;\n   bo_her := party_member_obj("+Items["BLANPID"]+");\n   if (bo_her != 0) then begin\n      if (set_critter_stat(bo_her, 7, 25) == 0) then critter_heal(bo_her, 200);\n   end"));   // the watch: twenty-five more hit points
   else if(a[0]=="bande") p.Do.Add(Run(Trials.Come(a[1])));   // they come while one is still talking (Trials.cs)
   else if(a[0]=="treve") p.Do.Add(Run(Fame.Truce(a[1])));   // whoever has reasons to hate the player does not know them yet
   else if(w=="relance") p.Do.Add(Run("set_sfall_global(\"bochugar\", 0);"));   // Carmin's people come at the next visit of the bunker
   else if(w=="meurt") p.Do.Add(Run("add_timer_event(self_obj, 2, 53);"));
   else if(a[0]=="rep") p.Do.Add(Run(Fame.Change(a[1],int.Parse(a[2]))));
   else if(a[0]=="give") p.Do.Add(A.Give(Pid(a[1]),int.Parse(a[2]))); else if(a[0]=="take") p.Do.Add(A.Take(Pid(a[1]),int.Parse(a[2])));
   else if(a[0]=="msg") p.Do.Add(A.Msg(w.Substring(4).Replace("^","¦")));
   else if(a[0]=="go") p.Do.Add(Run("add_timer_event(self_obj, 1, "+(int.Parse(a[1])+1)+");")); else if(a[0]=="barter"&&a.Length>1) p.Do.Add(A.Barter(int.Parse(a[1]))); else if(w=="barter") p.Do.Add(A.Barter()); else if(w=="hostile") p.Do.Add(A.MVar(M.Hostile,1)); else if(w=="fight") p.Do.Add(new DialogueAction{Kind=ActionKind.Combat});
   else if(w=="solde") p.Do.Add(Run("item_caps_adjust(dude_obj, 0 - (15 * "+Sg("SIDDET")+"));\n   set_sfall_global(\""+Key("SIDDET")+"\", 0);"));   // the days owed to Sidonie
   else if(w=="heal") p.Do.Add(new DialogueAction{Kind=ActionKind.Heal,Value=200}); else if(w=="healher") p.Do.Add(Run("critter_heal(self_obj, 20);"));
   else if(a[0]=="docteur") p.Do.Add(Run(Doctor.Do(a[1])));   // the Doctor and his trials (Doctor.cs)
   else if(a[0]=="recule") p.Do.Add(Run("gfade_out(400);\n   move_to(dude_obj, "+BuildingGeometry.Tile(int.Parse(a[1]),int.Parse(a[2]))+", elevation(dude_obj));\n   gfade_in(400);")); else if(a[0]=="souffle") p.Do.Add(Run(Make.Blast(int.Parse(a[1]))));   // sent back from where one is not wanted; a charge that buries a whole team (Watch.cs)
   else if(a[0]=="voyage") p.Do.Add(Run(Works.Travel(a[1],int.Parse(a[2]),int.Parse(a[3]),int.Parse(a[4])))); else if(a[0]=="eau") p.Do.Add(Run(Make.Water(int.Parse(a[1])))); else if(w is "nuit" or "soir" or "matin" or "veillee") p.Do.Add(Run("variable bo_h := 0;\n   gfade_out(800);\n   game_time_advance(18000);\n   while ((bo_h < 48) and ((game_time_hour < "+(w switch{"nuit"=>430,"soir"=>1830,"matin"=>730,_=>2200})+") or (game_time_hour >= "+(w switch{"nuit"=>530,"soir"=>1930,"matin"=>830,_=>2300})+"))) do begin\n      game_time_advance(18000);\n      bo_h := bo_h + 1;\n   end\n   gfade_in(800);"));   // the water of Dépôtville changes under the player's eyes; a night at the hotel
   else if(w=="fade") { p.Do.Add(new DialogueAction{Kind=ActionKind.FadeOut}); p.Do.Add(new DialogueAction{Kind=ActionKind.FadeIn}); }
   else if(w=="vanish") p.Do.Add(Run("add_timer_event(self_obj, 1, 51);")); else if(w=="charge") p.Do.Add(Run("add_timer_event(self_obj, 1, 50);")); else if(w=="down") p.Do.Add(Run("add_timer_event(self_obj, 1, 53);")); else if(w=="gate") p.Do.Add(Run("add_timer_event(self_obj, 1, 54);"));
   else if(w=="join") p.Do.Add(new DialogueAction{Kind=ActionKind.BecomeFollower,Value=DialogueGraph.Middle}); else if(w=="waitf") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowerWaits,Value=1}); else if(w=="leavef") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowerLeaves,Value=1});
   else if(w=="near") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowDistance,Value=DialogueGraph.Near}); else if(w=="far") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowDistance,Value=DialogueGraph.Far});
   else if((m=Regex.Match(w,@"^&([A-Z]+)(=|!=|<)(-?\d+)\?(-?\d+)$")).Success) p.Do.Add(Run("if ("+Sg(m.Groups[1].Value)+" "+(m.Groups[2].Value=="="?"==":m.Groups[2].Value)+" "+m.Groups[3].Value+") then set_sfall_global(\""+Key(m.Groups[1].Value)+"\", "+m.Groups[4].Value+");\n"+Follow(m.Groups[1].Value)));
   else if((m=Regex.Match(w,@"^&([A-Z]+):=(-?\d+)$")).Success){ p.Do.Add(new DialogueAction{Kind=ActionKind.SharedValue,Text=Key(m.Groups[1].Value),Value=int.Parse(m.Groups[2].Value)}); if(m.Groups[0].Value.Contains(":=")&&Follow(m.Groups[1].Value) is string f&&f.Length>0) p.Do.Add(Run(f.Trim())); }
   else if((m=Regex.Match(w,@"^&([A-Z]+)\+(\d+)$")).Success) p.Do.Add(Run("set_sfall_global(\""+Key(m.Groups[1].Value)+"\", "+Sg(m.Groups[1].Value)+" + "+m.Groups[2].Value+");"));
   else if((m=Regex.Match(w,@"^x&([A-Z]+):=today$")).Success) p.Do.Add(Run("set_sfall_global(\""+Key(m.Groups[1].Value)+"\", game_time / 864000);"));
   else if((m=Regex.Match(w,@"^&([A-Z]+)(>=|<=|!=|=|<|>)(-?\d+)$")).Success) p.If.Add(new DialogueCondition{Kind=CondKind.SharedValue,Text=Key(m.Groups[1].Value),Op=m.Groups[2].Value switch{">="=>CondOp.AtLeast,"<="=>CondOp.AtMost,"!="=>CondOp.NotEqual,"="=>CondOp.Equal,"<"=>CondOp.LessThan,_=>CondOp.MoreThan},Value=int.Parse(m.Groups[3].Value)});
   else if((m=Regex.Match(w,@"^\$([A-Z]+)(=|!=|<)(-?\d+)\?(\d+)$")).Success){ var q=A.Quest(G[m.Groups[1].Value],int.Parse(m.Groups[4].Value)); q.When.Add(C.Quest(G[m.Groups[1].Value],Op(m.Groups[2].Value),int.Parse(m.Groups[3].Value))); p.Do.Add(q); }
   else if((m=Regex.Match(w,@"^(\$[A-Z]+|[ml]\d+):=(-?\d+)$")).Success){ string v=m.Groups[1].Value; int n=int.Parse(m.Groups[2].Value); p.Do.Add(v[0]=='$'?A.Quest(G[v.Substring(1)],n):v[0]=='m'?A.MVar(int.Parse(v.Substring(1)),n):new DialogueAction{Kind=ActionKind.SetLocal,Ref=int.Parse(v.Substring(1)),Value=n}); }
   else if((m=Regex.Match(w,@"^(\$[A-Z]+|[mlst]\d+|i%?\w+|c)(>=|<=|!=|=|<|>)(-?\d+)$")).Success){ string v=m.Groups[1].Value; var c=new DialogueCondition{Op=Op(m.Groups[2].Value),Value=int.Parse(m.Groups[3].Value)}; string r=v.Substring(1);
     if(v[0]=='$'){ c.Kind=CondKind.Quest; c.Ref=G[r]; } else if(v[0]=='c') { c.Kind=CondKind.Caps; } else if(v[0]=='i') { c.Kind=CondKind.Item; c.Ref=Pid(r); } else { c.Kind=v[0]=='m'?CondKind.MapVar:v[0]=='l'?CondKind.LocalVar:v[0]=='s'?CondKind.Skill:CondKind.Stat; c.Ref=int.Parse(r); } p.If.Add(c); }
   else throw new Exception("what is \""+w+"\"?"); }
  return p; }
 /// A failed roll costs the day: the failure node writes tomorrow's date in a slot of its own, and the rolls that lead to it wait for it. Not for dice, nor where failing only leads on.
 /// A failure that settles the matter for good (the state it writes never offers the roll again): no "you can try again tomorrow".
 static readonly HashSet<string> Final=new HashSet<string>{"BOSIDON.fosse_bruit","BOSIDON.faux_vu","BOGILMO.ami_saute","BOHOLMP.holm_laisse","BORESKH.brule_non","BOCORSO.menteur","BOHOLLB.pasrenonce","BOGUETK.main_non","BOVASSE.compte_su"};
 static readonly HashSet<string> Freely=new HashSet<string>{"BOGASPA.des_perd","BOGASPA.part_non","BOCLEME.verite"};
 static string Lock(string who,string node){ uint h=2166136261; foreach(char c in who+"."+node) h=(h^c)*16777619; return "br"+(h&0xffffff).ToString("x6"); }
 /// Some stories live in sfall's globals, which neither the Pip-Boy nor the endings can read: each has a global variable of the game, free in the Restoration Project, that follows it. Set in the talk, and again on entering any map (older saves).
 public static string Ssl(string x)=>Pids(Shared(Var(x)));
 public static readonly string[] Followed={"RAVIT","RELAIS","CABINE","DOCTEU","MAIRE","COMPTE","CORDES","SEAU","SABOT","TROIS","SEPT","ACCRE","DOCTR","EPREUV","INSPEC","ARTICL","GRISAI","PATROU","RELIQU","OFFICE","MURPRO","CAISSV","COLONN","RANCON","FINALE","KERMES","KCONTR","KSUZON","SIDONI","SIDDIT","CLASSE","CLAPUR","BLANDI","BLAVRA","AMIRIS","ERDEMK","GILMOR","MISKHA","SOIF","ENQEAU","VTENTR","FINSOI","CHASSE","VEILLE","CALFIN"};
 static string Pack(int g,(string when,int v)[] units,(string when,int v)[] tens)=>"   set_global_var("+g+", 0);\n"+string.Concat(units.Select(u=>"   if ("+u.when+") then set_global_var("+g+", "+u.v+");\n"))+string.Concat(tens.Select(u=>"   if ("+u.when+") then set_global_var("+g+", (global_var("+g+") % 10) + "+(10*u.v)+");\n"));
 public static string Follow(string name){ string S(string n)=>Sg(n); string If(string when,int gvar,string to)=>"   if ("+when+") then set_global_var("+gvar+", "+to+");\n"; string r=S("RELAIS"); switch(name){
   case "RAVIT": return If(S("RAVIT")+" > 0",495,S("RAVIT")); case "MAIRE": return If(S("MAIRE")+" > 0",727,S("MAIRE")); case "SABOT": case "SEAU": return If(S("SEAU")+" > 0",515,"("+S("SEAU")+" - (("+S("SEAU")+" == 2) * ("+S("SABOT")+" < 3)))"); case "TROIS": return If(S("TROIS")+" > 0",297,S("TROIS"));
   // 1 told to be voted in, 2 accredited, 3 the Windows won, 4 the Doors won; a fallen bunker has no more politics
   case "ACCRE": case "DOCTR": return If("("+S("ACCRE")+" == 1) or ("+S("ACCRE")+" == 2)",375,S("ACCRE"))+If("("+S("DOCTR")+" >= 1) and (global_var(694) != 5)",375,S("DOCTR")+" + 2");
   case "SEPT": return If(S("SEPT")+" > 0",374,S("SEPT"));
   case "CABINE": case "DOCTEU": return If("("+S("CABINE")+" == 1) or ("+S("DOCTEU")+" >= 1)",695,"1")+If(S("CABINE")+" >= 2",695,S("CABINE"));
   case "COMPTE": case "CORDES": return If(S("COMPTE")+" >= 1",514,"1")+If(S("CORDES")+" >= 2",514,S("CORDES"));
   // 1 heard of, 2 in league with Carmin, 3 Carmin dead, 4 gone to the Tollhouse, 5 the bunker has fallen (and the toaster with it)
   case "RELAIS": return If(r+" == 1",694,"1")+If("("+r+" == 4) or ("+r+" == 5)",694,"2")+If("("+r+" == 2) or ("+r+" == 8)",694,"3")+If("("+r+" == 3) or ("+r+" == 9)",694,"4")+If("("+r+" == 6) or ("+r+" == 7) or ("+r+" >= 10)",694,"5")+If("(global_var(694) == 5) and (global_var(645) == 4)",645,"5");
   // La Soif: the camp (200: 1 to be destroyed, 2 done), the water (252: 1 poisoned, 2 nothing can be saved)
   case "ENQEAU": case "LIGNE": case "GRILLV": return If(S("ENQEAU")+" > 0",253,"1 + ("+S("LIGNE")+" == 1) + ("+S("GRILLV")+" == 1)");   // the search: 1 three places, 2 the line is drawn, 3 the grating
   case "MISKHA": case "CAMPBA": return If(S("MISKHA")+" > 0",200,"1 + (("+S("CAMPBA")+" == 1) or ("+S("CAMPBA")+" == 3))"); case "SOIF": return If(S("SOIF")+" > 0",252,"(("+S("SOIF")+" >= 2) * 2) + ("+S("SOIF")+" == 1)")+If(S("SOIF")+" >= 4",254,"2 + ("+S("SOIF")+" >= 5)"); case "VTENTR": return If("("+S("VTENTR")+" == 1) and ("+S("SOIF")+" < 4)",254,"1"); case "FINSOI": case "DANVER": case "DANFIN": case "DANKEB": { string on="("+S("FINSOI")+" > 0) and "; return If(S("FINSOI")+" > 0",345,S("FINSOI")+" + (2 * (("+S("FINSOI")+" == 3) and ("+S("SECRET")+" == 2)))")   // tens: Danvers, 1 on his way, 2 forgiven, 3 dead at the Spring, 4 sent away, 5 it came to blows, 6 dead before that
     +string.Concat(new[]{("("+S("DANVER")+" == 3)",1),("("+S("DANVER")+" == 9)",6),("("+S("DANFIN")+" == 1)",2),("("+S("DANFIN")+" == 2)",3),("("+S("DANFIN")+" == 3)",4),("(("+S("DANFIN")+" == 4) or ("+S("DANKEB")+" == 3))",5)}.Select(z=>If(on+z.Item1,345,"(global_var(345) % 10) + "+(10*z.Item2)))); } case "VEILLE": case "CALFIN": return If(S("VEILLE")+" > 0",53,"1 + (("+S("CALFIN")+" > 0) * (1 + "+S("CALFIN")+"))"); case "CHASSE": return If(S("CHASSE")+" > 0",352,"1 + ("+S("CHASSE")+" >= 5)"); case "EPREUV": return If(S("EPREUV")+" > 0",376,S("EPREUV"));
   case "INSPEC": return If(S("INSPEC")+" > 0",93,S("INSPEC")); case "ARTICL": return If(S("ARTICL")+" > 0",96,S("ARTICL")); case "GRISAI": return If(S("GRISAI")+" > 0",98,S("GRISAI"));
   case "PATROU": return If("("+S("PATROU")+" > 0) and ("+S("PATROU")+" != 5)",171,S("PATROU"))+If(S("PATROU")+" == 5",171,"3"); case "RELIQU": return If(S("RELIQU")+" > 0",239,S("RELIQU")); case "OFFICE": return If(S("OFFICE")+" > 0",378,S("OFFICE"));
   case "MURPRO": return If(S("MURPRO")+" > 0",94,S("MURPRO")); case "CAISSV": return If(S("CAISSV")+" > 0",95,S("CAISSV")); case "COLONN": return If(S("COLONN")+" > 0",97,S("COLONN")); case "RANCON": return If(S("RANCON")+" > 0",91,S("RANCON"));
   case "FINALE": return If("("+S("ECFINA")+" == 1) and ("+S("FINALE")+" == 0)",90,"1")+If(S("FINALE")+" > 0",90,"2"); 
   // 1 heard of, 2 the camp is on the map, 3 one of them, 4 dead one by one, 5 all at once
   case "KCONTR": return If(S("KCONTR")+" > 0",201,S("KCONTR"))+If("("+S("KCONTR")+" == 1) and ("+S("KERMES")+" >= 5)",201,"2");
   case "KERMES": case "KSUZON": { string k=S("KERMES"); return If(k+" == 1",446,"1")+If("("+k+" == 2) or ("+k+" == 3)",446,"2")+If(k+" == 4",446,"3")+If(k+" == 5",446,"4")+If(k+" == 6",446,"5")+If("("+k+" == 4) and ("+S("KSUZON")+" == 2 or "+S("KSUZON")+" == 4)",446,"6"); }
   // the two companions: 1 asked, 2 free to go, 3 lied to (or emptied), 4 dead
   // Units: who follows whom, and how it ends (1 asked, 2 free to go, 3 lied to or emptied, 4 dead, 5 a friend, 6 more). Tens: his own quest, 1 begun, then closed by what came of the second journey (content/80): 2 and 3 the two ways of
   // settling it, 4 by force, 5 otherwise. Two lines of the Pip-Boy and all the endings of a companion in one GVAR: those that were left over went to Erdem (341), Gil (178) and the good name of Junktown (287).
   case "SIDONI": case "SIDDIT": case "AMISID": case "ROMSID": case "SIDLUF": { string k=S("SIDONI"),f="("+S("AMISID")+" >= 8) and ("+k+" <= 6)",d="("+S("AMISID")+" >= 8) and ("+S("SIDLUF")+" == 1)"; return Pack(351,new[]{("("+k+" >= 1) and ("+k+" <= 2)",1),("("+k+" >= 3) and ("+k+" <= 6)",2),("("+S("SIDDIT")+" == 2) and ("+k+" >= 3)",3),(f,5),(f+" and ("+S("ROMSID")+" == 1 or "+S("ROMSID")+" == 2)",6),(k+" == 7",4)},
     new[]{(S("AMISID")+" >= 1",1),(d,5),(d+" and ("+S("SIDLUO")+" == 1)",2),(d+" and ("+S("SIDLUO")+" == 2)",3),(d+" and ("+S("FAUXLU")+" == 3)",4),("("+S("AMISID")+" >= 1) and ("+k+" == 7)",5)}); }
   case "BLANDI": case "BLAVRA": case "AMIBLA": case "ROMBLA": case "BLAQUF": { string k=S("BLANDI"),f="("+S("AMIBLA")+" >= 7) and ("+k+" <= 6)",d="("+S("AMIBLA")+" >= 7) and ("+S("BLAQUF")+" == 1)"; return Pack(372,new[]{("("+k+" >= 1) and ("+k+" <= 2)",1),("("+k+" >= 4) and ("+k+" <= 6)",2),("("+S("BLAVRA")+" == 1) and ("+k+" >= 4)",3),(f,5),(f+" and ("+S("ROMBLA")+" == 1 or "+S("ROMBLA")+" == 2)",6),(k+" == 7",4)},
     new[]{(S("AMIBLA")+" >= 1",1),(d,5),(d+" and ("+S("GUERIE")+" == 1)",2),(d+" and ("+S("GUERIE")+" == 2)",3),(d+" and ("+S("GUERIS")+" == 3)",4),("("+S("AMIBLA")+" >= 1) and ("+k+" == 7)",5)}); }
   case "CLASSE": case "CLAPUR": case "AMICLA": case "CLALEF": { string k=S("CLASSE"),f="("+S("AMICLA")+" >= 5) and ("+k+" <= 6)",d="("+S("AMICLA")+" >= 5) and ("+S("CLALEF")+" == 1)"; return Pack(447,new[]{("("+k+" >= 1) and ("+k+" <= 2)",1),("("+k+" >= 3) and ("+k+" <= 6)",2),("("+S("CLAPUR")+" == 1) and ("+k+" >= 3)",3),(f,5),(k+" == 7",4)},
     new[]{(S("AMICLA")+" >= 1",1),(d,5),(d+" and ("+S("CLALEO")+" == 1)",2),(d+" and ("+S("CLALEO")+" == 2)",3),(d+" and ("+S("RECOMM")+" == 3)",4),("("+S("AMICLA")+" >= 1) and ("+k+" == 7)",5)}); }
   // Iris: 1 asked for, 2 a friend, 3 more, 4 dead or gone. Tens: 1 the gardener has spoken, 2 he is dead
   case "AMIRIS": case "ROMIRI": case "IRIFIN": { string a=S("AMIRIS"),d="("+a+" >= 5) and ("+S("IRIFIN")+" == 1)"; return Pack(87,new[]{(a+" >= 1",1),(d,2),("("+a+" >= 5) and ("+S("ROMIRI")+" == 1 or "+S("ROMIRI")+" == 2)",3),("("+a+" >= 1) and (global_var(688) == 4 or global_var(688) >= 6)",4)},new[]{(d+" and ("+S("BASSET")+" == 1) and (global_var(688) == 3)",1),(d+" and ("+S("BASSET")+" == 3) and (global_var(688) == 3)",2)}); }
   // Erdem and Gil: 1 asked for, 2 a friend, 3 more, 4 dead. Tens: the hide turned over, or its master dead; the book sold, or burned
   case "ERDEMK": case "AMIERD": case "ROMERD": { string a=S("AMIERD"); return Pack(341,new[]{(a+" >= 1",1),(a+" >= 5",2),("("+a+" >= 5) and ("+S("ROMERD")+" == 1 or "+S("ROMERD")+" == 2)",3),("("+a+" >= 1) and ("+S("ERDEMK")+" == 7)",4)},new[]{("("+a+" >= 5) and ("+S("ERDEMK")+" != 7) and ("+S("ERDPEA")+" == 1)",1),("("+a+" >= 5) and ("+S("ERDEMK")+" != 7) and ("+S("ERDKEB")+" == 3)",2)}); }
   case "GILMOR": case "AMIGIL": case "ROMGIL": { string a=S("AMIGIL"); return Pack(178,new[]{(a+" >= 1",1),(a+" >= 4",2),("("+a+" >= 4) and ("+S("ROMGIL")+" == 1 or "+S("ROMGIL")+" == 2)",3),("("+a+" >= 1) and ("+S("GILMOR")+" == 7)",4)},new[]{("("+a+" >= 4) and ("+S("GILMOR")+" != 7) and ("+S("GILREG")+" == 3)",1),("("+a+" >= 4) and ("+S("GILMOR")+" != 7) and ("+S("GILREG")+" == 4)",2)}); }
   default: return ""; } }
 public static string FollowAll()=>string.Concat(Followed.Where(n=>n!="DOCTEU"&&n!="CORDES"&&n!="DOCTR"&&n!="SIDDIT"&&n!="CLAPUR"&&n!="BLAVRA"&&n!="KSUZON").Select(Follow));
 public static DialogueAction Knows(string name)=>new DialogueAction{Kind=ActionKind.SharedValue,Text=Key(name),Value=1};
 static string To(string t)=>t=="."?null:t;
 /// "% phrase" sous "= retour" : ce que dit le personnage quand on revient au menu pendant la conversation (noeud "suite"). "%" seul : le noeud existe deja dans Content.cs. "retour!" designe le seul retour.
 static List<(int n,string s)> Suites(string[] raw){ var o=new List<(int,string)>(); int a=0; while(a<raw.Length){ int b=a+1; while(b<raw.Length&&!(raw[b].StartsWith("@")||raw[b].Length>1&&raw[b][0]=='+'&&char.IsUpper(raw[b][1]))) b++;
   bool has=raw.Skip(a).Take(b-a).Any(s=>s.StartsWith("%"));
   for(int i=a;i<b;i++){ string s=raw[i].TrimEnd(); if(!has){ o.Add((i+1,s)); continue; }
    if(s=="%") continue;
    if(s.StartsWith("%")){ o.Add((i+1,"= suite")); o.Add((i+1,s.Substring(1).Trim())); while(i+1<b&&raw[i+1].StartsWith("?")){ i++; o.Add((i+1,raw[i].TrimEnd())); } o.Add((i+1,"+ retour,suite")); continue; }
    if(s.StartsWith("+ ")){ var z=s.Substring(2).Split(',').Select(q=>q.Trim()).ToList(); if(z.Contains("retour")&&!z.Contains("suite")) z.Add("suite"); o.Add((i+1,"+ "+string.Join(",",z.Select(q=>q=="retour!"?"retour":q)))); continue; }
    if(s.StartsWith("- ")||s.StartsWith("~ ")) s=Regex.Replace(s,@"^([-~] )(\w+/)?retour(?=[ /])",m=>m.Groups[1].Value+m.Groups[2].Value+"suite");
    o.Add((i+1,s)); }
   a=b; } return o; }
 public static List<Talker> Load(IDictionary<string,D> old){
  var all=new List<Talker>(); foreach(string file in Directory.GetFiles("content","??_*.txt").OrderBy(f=>f)){ D d=null; Talker who=null; string node=null,attach=null; bool wants=false; HashSet<(D d,string id)> failed=new HashSet<(D d,string id)>(), plain=new HashSet<(D d,string id)>(); var grown=new Dictionary<(D d,string id),int>(); var added=new HashSet<DialogueNode>(); int line=0;
   foreach(var (n0,raw) in Suites(File.ReadAllLines(file))){ line=n0; string s=raw; if(s.Length==0) continue; try {
    if(wants){ d.ids[node].NpcText=Both(s); wants=false; continue; }
    if(s[0]=='@'){ var f=s.Substring(1).Split('|').Select(z=>z.Trim()).ToArray(); d=new D(f[0],f[1],f[3]+"¦"+f[4]); d.Name2=f[2]; who=new Talker{D=d,Kind=f[5],Shown=f[6]+"¦"+f[7]}; d.HostileVar=f[5]=="none"||f[5]=="clot"||f[5]=="iris"||f[0]=="BOPOTEA"?-1:f[5]=="bos"||f[5]=="fort"?7:f[5]=="slaver"?5:M.Hostile; all.Add(who); continue; }
    if(s[0]=='!'){ who.Look=Both(s.Substring(1)); continue; }
    if(s[0]=='+'&&char.IsUpper(s[1])){ d=old[s.Substring(1).Trim()]; foreach(var k in d.ids) grown[(d,k.Key)]=k.Value.Replies.Count; continue; }
    string rest=s.Substring(1).Trim(); if(s[0]=='+'){ attach=rest; if(!rest.Contains(',')) node=rest; else if(rest=="retour,suite") node="retour";   // "+ retour" of a file with a "%": the "?" that follow are greetings
     foreach(string z in rest.Split(',')){ if(!d.ids.ContainsKey(z)) throw new Exception("no node "+z); if(who!=null&&who.D==d) added.Add(d.ids[z]); } continue; }
    int open=rest.IndexOf('{'),shut=rest.IndexOf('}'); string head=open<0?rest:rest.Substring(0,open).Trim(), body=open<0?"":rest.Substring(open+1,shut-open-1), text=open<0?"":rest.Substring(shut+1).Trim();
    if(s[0]=='*'){ bool first=head.StartsWith("!"); d.Start(first?head.Substring(1).Trim():head,Read(body,true).If.ToArray()); if(first){ var z=d.G.Starts[^1]; d.G.Starts.RemoveAt(d.G.Starts.Count-1); d.G.Starts.Insert(0,z); } }   // "*! node": before the beginnings the code already gave
    else if(s[0]=='='){ if(d.ids.ContainsKey(head)) throw new Exception("twice "+head); node=attach=head; var p=Read(body,false); if(p.If.Count>0) throw new Exception("test in a node"); d.N(head,"",p.Do.ToArray()); wants=true; }
    else if(s[0]=='?') { var p=Read(body,true); d.Line(node,Both(text),p.If.ToArray()); }
    else if(s[0]=='-'){ if(head=="."&&body.Contains("barter")) throw new Exception("echange sans retour au menu ('- .') : la fenetre reste ouverte et le jeu plante (Rose Darkwater). "+s); var p=Read(body,false); plain.Add((d,head)); d.R(attach,Both(text),To(head),p.All,p.Iq!=int.MinValue?p.Iq:head=="."?0:4); }
    else if(s[0]=='~'){ var h=head.Split(' '); var t=h[0].Split('/'); var p=Read(body,false); if(!Freely.Contains(d.G.ScriptName+"."+t[1])){ p.If.Add(new DialogueCondition{Kind=CondKind.Script,Text="("+"get_sfall_global_int(\""+Lock(d.G.ScriptName,t[1])+"\") != ((game_time / 864000) + 1))"}); failed.Add((d,t[1])); } d.Roll(attach,Both(text),int.Parse(h[1]),int.Parse(h[2]),To(t[0]),To(t[1]),p.All); }
    else throw new Exception("line?"); } catch(Exception e){ throw new Exception(file+":"+line+": "+e.Message+"\n"+s+"\n"+e.StackTrace); } }
   foreach(var x in failed){ var n=x.d.ids[x.id]; bool chosen=plain.Contains(x); n.OnEnter.Add(Run("set_sfall_global(\""+Lock(x.d.G.ScriptName,x.id)+"\", (game_time / 864000) + 1);")); if(!chosen&&!Final.Contains(x.d.G.ScriptName+"."+x.id)) n.OnEnter.Add(A.Msg(Rolls.Tomorrow)); }
   // Answers added to a node that has its goodbye go above it.
   foreach(var n in added){ var bye=n.Replies.FirstOrDefault(r=>r.Conditions.Count==0&&r.Actions.Count==0&&r.Check==CheckKind.None&&n.Replies.IndexOf(r)<n.Replies.Count-1); var home=all.Select(z=>z.D).First(z=>z.ids.ContainsValue(n)); if(bye!=null) home.Later(()=>{ if(bye.Target==-1){ n.Replies.Remove(bye); n.Replies.Add(bye); } }); }
   // In a talk that already was there the goodbye stays last.
   foreach(var k in grown){ var home=k.Key.d; var r=home.ids[k.Key.id].Replies; if(r.Count==k.Value||k.Value==0) continue; int bye=k.Value-1; home.Later(()=>{ if(r[bye].Target==-1){ var last=r[bye]; r.RemoveAt(bye); r.Add(last); } }); } }
  // Someone who hardly speaks can leave every talk too.
  foreach(var g in all.Select(z=>z.D).Concat(old.Values)) foreach(var n in g.ids.Values) if(n.Replies.Count>0&&!n.Replies.Any(r=>r.MinIq<=0&&r.Conditions.Count==0)&&n.Replies.LastOrDefault(r=>r.Conditions.Count==0&&r.Check==CheckKind.None) is DialogueReply r0) r0.MinIq=0;
  foreach(var t in all){ t.D.Done(); if(t.D.ids.TryGetValue("suit",out var n)) t.D.G.FollowNode=n.Id; if(t.D.ids.TryGetValue("attente",out n)) t.D.G.WaitNode=n.Id; } foreach(var d in old.Values) d.Done();
  // The goodbye closes every menu: when the last answer leads somewhere, the plain goodbye goes under it.
  foreach(var n in all.Select(z=>z.D).Concat(old.Values).Distinct().SelectMany(z=>z.ids.Values)){ bool Bye(DialogueReply r)=>r.Target==-1&&r.Conditions.Count==0&&r.Actions.Count==0&&r.Check==CheckKind.None; if(n.Replies.Count<2||Bye(n.Replies[n.Replies.Count-1])) continue;
   var bye=n.Replies.FirstOrDefault(Bye); if(bye!=null){ n.Replies.Remove(bye); n.Replies.Add(bye); } }
  return all; }
}
