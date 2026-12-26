using System; using System.IO; using System.Linq; using System.Collections.Generic; using UnityEngine; using OFFalloutEditor;
/// The ways in and out of each outdoor map. The maps are built on DESERT3, a random encounter, whose orange exit grids run all around the edge.
/// A town of the game (the Den, Klamath, Modoc) only has them where a road leaves it: the others are taken away here. What stopped the player
/// behind them, a ring of unseen blocks (scenery 344), belongs to DESERT3 and stays, so the edge is closed everywhere else.
public static class Gates {
 public class Out { public int X,Y,N,In; public string To; public int AX,AY,Turn; }   // the N grids nearest to X,Y; to the world map, or to AX,AY of the map To
 public class Place { public int SX,SY,Turn,CX,CY; public Out[] Outs; }             // where one arrives from the world map, and where the car stands
 static Out World(int x,int y,int n)=>new Out{X=x,Y=y,N=n}; static Out Way(int x,int y,int n,string to,int ax,int ay,int turn,int inside=0)=>new Out{X=x,Y=y,N=n,To=to,AX=ax,AY=ay,Turn=turn,In=inside};
 static Place P(int sx,int sy,int turn,int cx,int cy,params Out[] outs)=>new Place{SX=sx,SY=sy,Turn=turn,CX=cx,CY=cy,Outs=outs};
 // The engine reads the number of the hex the player left by again while it loads the next map: if there is a grid on it there too, it takes
 // it for a new exit and forgets where to put him. So a grid never has the number of a grid of the map it leads to: those of the Zero stand two hexes further in.
 public static readonly Dictionary<string,Place> Of=new Dictionary<string,Place>{
  {"BOULON2",P(56,103,1,62,107,World(43,104,20),World(145,97,20),Way(72,143,16,"RIVETS",104,53,3))},
  {"BONENT",P(57,103,1,66,104,World(43,104,20),World(145,97,20))},
  {"VISAVIS",P(57,103,1,60,109,World(43,104,20),Way(145,97,20,"ZERO",56,106,1))},
  {"PROVID",P(57,103,1,63,105,World(44,103,16),World(142,102,16),Way(112,45,16,"PASENC",88,140,0))},
  {"PEAGE",P(57,103,1,59,116,World(43,104,20),World(145,97,20))},
  {"RIVETS",P(98,146,0,104,140,World(99,157,24),Way(102,41,22,"BOULON2",72,132,0))},
  {"ZERO",P(53,121,0,55,115,World(46,131,18),Way(43,104,20,"VISAVIS",133,99,4,2))},
  {"PASENC",P(63,92,1,52,107,World(50,94,18),Way(84,150,18,"PROVID",112,57,3))},
  {"BUNKER",P(48,117,1,56,120,World(34,118,20))},
  {"NEUFCENT",P(60,98,1,66,104,World(47,99,20),World(145,96,18))},
  {"RELAIS",P(50,122,1,58,126,World(35,124,24),World(130,119,20))},
  {"AVANT",P(56,107,1,62,110,World(42,107,20),World(140,104,20))},
  {"EGLISE",P(52,113,1,56,118,World(40,110,20))}};
 public static int Car(string map){ var p=Of[map]; return Town.H(p.CX,p.CY); }
 static string Key(string map)=>Path.GetFileNameWithoutExtension(map).ToUpperInvariant();
 static float Far(int a,int b){ MapScenePainter.HexCenter(a,out float ax,out float ay); MapScenePainter.HexCenter(b,out float bx,out float by); return (ax-bx)*(ax-bx)+(ay-by)*(ay-by); }
 /// Takes away every grid that is not at the end of a road, and sets where the others lead. Run before Fabien's retouches, which have the last word.
 public static void Apply(FalloutMap m,string map){ if(!Of.TryGetValue(Key(map),out var p)) return; var all=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).ToList(); var ring=all.Where(o=>o.Data[1]==-2).ToList(); var keep=new HashSet<MapObject>();
  foreach(var w in p.Outs){ int at=Town.H(w.X,w.Y); foreach(var o in ring.Where(o=>!keep.Contains(o)).OrderBy(o=>Far(o.Tile,at)).Take(w.N)){ keep.Add(o); if(w.In>0) o.Tile=Town.H(BuildingGeometry.Hx(o.Tile)+w.In,BuildingGeometry.Hy(o.Tile)); if(w.To!=null){ o.Data[1]=Number[w.To]; o.Data[2]=Town.H(w.AX,w.AY); o.Data[3]=0; o.Data[4]=w.Turn; } } }
  foreach(var o in all) if(!keep.Contains(o)) m.RemoveObject(o);
  // what a lot or a garden has laid beyond the painted ground
  uint Floor(int t)=>m.Tiles[0][BuildingGeometry.SquareOf(BuildingGeometry.Hx(t),BuildingGeometry.Hy(t))]&0xFFFF; uint black=Floor(Town.H(20,40));
  foreach(var o in m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24)==2&&Floor(o.Tile)==black&&!System.Text.RegularExpressions.Regex.IsMatch(Town.Art(o),"^(block|black|wallblk)")).ToList()) m.RemoveObject(o);
  m.EnteringTile=Town.H(p.SX,p.SY); m.EnteringElevation=0; m.EnteringRotation=p.Turn; Console.WriteLine($"acces {map}: {keep.Count} grilles gardees sur {all.Count}"); }
 public static readonly Dictionary<string,int> Number=new Dictionary<string,int>();
 // ---- the car, laid as the game's macro Create_Car does: a ring of unseen blocks, and the trunk
 static int Dir(int t,int r,int n=1){ int[,] d={{-1,199,200,201,1,-200},{-201,-1,200,1,-199,-200}}; for(int i=0;i<n;i++) t+=d[(t%200)&1,r]; return t; }
 static HashSet<int> Body(int hex,out int trunk){ var ring=new HashSet<int>(); int t=hex; foreach(var (r,n) in new[]{(1,2),(2,2),(3,2),(4,2),(5,1),(4,1),(5,1),(4,1),(5,3),(0,2),(1,1),(2,1),(1,1),(2,1)}) for(int i=0;i<n;i++){ t=Dir(t,r); ring.Add(t); } trunk=Dir(Dir(hex,5,2),4);
  ring.Add(hex); foreach(int n in ring.SelectMany(HexLattice.Ring1).Distinct().ToList()) if(!ring.Contains(n)){ var seen=new HashSet<int>{n}; var todo=new Queue<int>(seen); while(todo.Count>0&&seen.Count<60) foreach(int z in HexLattice.Ring1(todo.Dequeue())) if(!ring.Contains(z)&&seen.Add(z)) todo.Enqueue(z); if(seen.Count<60) ring.UnionWith(seen); }   // what the ring encloses is under the car
  return ring; }
 static string Bad(FalloutMap m,int hex,HashSet<int> blocked,HashSet<int> walk,int start){ var body=Body(hex,out int trunk); var round=new HashSet<int>(body.SelectMany(HexLattice.Ring1)); round.UnionWith(body); string S(int t)=>BuildingGeometry.Hx(t)+","+BuildingGeometry.Hy(t);
  if(round.Contains(start)) return "sur le point d'arrivee"; foreach(int t in body) if(blocked.Contains(t)||!walk.Contains(t)) return "case prise "+S(t);
  foreach(var o in m.Objects[0].Where(o=>o.Tile>=0&&round.Contains(o.Tile))){ if(PidUtil.IsExitGrid(o.Pid)) return "grille "+S(o.Tile); if(o.ObjectType==ObjectType.Critter) return "personnage "+Town.Art(o)+" "+S(o.Tile); if(BuildingTemplate.IsDoor(T.Db,o.Pid)) return "porte "+S(o.Tile); }
  var full=new HashSet<int>(blocked); full.UnionWith(body); var left=CaveCheck.Walk(start,full); if(left.Count<walk.Count-body.Count-2) return "ferme un passage ("+(walk.Count-body.Count-left.Count)+" cases)";
  if(!HexLattice.Ring1(trunk).Concat(body.SelectMany(HexLattice.Ring1)).Any(left.Contains)) return "coffre hors d'atteinte"; return null; }
 /// Scroll blockers (misc 12) frame the part of DESERT3 the view may be centred on, about nine hexes inside the edge. Somebody who arrives on that frame, or outside it,
 /// gets a screen that is not drawn again, or a view that cannot come back in.
 static HashSet<int> View(FalloutMap m)=>CaveCheck.Walk(Town.H(97,97),m.Objects[0].Where(o=>o.Pid==(5<<24|12)).Select(o=>o.Tile).ToHashSet());
 /// Every map once built and retouched: arrival, exits, edge, car. "!!!" on whatever is wrong, with the nearest place where the car would fit.
 public static void Check(FalloutMap m,string map){ if(!Of.TryGetValue(Key(map),out var p)) return; string S(int t)=>BuildingGeometry.Hx(t)+","+BuildingGeometry.Hy(t);
  var b=CaveCheck.Blocked(m,0,T.Db); foreach(var o in m.Objects[0].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); int start=m.EnteringTile; var walk=CaveCheck.Walk(start,b);
  if(b.Contains(start)||m.Objects[0].Any(o=>o.Tile==start&&o.ObjectType==ObjectType.Critter)) Console.WriteLine("!!! "+map+" arrivee prise "+S(start));
  var grids=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).ToList(); int lost=grids.Count(o=>!walk.Contains(o.Tile)); if(lost>0) Console.WriteLine("  "+map+" grilles hors d'atteinte "+lost+": "+string.Join(" ",grids.Where(o=>!walk.Contains(o.Tile)).Select(o=>S(o.Tile))));
  double near=grids.Where(o=>o.Data[1]==-2).Select(o=>Math.Sqrt(Far(o.Tile,start))/32).DefaultIfEmpty(99).Min(); Console.WriteLine($"  {map} arrivee {S(start)} a {near:0.0} cases d'une sortie"); if(!View(m).Contains(start)) Console.WriteLine("!!! "+map+" arrivee "+S(start)+" hors du cadre de defilement"); if(near<3||near>16) Console.WriteLine("!!! "+map+" arrivee trop pres ou trop loin de la sortie");
  uint Floor(int t)=>m.Tiles[0][BuildingGeometry.SquareOf(BuildingGeometry.Hx(t),BuildingGeometry.Hy(t))]&0xFFFF; uint black=Floor(Town.H(20,40)); var dark=walk.Where(t=>Floor(t)==black).ToList(); if(dark.Count>0) Console.WriteLine("  "+map+" cases noires accessibles "+dark.Count+": "+string.Join(" ",dark.Take(12).Select(S)));
  // The orange ring of DESERT3 is a rectangle on the screen: whatever stands beyond it cannot be reached, and is hardly seen.
  float X(int t){ MapScenePainter.HexCenter(t,out float ax,out _); return ax; } float Y(int t){ MapScenePainter.HexCenter(t,out _,out float ay); return ay; } float l=X(Town.H(44,103)),r=X(Town.H(145,97)),u=Y(Town.H(101,40)),d=Y(Town.H(64,140)); if(l>r) (l,r)=(r,l); if(u>d) (u,d)=(d,u);
  var off=m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24)!=5&&(X(o.Tile)<l-20||X(o.Tile)>r+20||Y(o.Tile)<u-20||Y(o.Tile)>d+20)).Where(o=>!System.Text.RegularExpressions.Regex.IsMatch(Town.Art(o),"^(block|black|wallblk|weed|tree|bush|ro[ck]|grass|eggs)")).ToList(); if(off.Count>0) Console.WriteLine("  "+map+" objets hors de la carte "+off.Count+": "+string.Join(" ",off.GroupBy(Town.Art).Take(14).Select(z=>z.Key+"x"+z.Count()+"@"+S(z.First().Tile))));
  // for the test games "sorties" and "voiture": map, arrival, car, then one grid of each way out and where it leads
  if(Number.Count>0) File.AppendAllText("work/acces.txt",Key(map)+" "+Number[Key(map)]+" "+start+" "+Town.H(p.CX,p.CY)+string.Concat(p.Outs.Select(w=>{ int at=Town.H(w.X,w.Y); var o=grids.Where(z=>z.Data[1]==(w.To==null?-2:Number[w.To])).OrderBy(z=>Far(z.Tile,at)).First(); return " | "+o.Tile+" "+o.Data[1]+" "+o.Data[2]; }))+"\n");
  int car=Town.H(p.CX,p.CY); string why=Bad(m,car,b,walk,start); if(why==null){ Console.WriteLine("  "+map+" voiture "+S(car)+" bien placee"); return; }
  var ok=Enumerable.Range(1,14).SelectMany(r=>HexLattice.Disc(car,r)).Distinct().Where(t=>Bad(m,t,b,walk,start)==null).Take(8).Select(S); Console.WriteLine("!!! "+map+" voiture "+S(car)+": "+why+" ; libre : "+string.Join(" ",ok)); }
 /// ./build.sh acces [maps...] : the same checks on the maps already built, without building them again.
 public static void Again(string[] names){ var all=new Dictionary<string,FalloutMap>(); foreach(string n in names.Length>0?names:Of.Keys.ToArray()){ var m=T.Map(n+".MAP"); m.EnteringTile=Town.H(Of[n].SX,Of[n].SY); all[n]=m; Check(m,n); } if(all.Count==Of.Count){ foreach(var (n,p) in Of) foreach(var w in p.Outs.Where(w=>w.To!=null)) Number[w.To]=all[n].Objects[0].First(o=>PidUtil.IsExitGrid(o.Pid)&&o.Data[1]>0).Data[1]; Arrivals(all); } }
 /// Whether somebody arriving on foot from the next map stands on free ground, beside the way back.
 public static void Arrivals(Dictionary<string,FalloutMap> maps){ foreach(var (from,p) in Of) foreach(var w in p.Outs.Where(w=>w.To!=null)){ var m=maps[w.To]; int at=Town.H(w.AX,w.AY); var b=CaveCheck.Blocked(m,0,T.Db); var walk=CaveCheck.Walk(m.EnteringTile,b); double back=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)&&o.Data[1]==Number[from]).Select(o=>Math.Sqrt(Far(o.Tile,at))/32).DefaultIfEmpty(99).Min();
   var there=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).Select(o=>o.Tile).ToHashSet(); int same=maps[from].Objects[0].Count(o=>PidUtil.IsExitGrid(o.Pid)&&o.Data[1]==Number[w.To]&&there.Contains(o.Tile)); if(same>0) Console.WriteLine($"!!! passage {from} -> {w.To}: {same} grilles ont le numero d'une grille de {w.To}");
   bool who=m.Objects[0].Any(o=>o.Tile==at&&o.ObjectType==ObjectType.Critter); Console.WriteLine($"{(walk.Contains(at)&&View(m).Contains(at)&&!who&&back>=3&&back<=16?"  ":"!!! ")}passage {from} -> {w.To} {w.AX},{w.AY}, retour a {back:0.0} cases{(walk.Contains(at)?"":", case prise")}{(who?", quelqu'un":"")}{(View(m).Contains(at)?"":", hors du cadre de defilement")}"); } }
}
