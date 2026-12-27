using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// The hidden vault, on the plans of the first Vault 13 (V13_ORIG.MAP), with the overseer's seat of the vault of Vault City.
public static class VaultBuild {
 public static MapObject Door47;
 static int X(MapObject o)=>BuildingGeometry.Hx(o.Tile); static int Y(MapObject o)=>BuildingGeometry.Hy(o.Tile); static bool Is(MapObject o,int type,params int[] ids)=>(o.Pid>>24)==type&&ids.Contains(o.Pid&0xffffff); static int H(int x,int y)=>Town.H(x,y);
 /// Where the player stands after the lift, on each level.
 public static readonly int[] Lift={H(95,72),H(95,114),H(88,88)};
 public static MapObject LadderUp, Cabinet, Console_; public static List<MapObject> Lifts, Hats, Stock; public static int Gate;
 static void Swap(FalloutMap m,int e,int from,int to){ foreach(var o in m.Objects[e].Where(o=>Is(o,2,from))){ T.Db.TryGet(2<<24|to,out var p); o.Pid=p.Pid; o.Fid=p.Fid; } }
 public static Town Build(){
  var m=T.Map("V13_ORIG.MAP"); var t=new Town{M=m}; m.Name="ABRI47.MAP"; m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[12]); m.LocalVars.Clear();
  foreach(var list in m.Objects) foreach(var o in list.ToList()){ if((o.Pid>>24)==1||(o.Pid>>24)==0&&T.Db.TryGet(o.Pid,out var p)&&p.SubtypeName!="Container"){ m.RemoveObject(o); continue; } o.Inventory.Clear(); o.Sid=-1; o.ScriptIndex=-1; }
  foreach(var s in m.Scripts) s.Clear();
  // no numbers of the other vault on the doors
  for(int e=0;e<3;e++){ Swap(m,e,22,18); Swap(m,e,23,19); Swap(m,e,8,1931); }
  // nor on the great door (173, drawn with v13secr2): the Restoration Project has the same drawing with no 13 on it, v13secd1. Its own prototype is a way out to another map, so the door keeps its prototype and only takes the drawing.
  foreach(int door in new[]{2055,2056}) if(Door47==null&&T.Db.TryGet(2<<24|door,out var plain)&&T.Art.ResolveObjectArt(plain.Fid).ToLowerInvariant().Contains("v13secd1")){ Door47=m.Objects[0].FirstOrDefault(o=>Is(o,2,173)); if(Door47!=null) Door47.Fid=2<<24|Drawn.Door; }  // the 47, cut into the steel the way the 13 was (Drawn.cs)
  foreach(var o in m.Objects[0].Where(o=>Is(o,5,12)&&X(o)>=98&&X(o)<=108&&Y(o)>=78&&Y(o)<=112).ToList()) m.RemoveObject(o); // the view must follow through the gate
  for(int e=0;e<3;e++) foreach(var o in m.Objects[e].Where(o=>Is(o,2,1293)).ToList()) m.RemoveObject(o); // the game's own lift would lead elsewhere
  Lifts=new List<MapObject>(); for(int e=0;e<3;e++) Lifts.AddRange(m.Objects[e].Where(o=>Is(o,2,421)||Is(o,2,55,56)&&Math.Abs(X(o)-X(m.Objects[e].First(d=>Is(d,2,421))))<8));
  // the command room
  t.E=2; int n=t.CopyBox("VCTYVLT.MAP",2,130,95,146,118,130,95,o=>Is(o,2,553,554,1468)); if(n!=3) throw new Exception("command room "+n); Console_=m.Objects[2].First(o=>Is(o,2,553)); foreach(var o in m.Objects[2].Where(o=>Is(o,2,553,554)).ToList()) SceneryBlockers.AddFor(m,o,T.Db,T.Art);
  Cabinet=m.Objects[2].First(o=>Is(o,0,134)&&Y(o)==104); t.Item(Cabinet,Dsl.Items.TryGetValue("DOSSIER",out int f)?f:448,1);
  void Loot(int id,int x,int y,params (int pid,int n)[] what){ var c=m.Objects[2].First(o=>(o.Pid&0xffffff)==id&&(o.Pid>>24)==0&&X(o)==x&&Y(o)==y); foreach(var w in what) t.Item(c,w.pid,w.n); }
  // The storeroom: arms, ammunition, armor and what one needs to outlive the end of the world. Everything there is locked (BOMAGAS), but for Vasseur's cabinet, which has its own key.
  Stock=new List<MapObject>(); void Store(int id,int x,int y,params (int pid,int n)[] what){ Loot(id,x,y,what); Stock.Add(m.Objects[2].First(o=>(o.Pid&0xffffff)==id&&(o.Pid>>24)==0&&X(o)==x&&Y(o)==y)); }
  Store(132,102,102,(1,1),(2,1),(41,23)); Store(132,100,102,(9,1),(94,1)); Store(132,98,102,(10,1),(236,1),(284,1)); Store(134,102,106,(48,3),(109,3),(41,60)); Store(128,95,102,(29,4),(30,2),(95,4)); Store(128,93,102,(34,2),(25,3));
  Store(130,94,108,(47,1),(40,4)); Store(130,92,108,(230,1),(126,4),(79,6),(127,1)); Store(128,107,102,(226,4),(227,3),(106,6)); Store(128,111,102,(91,1),(144,1),(125,2)); Store(130,114,104,(16,1),(38,3));
  Hats=new List<MapObject>(); foreach(var (id,x,y) in new[]{(401,122,123),(402,124,122),(403,120,130),(401,122,132),(402,124,134),(178,126,124)}) { if(CaveCheck.Blocked(m,2,T.Db).Contains(H(x,y))) { Console.WriteLine("  hat box blocked "+x+","+y); continue; } Hats.Add(t.S(id,x,y)); }
  // the cave before the gate: the ladder to the rats' tunnels is the only way out. The Vault lies under Last Bolt, so no exit grid leads to the world map from here.
  foreach(var o in m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).ToList()) m.RemoveObject(o);
  t.E=0; LadderUp=t.S(139,95,111,0); 
  foreach(var (x,y) in new[]{(88,109),(104,106),(79,111),(100,113)}) t.S(141,x,y,0,false);
  Gate=H(103,102); m.EnteringTile=H(100,111); m.EnteringElevation=0;
  return t; }
 public static void Run(string[] a){ var t=Build(); foreach(var l in t.Log) Console.WriteLine(l); Shots(t); }
 public static void Shots(Town t){ Grid.Shot(t.M,0,"shots/v0.png",1900,1100,H(103,85),0.85f,false,5); Grid.Shot(t.M,1,"shots/v1.png",1900,1100,H(96,108),0.85f,false,5); Grid.Shot(t.M,2,"shots/v2.png",2500,1300,H(101,107),0.85f,false,5); }
}
public static class VaultProbe { public static void Run(){} }
