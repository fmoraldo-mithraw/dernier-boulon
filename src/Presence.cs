using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Who is where. Somebody who can be met in more than one place has a copy on each map, which hides or shows itself: the condition of each copy used to be written next to its dialogue, far from the others,
/// and Fabien met Maddox twice and looked for the Doctor in vain. They are all here now, one line per place, and nowhere else: the scripts take their condition from this table (Hide), the build says who has
/// two copies and no line here (End), and test/presence.py plays thousands of games and says whether anybody is ever in two places at once.
static class Presence{
 static string V(string n)=>Dsl.Sg(n); static string On(string m)=>"(cur_map_index == "+(Dsl.Numbers.TryGetValue("M_"+m,out int n)?n:-1)+")"; const string Today="(game_time / 864000)";   // as in src/Doctor.cs: day 0 is the first
 /// Map: its shortcut (M_..), or "*", wherever the player is. Shown: false when the copy is put there and taken away by other means (a band, for instance): the line is only there to be compared with the others.
 public record Place(string Map,string Script,string When,bool Shown=true,bool Late=false);   // Late: that copy is made by a script, so the map the build writes has nobody yet
 public record Person(string Name,params Place[] At);
 static string Squad(string more)=>"(global_var(658) != 2) and ("+more+") and ((global_var(672) < 3) or (global_var(672) == 5) or (global_var(672) == 6) or (global_var(672) == 10))";
 static Place[] Brother(string s)=>(s=="BOPALA2"?new Place[]{ new("BK",s,Squad("1 == 1")) }:new Place[]{ new("BK",s,Squad("not "+Make.FellNow)), new("AV",s,Squad(Make.FellNow),Late:true) }).Concat(new Place[]{ new("BE",s,"global_var(672) == 4"),
  new("AB",s,"((global_var(672) == 9) and "+Make.CellNow+") or (("+Make.TAKEN+" or ("+Make.ASSAULT+")) and not "+Make.CellNow+")") }).ToArray();
 public static Person[] All{ get{ string k=V("KELSOR"),home="(("+V("FINSOI")+" == 4) and (("+k+" == 1) or ("+k+" == 2)))",d=V("DANVER"),away=Make.MaddoxAway,q=V("DOCQUE"),fresh="("+V("DOCINT")+" < "+q+")"; return new Person[]{
  new("Simon Keller", new("PO","BOKELLE","("+V("ALERTD")+" == 1) and ("+k+" == 0)"), new("J1","BOKELLE","("+k+" == 1) and not "+home), new("J2","BOKELLE","("+k+" == 2) and not "+home), new("VT","BOKELLE",home)),
  new("Tess Abbott", new("CC","BOTESSA",V("TESSAV")+" != 2"), new("J2","BOTESSA",V("TESSAV")+" == 2")),
  new("Nell", new("CA","BONELLH",V("EVADES")+" < 1"), new("J1","BONELLH",V("EVADES")+" == 1")),
  new("Les évadés de la carrière", new("CA","BOCAPTI",V("EVADES")+" < 1"), new("J1","BOCAPTI",V("EVADES")+" == 1")),
  new("June", new("VT","BOJUNEE","("+V("FINSOI")+" != 3) and ("+V("FINSOI")+" != 4)"), new("J2","BOJUNEE",V("FINSOI")+" == 4")),
  new("Ruth Maddox", new("J2","BOMADDO","not "+away), new("DH","BOMADDV","("+away+") and ("+V("PORMAD")+" < 3) and ("+V("SOIF")+" == 4)",false)),
  new("Le bureau de Maddox", new("J2","BOLIEUM",away), new("J2","BOMADDO","not "+away,false)),
  new("Danvers", new("*","BODANVE",Escort.Abroad), new("J2","BODANVE","(("+V("SOIF")+" == 0) and ("+d+" == 0)) or (("+V("SOIF")+" >= 5) and ("+d+" == 2))"), new("SO","BODANVE",d+" == 4"), new("DH","BODANVE","("+d+" == 2) and "+Make.SiegeNow)),
  // He waits where one comes in, explains, and runs; he is back when it is over
  new("Le Docteur", new("XH","BODOCTE",q+" <= 1"), new("EG","BODOCTE",q+" == 8"), new("XA","BODOCTE","("+q+" == 2) and ("+fresh+" or ("+V("DOCANG")+" == 2))"), new("XB","BODOCTE",q+" == 3"), new("XC","BODOCTE","("+q+" == 4) and ("+fresh+" or ("+V("DOCPAR")+" == 1))"),
   new("XD","BODOCTE","("+q+" == 5) and ("+fresh+" or (("+V("DEUXET")+" >= 2) and (("+V("DOCPUN")+" == 0) or ("+Today+" >= "+V("DOCPUN")+"))))"), new("XE","BODOCTE","("+q+" == 6) and (("+V("DOCBOI")+" == 0) or ("+Today+" >= "+V("DOCBOJ")+"))"), new("XF","BODOCTE",q+" == 7")),
  new("Durance", Brother("BOPALAD")), new("Théodule", Brother("BOSCRIB")), new("L'escouade", Brother("BOPALA2")) }; } }
 /// Is this one here, on the map the player is in?
 public static string Here(string script){ var l=All.SelectMany(p=>p.At).Where(a=>a.Script==script&&a.Shown).ToArray(); if(l.Length==0) throw new Exception("presence "+script); return "("+string.Join(" or ",l.Select(a=>a.Map=="*"?"("+a.When+")":"("+On(a.Map)+" and ("+a.When+"))"))+")"; }
 public static string Hide(string script)=>"not "+Here(script);
 // ---- what the build checks
 static readonly Dictionary<string,HashSet<string>> seen=new();
 /// People of the player's own party are followed by the engine: their first place is the only one they have.
 static readonly HashSet<string> apart=new(){"BOCLOT","BORECRU","BOHOMME"};
 public static void Note(string map,FalloutMap m){ foreach(var o in m.Objects.SelectMany(z=>z).Where(o=>o.Tile>=0&&o.Pid>>24==1&&o.ScriptIndex>=0)){ string s=T.Db.ScriptNames[o.ScriptIndex].Split('.')[0].Trim().ToUpperInvariant(); if(!Make.Talkers.Contains(s)) continue; if(!seen.TryGetValue(s,out var l)) seen[s]=l=new(); l.Add(map.ToUpperInvariant()); } }
 public static void End(){ var known=All.SelectMany(p=>p.At).Select(a=>a.Script).ToHashSet(); foreach(var s in seen.Where(s=>s.Value.Count>1&&!known.Contains(s.Key)&&!apart.Contains(s.Key))) Make.Say("!!! PRESENCE : "+s.Key+" est sur "+string.Join(", ",s.Value)+" et n'a pas de ligne dans src/Presence.cs");
  foreach(var p in All) foreach(var g in p.At.Where(a=>a.Shown&&!a.Late&&a.Map!="*").GroupBy(a=>a.Script)) if(seen.TryGetValue(g.Key,out var l)&&l.Count<g.Select(a=>a.Map).Distinct().Count()) Make.Say("!!! PRESENCE : "+p.Name+" a "+g.Count()+" lieux et seulement "+l.Count+" exemplaires : "+string.Join(", ",l)); }
 /// For test/presence.py.
 public static void Write()=>File.WriteAllLines("work/presence.txt",All.SelectMany(p=>p.At.Select(a=>p.Name+"|"+a.Map+"|"+a.Script+"|"+(a.Map=="*"?"1 == 1":On(a.Map))+"|"+a.When)));
}
