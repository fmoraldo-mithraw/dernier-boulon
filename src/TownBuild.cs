using System; using System.IO; using System.Linq; using System.Collections.Generic; using UnityEngine; using OFFalloutEditor;
public static partial class TownBuild {
 static int H(int x,int y)=>Town.H(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 public static string Street=null;
 public static void Run(string[] a){ var t=Outside(); Cellar(t); Gallery(t); foreach(var l in t.Log) Console.WriteLine(l); Grid.Shot(t.M,0,"shots/town.png",1900,1200,H(99,100),0.75f,true,10); Grid.Shot(t.M,0,"shots/town_in.png",1900,1200,H(99,100),0.75f,false,10); Grid.Shot(t.M,1,"shots/cellar.png",1000,640,H(106,100),1.0f,false,5); Grid.Shot(t.M,2,"shots/gallery.png",1500,1000,H(99,95),0.6f,false,10); Grid.Shot(t.M,0,"shots/mayor.png",620,480,H(70,91),1.2f,false,2); Grid.Shot(t.M,0,"shots/dorm.png",700,480,H(88,120),1.2f,false,2); Grid.Shot(t.M,0,"shots/nino.png",620,480,H(112,116),1.2f,false,2); Grid.Shot(t.M,0,"shots/fac.png",1150,760,H(118,87),1.1f,false,5); Grid.Shot(t.M,0,"shots/shop.png",1150,560,H(90,91),1.3f,false,2); }
 static EncounterPlan.Spot Lot(string label,int x,int y){ int s=Sq(x,y); var l=Prog.Kit.Lots.Concat(Prog.Kit.Small).First(z=>z.Label==label); return new EncounterPlan.Spot{Lot=l,X=s%100,Y=s/100}; }
 public static Town Outside(){
  var kit=Prog.Kit; var plan=EncounterPlanner.Make(kit,new EncounterWish{Terrain="Desert",Map="DESERT3",Seed=4,Lots=0,Small=0,Woods=0,Rough=30});
  plan.Start=H(62,103);
  void Wood(int x,int y,int r)=>plan.PaintWoods(Sq(x,y),r,true);
  Wood(84,44,4); Wood(92,50,3); Wood(78,56,3); Wood(148,82,3); Wood(140,76,2); Wood(44,126,2); Wood(108,150,3); Wood(130,128,2);
  void Try(string label,int x,int y){ var sp=Lot(label,x,y); string why=plan.Problem(sp.Lot,sp.X,sp.Y); if(why!=null) Console.WriteLine("LOT "+label+" at "+x+","+y+": "+why); plan.Lots.Add(sp); }
  Try("Corral, DESERT6",58,116); Try("Garden, DESRT11",74,74); Try("Garden, COAST9 3",112,130); Try("Junk, DESERT7",136,92);
  Street=kit.Streets.Kinds().FirstOrDefault(k=>kit.Streets.Best(k,0).Worn); plan.Streets.Add((Street,Sq(40,103),Sq(158,103)));
  var m=EncounterBuilder.Build(kit,plan,"BOULON.MAP",out string rep); var t=new Town{M=m}; t.Log.Add(rep);
  t.Clear(104,76,133,99); t.House("ware",105,77,131,97); t.Door(113,97); t.Door(123,97); t.Door(131,87);
  Factory(t);
  t.Clear(83,84,100,99); t.House("brickworn",84,85,98,97); t.Door(91,97); t.Door(98,91,false); t.Door(87,97,false);
  Shop(t);
  t.Clear(63,84,78,99); t.House("patched",64,85,76,97); t.Door(70,97); t.Door(73,97,false); Mayor(t);
  t.Clear(80,115,98,128); t.House("shack",82,116,96,126); t.Door(89,116); t.Ways.Add((89,116,82,116,96,126)); t.Door(85,126,false); Dorm(t);
  t.Clear(106,111,120,124); t.House("patched",108,112,118,122); t.Door(112,112); t.Ways.Add((112,112,108,112,118,122)); t.Door(111,111,false); NinoHouse(t); Yard(t);
  // The Last Glass: a shack on the south kerb, its door on the street, furnished like the Harp of Gecko (counter, shelves, tables: GECKSETL.MAP).
  t.Clear(120,111,142,130); t.House("shack",121,112,139,128); t.Door(130,112); t.Ways.Add((130,112,121,112,139,128)); t.CopyBox("GECKSETL.MAP",0,114,94,128,108,124,114,o=>(o.Pid>>24)==2);   // no further east: the edge of the map is at 145
  return t; }
 static bool Block(MapObject o)=>o.Pid==(2<<24|67)||o.Pid==(2<<24|344)||o.Pid==(2<<24|128); static bool Is(MapObject o,int type,params int[] ids)=>(o.Pid>>24)==type&&ids.Contains(o.Pid&0xffffff);
 public static MapObject LadderDown;
 static void Factory(Town t){
  t.CopyBox("NEWR1.MAP",0,18,125,23,137,106,82,o=>Is(o,2,585,586,587,588,589)||Block(o));   // machine A : 21->109
  t.CopyBox("NEWR1.MAP",0,30,130,35,143,114,82,o=>Is(o,2,585,586,587,588,589)||Block(o));  // machine B : 33->117
  t.S(331,124,88); t.S(656,128,80);
  foreach(int x in new[]{111,117,121}) { t.Put(0,157,x,78); t.Put(0,158,x,78); }
  t.S(194,114,78); LadderDown=t.S(583,123,83,0,false);
  t.S(572,129,91); t.S(2324,129,91,1,false);
  t.S(5,130,84); t.S(398,130,86); t.S(396,129,84); t.S(5,110,79); t.S(6,108,78); t.S(222,106,83); t.S(275,107,95); t.S(1963,106,94);
  t.Put(0,188,124,78); t.Put(0,188,125,78);
 }
 static void Shop(Town t){
  t.CopyBox("MODINN.MAP",0,96,94,102,98,88,88,o=>Is(o,3,467,468,469,471,472,473,474,475,476,622));
  t.Put(0,151,93,86); t.Put(0,151,89,86); t.S(2323,96,88); t.S(222,85,87); t.S(2325,86,89); t.S(2061,85,89); t.S(2050,85,90); t.S(275,95,95); t.S(401,94,95); t.S(220,85,95);
 }
 static void Mayor(Town t){ t.S(680,74,86); t.S(680,74,88,1); t.S(682,66,87); t.Put(0,62,70,86); t.S(4,69,91); t.S(663,67,92); t.S(666,69,90); t.Put(0,128,72,87); t.S(2061,64,86); t.S(2063,65,95); }
 static void Dorm(Town t){ t.S(681,85,117); t.S(681,85,119,1); t.S(681,89,117); t.S(681,89,119,1); t.S(681,93,117); t.S(681,93,119,1); t.S(690,94,121); t.Put(0,188,95,117); t.Put(0,188,95,124); t.S(4,89,122); t.S(663,87,123); t.S(666,89,121); }
 static void NinoHouse(Town t){ t.S(680,116,113); t.S(680,116,115,1); t.S(683,110,113); t.S(3,111,118); t.S(663,109,119); t.S(206,113,113); Stash=t.Put(0,180,114,119); t.S(2062,108,112); }
 public static MapObject Stash;
 static void Yard(Town t){ t.S(298,76,128); t.S(292,82,98); t.S(292,100,110); t.S(292,121,110); t.S(2310,140,86); t.S(2311,136,83); t.S(2305,134,80); t.S(2304,142,92); t.S(399,133,82); t.S(398,133,84); t.S(396,135,91); }
 public static void Cellar(Town t){ t.E=1; t.M.EnsureElevation(1);
  var h=t.House("temple",91,91,121,109); var w=BuildingTemplates.DrawWall(t.M,1,T.Db,t.Styles.First(z=>z.Family=="temple"),H(107,92),H(107,108),t.Styles); t.Log.Add("inner "+w.Done+" "+w.Message);
  t.Door(107,101); t.E=0; }
 public static CaveBrush Caves;
 public static void Gallery(Town t){ Caves=CaveBrush.Learn(T.Vfs,T.Db,T.Art); foreach(var s in Caves.Styles) t.Log.Add("style "+s.Label); foreach(var m in Caves.Mouths) t.Log.Add("mouth "+m.Label+" src "+m.Source+" dir "+m.Dir+" way "+(m.Way==null?"-":(m.Way.Pid&0xffffff).ToString())+" sq "+m.Squares.Count);
  t.M.EnsureElevation(2); var plan=new CavePlan(); void P(int gx,int gy,int n)=>plan.PaintCells(gx,gy,n,CavePlan.Floor);
  P(9,9,2); P(8,9,1); P(7,9,1); P(6,9,2); P(6,8,1); P(6,7,1); P(7,6,2); P(9,7,1); P(10,7,1); P(10,8,1); P(11,7,2);P(12,8,1);P(12,9,1);P(12,10,2);
  var up=Caves.Mouths.First(m=>m.Way!=null&&T.Db.SubtypeOf(m.Way.Pid)==3); plan.PlaceEntrance(up,48,48);
  t.Log.Add("problems "+string.Join(";",plan.Problems())+" cut "+plan.CutOffCells());
  var style=Caves.Styles.First(s=>s.Maps.Contains("CAVE6")); int st; int es=t.M.EnteringTile,ee=t.M.EnteringElevation; t.Log.Add(CaveGenerator.Generate(t.M,2,T.Db,CaveGenerator.PrepareModules(Caves,style,T.Db),plan,7,Caves.Mouths,out st,T.Art)); t.M.EnteringTile=es; t.M.EnteringElevation=ee; t.Log.Add("cave start "+BuildingGeometry.Hx(st)+","+BuildingGeometry.Hy(st)); }
}
