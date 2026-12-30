using System; using System.IO; using System.Linq; using System.Collections.Generic; using UnityEngine; using OFFalloutEditor;
/// The ways in and out of each outdoor map. The maps are built on DESERT3, a random encounter, whose orange exit grids run all around the edge.
/// A town of the game (the Den, Klamath, Modoc) only has them where a road leaves it: the others are taken away here. What stopped the player
/// behind them, a ring of unseen blocks (scenery 344), belongs to DESERT3 and stays, so the edge is closed everywhere else.
public static class Gates {
 public class Out { public char Side; public int X,Y,In; public string To; public int AX,AY,Turn; }   // the patch on that side of the map (Left, Right, Top, Bottom), centred on X,Y; to the world map, or to AX,AY of the map To
 public class Place { public int SX,SY,Turn,CX,CY; public Out[] Outs; }             // where one arrives from the world map, and where the car stands
 static Out World(char side,int x,int y)=>new Out{Side=side,X=x,Y=y}; static Out Way(char side,int x,int y,string to,int ax,int ay,int turn,int inside=0)=>new Out{Side=side,X=x,Y=y,To=to,AX=ax,AY=ay,Turn=turn,In=inside};
 static Place P(int sx,int sy,int turn,int cx,int cy,params Out[] outs)=>new Place{SX=sx,SY=sy,Turn=turn,CX=cx,CY=cy,Outs=outs};
 // The engine reads the number of the hex the player left by again while it loads the next map: if there is a grid on it there too, it takes
 // it for a new exit and forgets where to put him. So a grid never has the number of a grid of the map it leads to: Patch moves those hexes to the nearest number that is free there.
 public static readonly Dictionary<string,Place> Of=new Dictionary<string,Place>{
  {"BOULON2",P(56,103,1,54,106,World('L',43,104),World('R',145,97),Way('B',66,141,"RIVETS",104,53,3))},
  {"BONENT",P(57,103,1,66,104,World('L',43,104),World('R',145,97))},
  {"VISAVIS",P(57,103,1,55,97,World('L',43,104),Way('R',145,97,"ZERO",56,106,1))},
  {"PROVID",P(57,103,1,67,101,World('L',44,103),World('R',142,102),Way('T',112,45,"PASENC",92,134,0))},
  {"PEAGE",P(57,103,1,59,116,World('L',43,104),World('R',145,97))},
  {"RIVETS",P(102,138,0,104,128,World('B',93,154),Way('T',102,41,"BOULON2",74,126,0))},
  {"ZERO",P(55,116,0,59,108,World('B',42,130),Way('L',43,104,"VISAVIS",131,99,4,2))},
  {"PASENC",P(63,92,1,53,111,World('L',50,94),Way('B',84,150,"PROVID",112,57,3))},
  {"BUNKER",P(48,117,1,56,120,World('L',38,112))},
  {"NEUFCENT",P(60,98,1,66,104,World('L',47,99),World('R',145,96))},
  {"RELAIS",P(50,122,1,58,126,World('L',37,115),World('R',130,119))},
  {"AVANT",P(56,107,1,62,110,World('L',42,107),World('R',140,104))},
  {"EGLISE",P(52,113,1,56,118,World('L',40,110))},
  {"POSTE1",P(56,107,1,62,110,World('L',42,107),World('R',140,104))},
  {"POSTE2",P(52,113,1,56,118,World('L',40,110))},
  {"POSTE3",P(52,113,1,56,118,World('L',40,110))},
  {"POMPE",P(56,107,1,62,110,World('L',42,107),World('R',132,116))},
  {"CAMPKH",P(56,107,1,62,111,World('L',42,107))},
  {"CARRIE3",P(56,107,1,62,111,World('L',42,107))},
  {"SOURCE",P(56,111,1,61,117,World('L',42,111))},
  {"GUE",P(56,107,1,62,111,World('L',42,107))},
  {"CAMPOS",P(56,107,1,62,111,World('L',42,107))},
  {"HAMEAU",P(56,107,1,62,111,World('L',42,107))},
  {"SALTFRK",P(56,107,1,62,111,World('L',42,107))},
  {"FRERES",P(56,107,1,62,111,World('L',42,107))},
  {"COLONNE",P(56,107,1,65,112,World('L',42,107))},
  {"BALANCO",P(56,107,1,62,111,World('L',42,107))},
  {"METEO9",P(56,107,1,62,111,World('L',42,107))},
  {"DEUXPUI",P(56,107,1,62,111,World('L',42,107))},
  {"ARRETBU",P(56,107,1,62,111,World('L',42,107))},
  {"FOSSEPA",P(56,107,1,62,111,World('L',42,107))},
  {"NULPART",P(92,108,1,62,111,World('L',42,107))},
  {"RENCDOC",P(92,108,1,62,111,World('L',42,107))},
  {"MOTEL",P(50,118,1,56,117,World('L',37,114))},
  {"KERMES2",P(50,118,1,55,123,World('L',37,114))}};
 public static int Car(string map){ var p=Of[map]; return Town.H(p.CX,p.CY); }
 static string Key(string map)=>Path.GetFileNameWithoutExtension(map).ToUpperInvariant();
 static float Far(int a,int b){ MapScenePainter.HexCenter(a,out float ax,out float ay); MapScenePainter.HexCenter(b,out float bx,out float by); return (ax-bx)*(ax-bx)+(ay-by)*(ay-by); }
 // ---- the shape of the patches: those of the game's own towns, one for each side of the map. A trapezium several rows deep, its long side on the edge, its two short sides
 // slanting; each side has its own picture. Orange (ext2grd1 to 8) leads to the world map, green (exitgrd1 to 8) to another map of the same town.
 static readonly Dictionary<char,(string map,int x0,int y0,int x1,int y1)> Models=new Dictionary<char,(string,int,int,int,int)>{['L']=("BROKEN1.MAP",27,76,41,99),['R']=("KLADWTWN.MAP",133,117,145,137),['B']=("MODMAIN.MAP",35,129,60,145),['T']=("MODMAIN.MAP",126,45,153,57)};
 static Dictionary<string,int> looks;   // picture -> fid
 static int Look(string art){ if(looks==null){ looks=new Dictionary<string,int>(); foreach(string n in new[]{"BROKEN1.MAP","KLADWTWN.MAP","MODMAIN.MAP","DENBUS1.MAP","DENBUS2.MAP"}) foreach(var o in T.Map(n).Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid))) looks[Town.Art(o)]=o.Fid; } return looks[art]; }
 public static float X(int t){ MapScenePainter.HexCenter(t,out float x,out _); return x; } public static float Y(int t){ MapScenePainter.HexCenter(t,out _,out float y); return y; }
 /// The hexes of a patch: the model of that side, its outer row near the last hexes one can walk on, its middle at the given place, then that outer row again and again
 /// up to the edge of the map (Fabien: the zone goes right to the end of its side, with no strip of ground behind it).
 static List<(int tile,MapObject like)> Lay(Out w){ var (map,x0,y0,x1,y1)=Models[w.Side]; var model=T.Map(map).Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)&&BuildingGeometry.Hx(o.Tile)>=x0&&BuildingGeometry.Hx(o.Tile)<=x1&&BuildingGeometry.Hy(o.Tile)>=y0&&BuildingGeometry.Hy(o.Tile)<=y1).GroupBy(o=>o.Tile).Select(g=>g.First()).ToList();
  bool flat=w.Side=='T'||w.Side=='B'; Func<int,float> across=flat?Y:X, along=flat?X:Y; int at=Town.H(w.X,w.Y); bool low=across(at)<across(Town.H(97,97)); float line=across(w.Side=='L'?Town.H(44,103):w.Side=='R'?Town.H(145,97):w.Side=='T'?Town.H(101,40):Town.H(64,140)), push=flat?36:72; line+=low?-push:push;
  float mid=(model.Min(o=>along(o.Tile))+model.Max(o=>along(o.Tile)))/2; int first=model.OrderBy(o=>(low?1:-1)*across(o.Tile)).ThenBy(o=>Math.Abs(along(o.Tile)-mid)).First().Tile;
  int Move(int t,int dx,int dy)=>Town.H(BuildingGeometry.Hx(t)+dx,BuildingGeometry.Hy(t)+dy); var best=(d:float.MaxValue,dx:0,dy:0); int bx=w.X-BuildingGeometry.Hx(first), by=w.Y-BuildingGeometry.Hy(first);
  for(int dx=bx-14;dx<=bx+14;dx++) if((dx&1)==0) for(int dy=by-14;dy<=by+14;dy++){ int t=Move(first,dx,dy); float a=Math.Abs(across(t)-line)*3+Math.Abs(along(t)-(along(at)+along(first)-mid)); if(a<best.d) best=(a,dx,dy); }
  var made=model.Select(o=>(tile:Move(o.Tile,best.dx+w.In,best.dy),like:o)).ToList(); var taken=made.Select(z=>z.tile).ToHashSet();
  // Up to the edge. Left and right, the outer column again and again; top and bottom, where that would leave ragged sides, the straight pieces of DESERT3 itself, over the whole width of the patch.
  float lo=made.Min(z=>along(z.tile)), hi=made.Max(z=>along(z.tile)), far=low?made.Min(z=>across(z.tile)):made.Max(z=>across(z.tile));
  if(!flat){ var outer=made.Where(z=>Math.Abs(across(z.tile)-far)<50).ToList(); int d=w.Side=='L'?-1:1; for(int k=1;k<=4;k++) foreach(var z in outer){ int t=Move(z.tile,2*d*k,d*k); if(taken.Add(t)) made.Add((t,z.like)); } return made; }
  int up=w.Side=='T'?1:-1; foreach(var o in T.Map("DESERT3.MAP").Objects[0].Where(o=>o.Pid==(5<<24|(w.Side=='B'?18:19))&&o.Data[1]==-2&&along(o.Tile)>=lo&&along(o.Tile)<=hi)) foreach(int k in new[]{0,1}){ int t=Move(o.Tile,2*up*k,-3*up*k); if(taken.Add(t)) made.Add((t,o)); else made[made.FindIndex(z=>z.tile==t)]=(t,o); }
  return made; }
 /// Junktown (Fabien: two orange zones in each quarter, "les zones sont grandes et encombrées"): its maps come from Fallout 1 with one way to the world or none. These stand on the sides of the view, away from the houses.
 static readonly (int k,char side,int x,int y)[] more={(0,'R',154,85),(1,'R',144,141),(2,'L',57,71),(2,'R',155,120)};
 static List<(int tile,int pid,int fid,uint flags)> Side(char side,int cx,int cy){ var (map,x0,y0,x1,y1)=Models[side]; var model=T.Map(map).Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)&&BuildingGeometry.Hx(o.Tile)>=x0&&BuildingGeometry.Hx(o.Tile)<=x1&&BuildingGeometry.Hy(o.Tile)>=y0&&BuildingGeometry.Hy(o.Tile)<=y1).GroupBy(o=>o.Tile).Select(g=>g.First()).ToList();
  float mx=(model.Min(o=>X(o.Tile))+model.Max(o=>X(o.Tile)))/2,my=(model.Min(o=>Y(o.Tile))+model.Max(o=>Y(o.Tile)))/2; int mid=model.OrderBy(o=>Math.Abs(X(o.Tile)-mx)+Math.Abs(Y(o.Tile)-my)).First().Tile, dx=(cx-BuildingGeometry.Hx(mid))/2*2, dy=cy-BuildingGeometry.Hy(mid);
  var made=new Dictionary<int,(int,int,uint)>(); foreach(var o in model){ string art=Town.Art(o); made[Town.H(BuildingGeometry.Hx(o.Tile)+dx,BuildingGeometry.Hy(o.Tile)+dy)]=(o.Pid,Look("ext2grd"+art[art.Length-1]),(uint)o.Flags); } return made.Select(z=>(z.Key,z.Value.Item1,z.Value.Item2,z.Value.Item3)).ToList(); }
 public static void Junk(FalloutMap m,int k){ var b=CaveCheck.Blocked(m,0,T.Db); var walk=CaveCheck.Walk(m.EnteringTile,b); foreach(var w in more.Where(w=>w.k==k)){ int n=0,far=0; foreach(var (tile,pid,fid,flags) in Side(w.side,w.x,w.y)){ T.Db.TryGet(pid,out var p); var g=MapObjectFactory.CreateFromProto(m,p,tile,0,0,false); g.Fid=fid; g.Flags=(int)flags; g.Data[1]=-2; g.Data[2]=-1; g.Data[3]=0; g.Data[4]=-1; m.Objects[0].Add(g); n++; if(!walk.Contains(tile)) far++; }
   Console.WriteLine((far>n/3?"!!! ":"  ")+"depot"+(k+1)+" sortie "+w.side+" "+w.x+","+w.y+" : "+n+" cases, "+far+" hors d'atteinte"); } }
 /// The same in a game where the quarter was already visited: a grid made by a script leads nowhere in particular, and the engine then opens the plan of the town, whose button goes to the world map.
 public static string Enter(string name){ int k=Array.IndexOf(new[]{"DEPOT1","DEPOT2","DEPOT3"},name); if(k<0||Make.Dry) return ""; var sb=new System.Text.StringBuilder("   variable bo_way;\n"); foreach(var w in more.Where(w=>w.k==k)){ var all=Side(w.side,w.x,w.y); sb.Append("   if (tile_contains_pid_obj("+all[0].tile+", 0, "+all[0].pid+") == 0) then begin\n"); foreach(var z in all) sb.Append("      bo_way := create_object_sid("+z.pid+", "+z.tile+", 0, -1);\n      if (bo_way != 0) then metarule3(107, bo_way, "+z.fid+", 0);\n"); sb.Append("   end\n"); } return sb.ToString(); }
 /// Inside the patch: some of it on the left, on the right, above and below.
 static bool Within(int n,HashSet<int> zone){ float x=X(n),y=Y(n); bool l=false,r=false,u=false,d=false; foreach(int t in zone){ float dx=X(t)-x,dy=Y(t)-y; if(Math.Abs(dy)<20){ l|=dx<-40; r|=dx>40; } if(Math.Abs(dx)<20){ u|=dy<-40; d|=dy>40; } } return l&&r&&u&&d; }
 static List<MapObject> Patch(FalloutMap m,Out w){ var avoid=new HashSet<int>(); if(w.To!=null) foreach(var z in Of[w.To].Outs) avoid.UnionWith(Lay(z).Select(q=>q.tile));   // see the note above Of
  uint Floor(int t)=>m.Tiles[0][BuildingGeometry.SquareOf(BuildingGeometry.Hx(t),BuildingGeometry.Hy(t))]&0xFFFF; uint black=Floor(Town.H(20,40)); var made=new List<MapObject>();
  var lay=Lay(w); var used=lay.Select(z=>z.tile).ToHashSet();
  // a hex that has to be avoided leaves a hole in the colour: its neighbours carry the same picture, so that it is covered
  foreach(var (t0,o) in lay.ToList()) if(avoid.Contains(t0)) foreach(int n in HexLattice.Disc(t0,2)) if(!avoid.Contains(n)&&!used.Contains(n)&&Within(n,used)){ used.Add(n); lay.Add((n,o)); }
  foreach(var (t0,o) in lay){ int t=t0; if(avoid.Contains(t)){ t=Enumerable.Range(1,3).SelectMany(r=>HexLattice.Disc(t0,r)).FirstOrDefault(z=>!avoid.Contains(z)&&!used.Contains(z)); used.Add(t); } if(t==0||Floor(t)==black||!T.Db.TryGet(o.Pid,out var p)) continue; var g=MapObjectFactory.CreateFromProto(m,p,t,0,0,false); string art=Town.Art(o); g.Fid=Look((w.To==null?"ext2grd":"exitgrd")+art[art.Length-1]); g.Flags=o.Flags; g.Frame=o.Frame;
   g.Data[1]=w.To==null?-2:Number[w.To]; g.Data[2]=w.To==null?-1:Town.H(w.AX,w.AY); g.Data[3]=0; g.Data[4]=w.To==null?-1:w.Turn; m.Objects[0].Add(g); made.Add(g); } return made; }
 /// Takes the whole orange ring away and lays the patches at the end of the roads. Run before Fabien's retouches, which have the last word.
 public static void Apply(FalloutMap m,string map){ if(!Of.TryGetValue(Key(map),out var p)) return; var all=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).ToList(); int n=0;
  foreach(var o in all) m.RemoveObject(o); foreach(var w in p.Outs) n+=Patch(m,w).Count;
  // what a lot or a garden has laid beyond the painted ground
  uint Floor(int t)=>m.Tiles[0][BuildingGeometry.SquareOf(BuildingGeometry.Hx(t),BuildingGeometry.Hy(t))]&0xFFFF; uint black=Floor(Town.H(20,40));
  foreach(var o in m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24)==2&&Floor(o.Tile)==black&&!System.Text.RegularExpressions.Regex.IsMatch(Town.Art(o),"^(block|black|wallblk)")).ToList()) m.RemoveObject(o);
  m.EnteringTile=Town.H(p.SX,p.SY); m.EnteringElevation=0; m.EnteringRotation=p.Turn; Console.WriteLine($"acces {map}: {n} grilles en {p.Outs.Length} plaques, au lieu de {all.Count}"); }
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
  float l=X(Town.H(44,103)),r=X(Town.H(145,97)),u=Y(Town.H(101,40)),d=Y(Town.H(64,140)); if(l>r) (l,r)=(r,l); if(u>d) (u,d)=(d,u);
  var off=m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24)!=5&&(X(o.Tile)<l-20||X(o.Tile)>r+20||Y(o.Tile)<u-20||Y(o.Tile)>d+20)).Where(o=>!System.Text.RegularExpressions.Regex.IsMatch(Town.Art(o),"^(block|black|wallblk|weed|tree|bush|ro[ck]|grass|eggs)")).ToList(); if(off.Count>0) Console.WriteLine("  "+map+" objets hors de la carte "+off.Count+": "+string.Join(" ",off.GroupBy(Town.Art).Take(14).Select(z=>z.Key+"x"+z.Count()+"@"+S(z.First().Tile))));
  // for the test games "sorties" and "voiture": map, arrival, car, then one grid of each way out and where it leads
  if(!quiet&&Number.Count>0) File.AppendAllText("work/acces.txt",Key(map)+" "+Number[Key(map)]+" "+start+" "+Town.H(p.CX,p.CY)+string.Concat(p.Outs.Select(w=>{ int at=Town.H(w.X,w.Y); var o=grids.Where(z=>z.Data[1]==(w.To==null?-2:Number[w.To])).OrderBy(z=>Far(z.Tile,at)).First(); return " | "+o.Tile+" "+o.Data[1]+" "+o.Data[2]; }))+"\n");
  // nobody to talk to, nothing to open or read where one would leave the map by coming near
  var gate=grids.Select(o=>o.Tile).ToHashSet(); foreach(var o in m.Objects[0].Where(o=>o.Tile>=0&&(o.ObjectType==ObjectType.Critter||o.Pid>>24==0||(o.Pid>>24==2&&o.ScriptIndex>=0)||o.Pid==(2<<24|383)||o.Pid==(2<<24|450)))) if(HexLattice.Disc(o.Tile,o.ObjectType==ObjectType.Critter?3:2).Append(o.Tile).Any(gate.Contains)) Console.WriteLine("!!! "+map+" trop pres d'une sortie : "+Town.Art(o)+" "+S(o.Tile)+" script "+o.ScriptIndex);
  int car=Town.H(p.CX,p.CY); string why=Bad(m,car,b,walk,start); if(why==null){ Console.WriteLine("  "+map+" voiture "+S(car)+" bien placee"); return; }
  var ok=Enumerable.Range(1,14).SelectMany(r=>HexLattice.Disc(car,r)).Distinct().Where(t=>Bad(m,t,b,walk,start)==null).Take(8).Select(S); Console.WriteLine("!!! "+map+" voiture "+S(car)+": "+why+" ; libre : "+string.Join(" ",ok)); }
 /// ./build.sh acces [maps...] : the same checks on the maps already built, without building them again.
