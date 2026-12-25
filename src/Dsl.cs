using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text.RegularExpressions; using OFFalloutEditor;
/// Reads the bilingual dialogue files of content/. Texts stay together as "fr¦en" until they are written.
public class Talker { public D D; public string Kind="", Shown="", Look=""; }
public static class Dsl {
 public static readonly Dictionary<string,int> G=new Dictionary<string,int>{ ["RATS"]=680,["LEO"]=681,["PORTE"]=684,["PROG"]=685,["DOSE"]=686,["DOSSIER"]=687,["IRIS"]=688,["CUISINE"]=689,["LOG"]=690,["JOS"]=691,["FERDI"]=679,["EAU"]=677,["DIT"]=676,["ETHIQUE"]=675,["IRISP"]=674,["PAYE"]=673,["BOS"]=672,["LETTRES"]=666,["VIS"]=667,["LAZ"]=668,["MANNE"]=669,["PRUD"]=665,["RAID"]=664,["BILAN"]=663,["FICHE"]=662,["AVEU"]=661,["CONH"]=660,["CONA"]=659,["HLOG"]=671,["HDOS"]=670,["PLAN"]=658,["MANNEJ"]=657,["RAIDJ"]=656,["ONCE"]=655,["IGUA"]=654,["GOUL"]=653,["SEPA"]=652,["CAGE"]=651,["FILA"]=650,["SAVO"]=649,["APPR"]=648,["SUBT"]=647,["BUNK"]=646,["GPAI"]=645,["RECR"]=644,["PETI"]=643,["POMP"]=642,["BILL"]=641,["BOTTE"]=634,["LISTE"]=635,["DIVORCE"]=636,["LABO"]=637,["LITS"]=640,["TROI"]=639,["SOLE"]=638 };
 public static readonly Dictionary<string,int> Items=new Dictionary<string,int>(), Numbers=new Dictionary<string,int>();
 public static string Both(string s){ int i=s.IndexOf(" | "); if(i<0) throw new Exception("no English: "+s); return s.Substring(0,i).Trim()+"¦"+s.Substring(i+3).Trim(); }
 static string Var(string s)=>Regex.Replace(s,@"\$([A-Z_]+)",m=>G.TryGetValue(m.Groups[1].Value,out int n)?n.ToString():Numbers.TryGetValue(m.Groups[1].Value,out n)?n.ToString():throw new Exception("no variable "+m.Value)).Replace("%","%"); static string Pids(string s)=>Regex.Replace(s,@"%([A-Z]+)",m=>Items[m.Groups[1].Value].ToString());
 static int Pid(string s)=>s[0]=='%'?Items[s.Substring(1)]:int.Parse(s);
 static CondOp Op(string s)=>s==">="?CondOp.AtLeast:s=="<="?CondOp.AtMost:s=="="?CondOp.Equal:s=="!="?CondOp.NotEqual:s=="<"?CondOp.LessThan:CondOp.MoreThan;
 class Parts { public List<DialogueCondition> If=new List<DialogueCondition>(); public List<DialogueAction> Do=new List<DialogueAction>(); public int Iq=int.MinValue; public object[] All=>If.Cast<object>().Concat(Do).ToArray(); }
 /// A story slot beyond the game's global variables: a global of sfall, saved with the game, as many as one likes. Its key is eight letters, "bo" and the first six of the name, so the first six letters of a name tell it apart.
 public static string Key(string name)=>("bo"+name.ToLowerInvariant()+"______").Substring(0,8);
 public static string Sg(string name)=>"get_sfall_global_int(\""+Key(name)+"\")";
 static DialogueAction Run(string code)=>new DialogueAction{Kind=ActionKind.RunScript,Text=code};
 static DialogueCondition Fresh(string bit)=>new DialogueCondition{Kind=CondKind.Script,Text="((global_var("+G["ONCE"]+") bwand "+(1<<int.Parse(bit))+") == 0)"}; static DialogueAction Mark(string bit)=>Run("set_global_var("+G["ONCE"]+", global_var("+G["ONCE"]+") bwor "+(1<<int.Parse(bit))+");");
 static Parts Read(string body,bool tests){
  var p=new Parts(); foreach(string raw in body.Split(';')){ string w=raw.Trim(); if(w.Length==0) continue; Match m; string[] a=w.Split(' ');
   if(w=="met"){ if(tests) p.If.Add(C.Met(true)); else p.Do.Add(A.Met()); }
   else if(w=="room"||w=="room=0") p.If.Add(new DialogueCondition{Kind=CondKind.RoomForFollower,Op=w=="room"?CondOp.NotEqual:CondOp.Equal,Value=0});
   else if(a[0]=="iq") p.Iq=int.Parse(a[1]);
   else if(a[0]=="area"&&a[1][0]=='$') p.Do.Add(new DialogueAction{Kind=ActionKind.MarkArea,Ref=Numbers[a[1].Substring(1)],Value=1});
   else if(a[0]=="area") p.If.Add(new DialogueCondition{Kind=CondKind.InTown,Ref=int.Parse(a[1]),Op=CondOp.Equal,Value=1});
   else if(w.StartsWith("x(")) p.If.Add(new DialogueCondition{Kind=CondKind.Script,Text=Pids(Var(w.Substring(1)))});
   else if((m=Regex.Match(w,@"^x\$([A-Z]+):=today$")).Success) p.Do.Add(new DialogueAction{Kind=ActionKind.SetGlobal,Ref=G[m.Groups[1].Value],Script="(game_time / 864000)"});
   // What pays only once: one bit of GVAR 655 for each. once 3 100 = 100 experience, the first time; fresh 3 = not done yet; mark 3 = done.
   else if(a[0]=="once"){ var x=A.Xp(int.Parse(a[2])); x.When.Add(Fresh(a[1])); p.Do.Add(x); p.Do.Add(Mark(a[1])); }
   else if(a[0]=="fresh") p.If.Add(Fresh(a[1])); else if(a[0]=="mark") p.Do.Add(Mark(a[1]));
   else if(w=="vanish1") p.Do.Add(Run("add_timer_event(self_obj, 1, 52);"));
   else if(a[0]=="xp") p.Do.Add(A.Xp(int.Parse(a[1]))); else if(a[0]=="caps") p.Do.Add(A.Caps(int.Parse(a[1]))); else if(a[0]=="karma") p.Do.Add(A.Karma(int.Parse(a[1])));
   else if(a[0]=="give") p.Do.Add(A.Give(Pid(a[1]),int.Parse(a[2]))); else if(a[0]=="take") p.Do.Add(A.Take(Pid(a[1]),int.Parse(a[2])));
   else if(a[0]=="msg") p.Do.Add(A.Msg(w.Substring(4).Replace("^","¦")));
   else if(a[0]=="go") p.Do.Add(Run("add_timer_event(self_obj, 1, "+(int.Parse(a[1])+1)+");")); else if(a[0]=="barter"&&a.Length>1) p.Do.Add(A.Barter(int.Parse(a[1]))); else if(w=="barter") p.Do.Add(A.Barter()); else if(w=="hostile") p.Do.Add(A.MVar(M.Hostile,1)); else if(w=="fight") p.Do.Add(new DialogueAction{Kind=ActionKind.Combat});
   else if(w=="heal") p.Do.Add(new DialogueAction{Kind=ActionKind.Heal,Value=200}); else if(w=="healher") p.Do.Add(Run("critter_heal(self_obj, 20);"));
   else if(w=="fade") { p.Do.Add(new DialogueAction{Kind=ActionKind.FadeOut}); p.Do.Add(new DialogueAction{Kind=ActionKind.FadeIn}); }
   else if(w=="vanish") p.Do.Add(Run("add_timer_event(self_obj, 1, 51);")); else if(w=="charge") p.Do.Add(Run("add_timer_event(self_obj, 1, 50);")); else if(w=="down") p.Do.Add(Run("add_timer_event(self_obj, 1, 53);")); else if(w=="gate") p.Do.Add(Run("add_timer_event(self_obj, 1, 54);"));
   else if(w=="join") p.Do.Add(new DialogueAction{Kind=ActionKind.BecomeFollower,Value=DialogueGraph.Middle}); else if(w=="waitf") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowerWaits,Value=1}); else if(w=="leavef") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowerLeaves,Value=1});
   else if(w=="near") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowDistance,Value=DialogueGraph.Near}); else if(w=="far") p.Do.Add(new DialogueAction{Kind=ActionKind.FollowDistance,Value=DialogueGraph.Far});
   else if((m=Regex.Match(w,@"^&([A-Z]+)(=|!=|<)(-?\d+)\?(-?\d+)$")).Success) p.Do.Add(Run("if ("+Sg(m.Groups[1].Value)+" "+(m.Groups[2].Value=="="?"==":m.Groups[2].Value)+" "+m.Groups[3].Value+") then set_sfall_global(\""+Key(m.Groups[1].Value)+"\", "+m.Groups[4].Value+");"));
   else if((m=Regex.Match(w,@"^&([A-Z]+):=(-?\d+)$")).Success) p.Do.Add(new DialogueAction{Kind=ActionKind.SharedValue,Text=Key(m.Groups[1].Value),Value=int.Parse(m.Groups[2].Value)});
   else if((m=Regex.Match(w,@"^&([A-Z]+)(>=|<=|!=|=|<|>)(-?\d+)$")).Success) p.If.Add(new DialogueCondition{Kind=CondKind.SharedValue,Text=Key(m.Groups[1].Value),Op=m.Groups[2].Value switch{">="=>CondOp.AtLeast,"<="=>CondOp.AtMost,"!="=>CondOp.NotEqual,"="=>CondOp.Equal,"<"=>CondOp.LessThan,_=>CondOp.MoreThan},Value=int.Parse(m.Groups[3].Value)});
   else if((m=Regex.Match(w,@"^\$([A-Z]+)(=|!=|<)(-?\d+)\?(\d+)$")).Success){ var q=A.Quest(G[m.Groups[1].Value],int.Parse(m.Groups[4].Value)); q.When.Add(C.Quest(G[m.Groups[1].Value],Op(m.Groups[2].Value),int.Parse(m.Groups[3].Value))); p.Do.Add(q); }
   else if((m=Regex.Match(w,@"^(\$[A-Z]+|[ml]\d+):=(-?\d+)$")).Success){ string v=m.Groups[1].Value; int n=int.Parse(m.Groups[2].Value); p.Do.Add(v[0]=='$'?A.Quest(G[v.Substring(1)],n):v[0]=='m'?A.MVar(int.Parse(v.Substring(1)),n):new DialogueAction{Kind=ActionKind.SetLocal,Ref=int.Parse(v.Substring(1)),Value=n}); }
   else if((m=Regex.Match(w,@"^(\$[A-Z]+|[mlst]\d+|i%?\w+|c)(>=|<=|!=|=|<|>)(-?\d+)$")).Success){ string v=m.Groups[1].Value; var c=new DialogueCondition{Op=Op(m.Groups[2].Value),Value=int.Parse(m.Groups[3].Value)}; string r=v.Substring(1);
     if(v[0]=='$'){ c.Kind=CondKind.Quest; c.Ref=G[r]; } else if(v[0]=='c') { c.Kind=CondKind.Caps; } else if(v[0]=='i') { c.Kind=CondKind.Item; c.Ref=Pid(r); } else { c.Kind=v[0]=='m'?CondKind.MapVar:v[0]=='l'?CondKind.LocalVar:v[0]=='s'?CondKind.Skill:CondKind.Stat; c.Ref=int.Parse(r); } p.If.Add(c); }
   else throw new Exception("what is \""+w+"\"?"); }
  return p; }
 static string To(string t)=>t=="."?null:t;
 public static List<Talker> Load(IDictionary<string,D> old){
  var all=new List<Talker>(); foreach(string file in Directory.GetFiles("content","??_*.txt").OrderBy(f=>f)){ D d=null; Talker who=null; string node=null,attach=null; bool wants=false; var grown=new Dictionary<(D d,string id),int>(); var added=new HashSet<DialogueNode>(); int line=0;
   foreach(string raw in File.ReadAllLines(file)){ line++; string s=raw.TrimEnd(); if(s.Length==0) continue; try {
    if(wants){ d.ids[node].NpcText=Both(s); wants=false; continue; }
    if(s[0]=='@'){ var f=s.Substring(1).Split('|').Select(z=>z.Trim()).ToArray(); d=new D(f[0],f[1],f[3]+"¦"+f[4]); d.Name2=f[2]; who=new Talker{D=d,Kind=f[5],Shown=f[6]+"¦"+f[7]}; d.HostileVar=f[5]=="none"||f[5]=="iris"||f[0]=="BOPOTEA"?-1:f[5]=="bos"||f[5]=="fort"?7:f[5]=="slaver"?5:M.Hostile; all.Add(who); continue; }
    if(s[0]=='!'){ who.Look=Both(s.Substring(1)); continue; }
    if(s[0]=='+'&&char.IsUpper(s[1])){ d=old[s.Substring(1).Trim()]; foreach(var k in d.ids) grown[(d,k.Key)]=k.Value.Replies.Count; continue; }
    string rest=s.Substring(1).Trim(); if(s[0]=='+'){ attach=rest; foreach(string z in rest.Split(',')){ if(!d.ids.ContainsKey(z)) throw new Exception("no node "+z); if(who!=null&&who.D==d) added.Add(d.ids[z]); } continue; }
    int open=rest.IndexOf('{'),shut=rest.IndexOf('}'); string head=open<0?rest:rest.Substring(0,open).Trim(), body=open<0?"":rest.Substring(open+1,shut-open-1), text=open<0?"":rest.Substring(shut+1).Trim();
    if(s[0]=='*') d.Start(head,Read(body,true).If.ToArray());
    else if(s[0]=='='){ if(d.ids.ContainsKey(head)) throw new Exception("twice "+head); node=attach=head; var p=Read(body,false); if(p.If.Count>0) throw new Exception("test in a node"); d.N(head,"",p.Do.ToArray()); wants=true; }
    else if(s[0]=='?') { var p=Read(body,true); d.Line(node,Both(text),p.If.ToArray()); }
    else if(s[0]=='-'){ var p=Read(body,false); d.R(attach,Both(text),To(head),p.All,p.Iq!=int.MinValue?p.Iq:head=="."?0:4); }
    else if(s[0]=='~'){ var h=head.Split(' '); var t=h[0].Split('/'); var p=Read(body,false); d.Roll(attach,Both(text),int.Parse(h[1]),int.Parse(h[2]),To(t[0]),To(t[1]),p.All); }
    else throw new Exception("line?"); } catch(Exception e){ throw new Exception(file+":"+line+": "+e.Message+"\n"+s+"\n"+e.StackTrace); } }
   // Answers added to a node that has its goodbye go above it.
   foreach(var n in added){ var bye=n.Replies.FirstOrDefault(r=>r.Conditions.Count==0&&r.Actions.Count==0&&r.Check==CheckKind.None&&n.Replies.IndexOf(r)<n.Replies.Count-1); var home=all.Select(z=>z.D).First(z=>z.ids.ContainsValue(n)); if(bye!=null) home.Later(()=>{ if(bye.Target==-1){ n.Replies.Remove(bye); n.Replies.Add(bye); } }); }
   // In a talk that already was there the goodbye stays last.
   foreach(var k in grown){ var home=k.Key.d; var r=home.ids[k.Key.id].Replies; if(r.Count==k.Value||k.Value==0) continue; int bye=k.Value-1; home.Later(()=>{ if(r[bye].Target==-1){ var last=r[bye]; r.RemoveAt(bye); r.Add(last); } }); } }
  // Someone who hardly speaks can leave every talk too.
  foreach(var g in all.Select(z=>z.D).Concat(old.Values)) foreach(var n in g.ids.Values) if(n.Replies.Count>0&&!n.Replies.Any(r=>r.MinIq<=0&&r.Conditions.Count==0)&&n.Replies.LastOrDefault(r=>r.Conditions.Count==0&&r.Check==CheckKind.None) is DialogueReply r0) r0.MinIq=0;
  foreach(var t in all){ t.D.Done(); if(t.D.ids.TryGetValue("suit",out var n)) t.D.G.FollowNode=n.Id; if(t.D.ids.TryGetValue("attente",out n)) t.D.G.WaitNode=n.Id; } foreach(var d in old.Values) d.Done();
  return all; }
}
