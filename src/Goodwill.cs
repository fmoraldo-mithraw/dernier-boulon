using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Bonne-Entente / Goodwill: a village where everything is tidy and nobody is left.
public static class Goodwill {
 static int H(int x,int y)=>Town.H(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 public static List<MapObject> Crosses=new List<MapObject>(), Mounds=new List<MapObject>();
 public static Town Build(){
  var kit=Prog.Kit; var plan=EncounterPlanner.Make(kit,new EncounterWish{Terrain="Desert",Map="DESERT3",Seed=11,Lots=0,Small=0,Woods=0,Rough=35}); plan.Start=H(60,104); plan.Trails=Quarters.Trails(new[]{(58,89,112,91),(58,89,61,106),(98,83,101,88),(94,89,97,108),(94,102,121,105)});
  void Wood(int x,int y,int r)=>plan.PaintWoods(Sq(x,y),r,true); Wood(70,56,3); Wood(150,96,3); Wood(144,120,3); Wood(66,142,2); Wood(96,48,3); Wood(100,152,3);
  EncounterPlan.Spot Lot(string label,int x,int y){ int s=Sq(x,y); var l=Prog.Kit.Lots.Concat(Prog.Kit.Small).First(z=>z.Label==label); return new EncounterPlan.Spot{Lot=l,X=s%100,Y=s/100}; }
  foreach(var (l,x,y) in new[]{("Garden, DESRT11",128,72),("Garden, COAST9 3",56,118),("Shed, DESRT11 1",70,132)}){ var sp=Lot(l,x,y); string why=plan.Problem(sp.Lot,sp.X,sp.Y); if(why!=null) Console.WriteLine("LOT "+why); plan.Lots.Add(sp); }
  var m=EncounterBuilder.Build(kit,plan,"BONENT.MAP",out string rep); var t=new Town{M=m}; t.Log.Add(rep); m.Name="BONENT.MAP";
  t.Clear(69,75,86,92); t.House("patched",70,76,82,88); t.Door(76,88); t.Door(82,82,false); t.S(680,79,77); t.S(680,79,79,1); t.S(4,74,82); t.S(663,72,83); t.Put(0,128,76,77);
  t.Clear(93,69,111,86); t.House("shack",94,70,106,82); t.Door(100,82); t.Door(94,76,false); t.S(681,98,71); t.S(681,98,73,1); t.S(681,103,71); t.S(681,103,73,1); t.S(627,103,77,0); t.Put(0,188,105,80); t.S(4,99,78); t.S(666,101,77);
  t.Clear(112,88,130,105); t.House("patched",113,89,125,101); t.Door(119,101); t.Door(113,95,false); t.S(680,121,90); t.S(680,121,92,1); t.S(683,115,90); t.S(3,117,97); t.S(663,115,98); t.Put(0,188,118,90);
  t.S(450,99,100); t.S(612,95,107,0,false);  // the well and the fire
  Hall(t);
  // one grave for each family, inside a wooden fence made like the graveyard of the Den (DENBUS2.MAP)
  int x0=79,x1=103,y0=112,y1=131; foreach(var o in m.Objects[0].Where(o=>{int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile);return (o.Pid>>24)==2&&x>=x0-1&&x<=x1+1&&y>=y0-1&&y<=y1+1;}).ToList()) m.RemoveObject(o);
  void F(int id,int x,int y){ if(y==y0&&x>=89&&x<=93) return; t.Put(3,id,x,y); }
  F(149,x0,y0); F(152,x1,y0); F(141,x0,y1); F(146,x1,y1); for(int x=x0+1;x<x1;x++){ F(x%2==0?151:150,x,y0); F(x%2==0?143:142,x,y1); } for(int y=y0+1;y<y1;y++){ F(y%2==0?144:145,x0,y); F(y%2==0?148:147,x1,y); }
  int n=0; foreach(var (y,xs) in new[]{(115,new[]{82,85,88,95,98,101}),(120,new[]{82,86,89,92,95,99}),(125,new[]{83,86,90,93,96,100})}) foreach(int x in xs){ int k=(x+y)%4; Mounds.Add(t.Put(0,344+k,x,y+1,0,false)); Crosses.Add(t.S(1013+(x*3+y)%4,x,y)); n++; } t.Log.Add("graves "+n);
  foreach(var (id,x,y) in new[]{(945,81,114),(946,87,113),(947,97,114),(946,101,119),(947,84,123),(945,91,118),(947,98,124),(946,81,129),(947,89,129),(945,95,130),(946,102,129),(947,76,120),(946,107,124)}) if(!CaveCheck.Blocked(m,0,T.Db).Contains(H(x,y))) t.S(id,x,y);
  foreach(var (id,x,y) in new[]{(102,83,117),(105,92,115),(108,97,118),(103,87,122),(102,94,123),(105,85,129),(110,99,128),(103,92,129),(126,101,123)}) t.S(id,x,y,0,false);
  m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[8]);
  return t; }
 /// The village's dining hall: one long table for everybody, straight along the walls, and a wooden chair at every place.
 static void Hall(Town t){ t.Clear(71,91,94,109); t.House("shack",72,92,92,106); t.Door(82,106); t.Door(72,99,false); t.Door(92,99);
  foreach(int x in new[]{77,81,85}) t.S(494,x+1,99);
  for(int x=76;x<=88;x+=2){ t.S(666,x,97,0,false); t.S(663,x,101,0,false); }
  t.S(682,75,94); t.S(2323,79,93); t.S(2061,84,94); t.S(2062,86,94); t.S(220,90,94); t.S(5,74,104);
  foreach(var (x,y) in new[]{(78,99),(86,99)}) t.S(141,x,y,0,false); }
 public static void Run(){ Prog.Learn(); var t=Build(); foreach(var l in t.Log) Console.WriteLine(l); Grid.Shot(t.M,0,"shots/be.png",1900,1200,H(98,102),0.75f,false,10); Grid.Shot(t.M,0,"shots/hall.png",1300,800,H(83,99),1.3f,false,5); Grid.Shot(t.M,0,"shots/ber.png",1900,1200,H(98,102),0.75f,true,50); }
}