public static void Again(string[] names){ foreach(string l in File.ReadAllLines("work/acces.txt")){ var z=l.Split(' '); Number[z[0]]=int.Parse(z[1]); } var all=new Dictionary<string,FalloutMap>(); quiet=true;
  if(names.Length==4&&int.TryParse(names[1],out int cx)){ var one=T.Map(names[0]+".MAP"); Apply(one,names[0]); T.Shot(one,0,names[3],900,560,Town.H(cx,int.Parse(names[2])),0.8f); return; }   // CARTE x y image.png : a close view
  foreach(string n in names.Length>0?names:Of.Keys.ToArray()){ var m=T.Map(n+".MAP"); Apply(m,n); all[n]=m; Check(m,n); if(names.Length>0) T.Whole(m,0,"work/shots/acces_"+n+".png",1600,1000); } if(all.Count==Of.Count) Arrivals(all); }
 static bool quiet;   // checks only: the file for the test games is left as it is
 /// Whether somebody arriving on foot from the next map stands on free ground, beside the way back.
 public static void Arrivals(Dictionary<string,FalloutMap> maps){ foreach(var (from,p) in Of) foreach(var w in p.Outs.Where(w=>w.To!=null)){ var m=maps[w.To]; int at=Town.H(w.AX,w.AY); var b=CaveCheck.Blocked(m,0,T.Db); var walk=CaveCheck.Walk(m.EnteringTile,b); double back=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)&&o.Data[1]==Number[from]).Select(o=>Math.Sqrt(Far(o.Tile,at))/32).DefaultIfEmpty(99).Min();
   var there=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).Select(o=>o.Tile).ToHashSet(); int same=maps[from].Objects[0].Count(o=>PidUtil.IsExitGrid(o.Pid)&&o.Data[1]==Number[w.To]&&there.Contains(o.Tile)); if(same>0) Console.WriteLine($"!!! passage {from} -> {w.To}: {same} grilles ont le numero d'une grille de {w.To}");
   bool who=m.Objects[0].Any(o=>o.Tile==at&&o.ObjectType==ObjectType.Critter); Console.WriteLine($"{(walk.Contains(at)&&View(m).Contains(at)&&!who&&back>=3&&back<=16?"  ":"!!! ")}passage {from} -> {w.To} {w.AX},{w.AY}, retour a {back:0.0} cases{(walk.Contains(at)?"":", case prise")}{(who?", quelqu'un":"")}{(View(m).Contains(at)?"":", hors du cadre de defilement")}"); } }
}
