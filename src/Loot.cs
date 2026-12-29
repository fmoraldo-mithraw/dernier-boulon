using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// What the containers hold: every map gives, for each kind of container, a list of contents that belong to the place. They go to the empty
/// containers in the order of the map; when the list is shorter than the containers, the last ones stay empty (more than half are filled).
/// Pots with the game's own script (ecbox) only fill themselves by luck, most stay empty: the lines "hasard" give them something of the place too. Graves and quest boxes have theirs: a container with a script is left alone.
public static class Loot {
 static readonly Dictionary<string,int[]> Kinds=new Dictionary<string,int[]>{
  {"casier",new[]{132,133,134,135,136,137,138,139,188,189}},{"coffre",new[]{128,129,130,131,245}},{"livres",new[]{60,61,62,63,64,65,246,247}},{"pot",new[]{243,244,248,249}},
  {"etabli",new[]{157,158}},{"rayon",new[]{151,165}},{"caisse",new[]{180,197,198,199,200,201,202,203,204,367,368,369,370}},{"bureau",new[]{66,67,68,69,70,181,182,183,184,185,186,187}},{"frigo",new[]{42,43,44}}};
 // map, kind, then one group per container: pid x number, pid x number
 const string List=@"
boulon2 casier : 262x1 101x1 | 4x1 41x9 | 124x2
boulon2 etabli : 384x1 | 20x1 | 75x1 | 6x1
boulon2 rayon  : 79x2 127x1 | 126x2
boulon2 livres : 86x1
boulon2 coffre : 74x1 41x45
boulon2 pot    : 271x1 272x1
abri47  casier : 40x1 29x2
bonent  livres : 80x1
bunker  casier : 276x2 | 126x2
bunker  livres : 228x1
bunker  pot    : 81x2 | 273x2
eglise  livres : 225x1
eglise  pot    : 378x3 | 103x2
neufcent coffre : 311x1 | 88x1 99x1 | 436x1 310x1 | 317x1 | 41x20
neufcent casier : 48x1 41x20
neufcent pot   : 71x3
pasenc  livres : 41x1
pasenc  pot    : 103x1 | 273x1
depot1  livres : 86x1
depot1  casier : 40x1 41x12 | 48x2
depot2  casier : 29x3 | 8x1 | 41x18 | 40x1 | 5x1 | 124x2 | 29x2 | 126x1
depot2  coffre : 41x60 40x1
depot2  livres : 80x1 | 86x1
depot3  casier : 41x25 124x1
depot3  rayon  : 79x2 127x1 | 126x2
depot3  livres : 102x1
peage   caisse : 29x2 79x3
peage   livres : 102x1
peage   pot    : 45x3
provid  rayon  : 106x4 101x2 | 317x1 88x1
provid  pot    : 117x3
fond1   casier : 40x2 | 109x2 48x2 | 39x2 | 30x3 | 144x1 | 41x60 | 95x3 | 40x1
fond1   coffre : 39x2 | 41x45 | 40x2 | 38x3 | 87x1 | 48x1
fond1   bureau : 40x1 41x30
fond1   caisse : 30x4 | 39x3
fond2   casier : 144x2 39x3 | 40x3
fond2   caisse : 48x2 | 41x100
kermes  rayon  : 103x4
kermes  livres : 41x80
kermes  caisse : 95x4 29x2
kermes  hasard : 124x2 | 110x2
relais  rayon  : 81x6
relais  livres : 76x1
relais  pot    : 125x2
rivets  livres : 228x1
rivets  casier : 384x1 41x6
rivets  pot    : 272x2
visavis livres : 86x2 | 80x1
zero    livres : 436x1 325x1
zero    pot    : 126x2 | 71x2
zero    casier : 74x1
zero    coffre : 99x1 41x28
avant   livres : 73x1
avant   hasard : 125x1 | 81x2
eglise  hasard : 284x2 | 71x3 | 117x2
peage   hasard : 124x2 | 81x2 | 41x12
pasenc  hasard : 126x1 | 271x2
rivets  hasard : 126x2 | 284x1
zero    hasard : 273x1 | 71x1
neufcent hasard : 124x2 | 41x7
bunker  hasard : 276x1 | 284x1
relais  hasard : 124x3
avant   pot    : 40x1
";
 static string KindOf(MapObject o)=>o.Pid>>24!=0?null:Kinds.Where(k=>k.Value.Contains(o.Pid)).Select(k=>k.Key).FirstOrDefault();
 static (int pid,int n)[] Read(string s)=>s.Split(new[]{' '},StringSplitOptions.RemoveEmptyEntries).Select(z=>z.Split('x')).Select(z=>(int.Parse(z[0]),int.Parse(z[1]))).ToArray();
 public static void Fill(FalloutMap m,string map){ var t=new Town{M=m}; int all=0,full=0; var next=new Dictionary<string,int>(); var lines=List.Split('\n').Select(l=>l.Trim()).Where(l=>l.StartsWith(map.ToLowerInvariant()+" ")).ToDictionary(l=>l.Split(':')[0].Split(new[]{' '},StringSplitOptions.RemoveEmptyEntries)[1],l=>l.Split(':')[1].Split('|').Select(Read).ToArray());
  for(int e=0;e<3;e++) foreach(var o in m.Objects[e].Where(o=>o.Tile>=0).OrderBy(o=>o.Tile).ThenBy(o=>o.Pid).ToList()){ string k=KindOf(o); if(k==null) continue; all++; bool luck=o.ScriptIndex==829; if(o.Inventory.Count>0||(!luck&&(o.ScriptIndex>=0||o.Sid!=-1))){ full++; continue; } if(luck) k="hasard";
   if(!lines.TryGetValue(k,out var sets)) continue; next.TryGetValue(k,out int i); if(i>=sets.Length) continue; next[k]=i+1; full++;
   foreach(var (pid,n) in sets[i]){ if(!T.Db.TryGet(pid,out _)){ Console.WriteLine("CONTENU objet inconnu "+pid); continue; } t.Item(o,pid,n); } }
  Console.WriteLine($"contenu {map} : {full} conteneurs sur {all}"+(full*2<all?"   CONTENU insuffisant":"")); }
}
