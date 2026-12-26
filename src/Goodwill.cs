using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Bonne-Entente / Goodwill: a village where everything is tidy and nobody is left.
public static class Goodwill {
 static int H(int x,int y)=>Town.H(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 public static List<MapObject> Crosses=new List<MapObject>(), Mounds=new List<MapObject>();
 public static Town Build(){
  var kit=Prog.Kit; var plan=EncounterPlanner.Make(kit,new EncounterWish{Terrain="Desert",Map="DESERT3",Seed=11,Lots=0,Small=0,Woods=0,Rough=25}); plan.Start=H(60,104);
  // One old street, as in the other villages of its means: every door on its north kerb, the graveyard across it.
  plan.Streets.Add((kit.Streets.Kinds().FirstOrDefault(k=>kit.Streets.Best(k,0).Worn),Sq(40,103),Sq(158,103)));
  void Wood(int x,int y,int r)=>plan.PaintWoods(Sq(x,y),r,true); Wood(70,56,3); Wood(150,96,3); Wood(144,120,3); Wood(66,142,2); Wood(96,48,3); Wood(100,152,3);
  EncounterPlan.Spot Lot(string label,int x,int y){ int s=Sq(x,y); var l=Prog.Kit.Lots.Concat(Prog.Kit.Small).First(z=>z.Label==label); return new EncounterPlan.Spot{Lot=l,X=s%100,Y=s/100}; }
  foreach(var (l,x,y) in new[]{("Garden, DESRT11",128,72),("Garden, COAST9 3",56,118),("Shed, DESRT11 1",70,132)}){ var sp=Lot(l,x,y); string why=plan.Problem(sp.Lot,sp.X,sp.Y); if(why!=null) Console.WriteLine("LOT "+why); plan.Lots.Add(sp); }
  var m=EncounterBuilder.Build(kit,plan,"BONENT.MAP",out string rep); var t=new Town{M=m}; t.Log.Add(rep); m.Name="BONENT.MAP";
  t.Clear(59,83,74,97); t.House("patched",60,84,72,96); t.Door(66,96); t.S(680,69,85); t.S(680,69,87,1); t.S(4,64,90); t.S(663,62,91); t.Put(0,128,66,85);
  t.Clear(101,83,116,97); t.House("shack",102,84,114,96); t.Door(108,96); t.S(681,106,85); t.S(681,106,87,1); t.S(681,111,85); t.S(681,111,87,1); t.S(627,111,91,0); t.Put(0,188,104,85); t.S(4,107,92); t.S(666,109,91);
  t.Clear(119,83,134,97); t.House("patched",120,84,132,96); t.Door(126,96); t.S(680,128,85); t.S(680,128,87,1); t.S(683,122,85); t.S(3,124,92); t.S(663,122,93); t.Put(0,188,125,85);
  t.S(450,110,117); t.S(612,112,122,0,false);  // the well and the fire, beside the graveyard
  Hall(t);
  // one grave for each family, inside a wooden fence made like the graveyard of the Den (DENBUS2.MAP)
  int x0=79,x1=103,y0=113,y1=132; foreach(var o in m.Objects[0].Where(o=>{int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile);return (o.Pid>>24)==2&&x>=x0-1&&x<=x1+1&&y>=y0-1&&y<=y1+1;}).ToList()) m.RemoveObject(o);
  void F(int id,int x,int y){ if(y==y0&&x>=89&&x<=93) return; t.Put(3,id,x,y); }
  F(149,x0,y0); F(152,x1,y0); F(141,x0,y1); F(146,x1,y1); for(int x=x0+1;x<x1;x++){ F(x%2==0?151:150,x,y0); F(x%2==0?143:142,x,y1); } for(int y=y0+1;y<y1;y++){ F(y%2==0?144:145,x0,y); F(y%2==0?148:147,x1,y); }
  int n=0; foreach(var (y,xs) in new[]{(116,new[]{82,85,88,95,98,101}),(121,new[]{82,86,89,92,95,99}),(126,new[]{83,86,90,93,96,100})}) foreach(int x in xs){ int k=(x+y)%4; Mounds.Add(t.Put(0,344+k,x,y+1,0,false)); Crosses.Add(t.S(1013+(x*3+y)%4,x,y)); n++; } t.Log.Add("graves "+n);
  foreach(var (id,x,y) in new[]{(945,81,115),(946,87,114),(947,97,115),(946,101,120),(947,84,124),(945,91,119),(947,98,125),(946,81,130),(947,89,130),(945,95,131),(946,102,130),(947,76,121),(946,107,125)}) if(!CaveCheck.Blocked(m,0,T.Db).Contains(H(x,y))) t.S(id,x,y);
  foreach(var (id,x,y) in new[]{(102,83,118),(105,92,116),(108,97,119),(103,87,123),(102,94,124),(105,85,130),(110,99,129),(103,92,130),(126,101,124)}) t.S(id,x,y,0,false);
  m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[8]);
  return t; }
 /// The village's dining hall: one long table for everybody, straight along the walls, and a wooden chair at every place.
 static void Hall(Town t){ t.Clear(75,81,98,97); t.House("shack",76,82,96,96); t.Door(86,96);
  foreach(int x in new[]{81,85,89}) t.S(494,x+1,89);
  for(int x=80;x<=92;x+=2){ t.S(666,x,87,0,false); t.S(663,x,91,0,false); }
  t.S(682,79,84); t.S(2323,83,83); t.S(2061,88,84); t.S(2062,90,84); t.S(220,94,84); t.S(5,78,94);
  foreach(var (x,y) in new[]{(82,89),(90,89)}) t.S(141,x,y,0,false); }
 public static void Run(){ Prog.Learn(); var t=Build(); foreach(var l in t.Log) Console.WriteLine(l); Grid.Shot(t.M,0,"shots/be.png",1900,1200,H(98,102),0.75f,false,10); Grid.Shot(t.M,0,"shots/hall.png",1300,800,H(87,89),1.3f,false,5); Grid.Shot(t.M,0,"shots/ber.png",1900,1200,H(98,102),0.75f,true,50); }
}
