using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// The three other sites of the program: Vis-a-Vis / Loggerheads, Providence, and the Tollhouse.
public static class Villages {
 public static MapObject Bounty, Board, Letters1, Letters2;
 static int H(int x,int y)=>Town.H(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 static Town Ground(string map,int seed,int sx,int sy,(int x,int y,int r)[] woods,(string label,int x,int y)[] lots,bool street,int second=0){
  var kit=Prog.Kit; var plan=EncounterPlanner.Make(kit,new EncounterWish{Terrain="Desert",Map="DESERT3",Seed=seed,Lots=0,Small=0,Woods=0,Rough=28}); plan.Start=H(sx,sy); foreach(var w in woods) plan.PaintWoods(Sq(w.x,w.y),w.r,true);
  foreach(var (label,x,y) in lots){ int s=Sq(x,y); var l=kit.Lots.Concat(kit.Small).First(z=>z.Label==label); string why=plan.Problem(l,s%100,s/100); if(why!=null) Console.WriteLine("LOT "+label+": "+why); plan.Lots.Add(new EncounterPlan.Spot{Lot=l,X=s%100,Y=s/100}); }
  if(street) plan.Streets.Add((TownBuild.Street,Sq(40,103),Sq(158,103))); if(second>0) plan.Streets.Add((TownBuild.Street,Sq(40,second),Sq(158,second)));
  var m=EncounterBuilder.Build(kit,plan,map,out string rep); m.Name=map; var t=new Town{M=m}; t.Log.Add(rep); m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[8]); return t; }
 static void House(Town t,string fam,int x0,int y0,int x1,int y1,int doorX,int doorY){ t.Clear(x0-1,y0-1,x1+2,y1+2); t.House(fam,x0,y0,x1,y1); if(doorY==y0&&fam=="brickworn") t.DoorAcross(doorX,y1,y0); else t.Door(doorX,doorY); if(doorY==y0||doorX==x0) t.Ways.Add((doorX,doorY,x0,y0,x1,y1)); }
 static void Fence(Town t,int x0,int x1,int y,int gap0,int gap1){ for(int x=x0;x<=x1;x++) if(x<gap0||x>gap1) t.Put(3,x%2==0?143:142,x,y); }

 public static Town VisAVis(){ var t=Ground("VISAVIS.MAP",21,58,103,new[]{(84,62,3),(84,144,3),(112,64,2),(112,142,2)},new[]{("Garden, DESRT11",100,70),("Garden, DESRT11",100,134),("Corral, DESRT11",138,80),("Corral, DESRT11",58,124),("Shed, DESRT11 1",124,74),("Shed, DESRT11 1",84,132)},true);   // the same woods and the same garden on each side of the road: they would hate to know
  // even numbers to the north, odd numbers to the south, with the same three houses on both sides
  House(t,"brickworn",70,84,82,96,76,96); House(t,"patched",90,84,102,96,96,96); House(t,"shack",110,84,122,96,116,96);
  House(t,"brickworn",70,113,82,125,76,113); House(t,"patched",90,113,102,125,96,113); House(t,"shack",110,113,122,125,116,113);   // doors on the road side
  foreach(int y in new[]{0,29}){ t.S(680,79,85+y); t.S(4,74,89+y); t.S(663,72,90+y); t.Put(0,128,75,85+y); t.S(681,97,85+y); t.S(681,97,87+y,1); t.S(683,100,85+y); t.S(3,97,91+y); t.S(681,119,85+y); t.S(4,113,91+y); t.S(666,114,90+y); t.Put(0,188,116,85+y); }
  Fence(t,64,128,103,93,98);
  foreach(var (id,x,y) in new[]{(98,0,0)}) {} foreach(var (id,x,y) in new[]{(82,72,102),(84,80,105),(278,88,102),(280,104,105),(85,112,102),(86,120,105),(279,100,102)}) t.S(id,x,y,0,false);
  t.S(398,86,105); t.S(396,107,101); t.S(298,136,97); t.S(292,86,98); t.S(292,106,109); Letters1=t.S(596,92,99); Letters2=t.S(596,92,108); t.S(383,132,103);
  return t; }

 public static Town Providence(){ var t=Ground("PROVID.MAP",33,50,103,new[]{(66,60,3),(150,100,4),(50,120,2),(100,158,3)},new[]{("Garden, DESRT11",76,70),("Garden, COAST9 3",98,118),("Garden, DESERT9",90,142),("Garden, COAST9 1",118,140)},false);   // gardens everywhere: nobody here has ever had to eat them
  // Paved lanes as in Vault City: the avenue, a lane in front of the southern row (an adobe door only fits a front wall), two lanes that join them, and the walk up to the hall.
  t.Paths((28,100,158,105),(64,126,129,131),(64,106,69,125),(124,106,129,125),(102,90,107,99));   // the kerb runs along the front walls: a door opens on the lane
  // the hall of merit
  House(t,"plaster",92,68,118,88,105,88); t.S(198,105,71); t.S(199,101,73); foreach(int y in new[]{77,80,83}) foreach(int x in new[]{97,101,109,113}) t.S(200,x,y); foreach(var (x,y) in new[]{(99,71),(111,71)}) t.S(141,x,y,0,false);
  House(t,"adobe",70,84,84,98,77,98); t.CopyBox("MODINN.MAP",0,96,94,102,98,74,90,o=>(o.Pid>>24)==3&&new[]{467,468,469,471,472,473,474,475,476,622}.Contains(o.Pid&0xffffff)); t.Put(0,151,81,85); t.Put(0,151,77,85); t.S(2323,81,91); t.S(222,72,86);
  House(t,"adobe",124,86,138,98,131,98); t.S(377,129,94,0,false); t.S(2319,129,87); t.S(2319,134,87); t.S(1904,131,91); t.S(248,136,88); t.Put(0,128,135,91);   // the town hall: the mayor behind the big desk
  House(t,"adobe",72,112,86,124,79,124); t.S(681,82,113); t.S(681,82,115,1); t.S(681,77,113); t.S(681,77,115,1); t.S(4,79,119); t.S(663,78,120);
  t.S(1416,112,95); House(t,"adobe",110,113,122,125,116,125); t.S(680,119,114); t.S(680,119,116,1); t.S(682,112,115); t.S(616,115,114); t.S(619,116,114); t.S(4,115,120); t.S(666,116,119); foreach(var (id,x,y) in new[]{(292,90,96),(292,121,111),(292,68,96),(3,99,94),(200,108,93)}) t.S(id,x,y);  // the avenue of Merit
  Bounty=t.S(1820,102,115); foreach(var (id,x,y) in new[]{(401,98,115),(402,99,117),(178,106,115),(222,105,117),(403,107,114)}) t.S(id,x,y); foreach(var (id,x,y) in new[]{(117,100,118),(118,103,119)}) t.S(id,x,y,0,false); t.S(141,102,116,0,false); t.S(450,95,94);
  t.S(286,60,113); t.S(206,55,116,0,false); t.S(612,58,117,0,false); t.S(298,104,60);
  return t; }

 public static Town Tollhouse(){ var t=Ground("PEAGE.MAP",47,56,103,new[]{(70,60,3),(140,70,3),(150,130,3),(62,132,2)},new[]{("Tent, DESERT7 2",90,80),("Tent, DESERT5",78,76),("Junk, DESERT7",126,86),("Corral, DESERT6",96,140),("Tent, DESRT10 1",104,66),("Tent, DESERT4",118,62),("Tent, DESRT10 4",94,60),("Junk, COAST9",136,78),("Shed, DESRT11 1",84,124)},true);
  House(t,"ware",96,112,112,126,102,112); t.S(2313,104,115); t.S(39,104,117); t.S(5,99,114); t.S(222,109,114); t.S(396,98,122); t.Put(0,188,110,118); t.Put(0,197,107,113); t.S(4,102,121); t.S(663,101,122);
  // Two of these tents overlapped: the walls of the second went when the first was laid, its roof stayed in the air (Fabien). The slabs of the first are those of the same tent at the Funfair.
  for(int y=64;y<=74;y+=2) for(int x=90;x<=106;x+=2) if(y>64||x<=96){ int i=Sq(x,y); t.M.Tiles[0][i]=t.M.Tiles[0][i]&0xFFFF|0x10000; }
  // the barrier across the road
  for(int y=92;y<=113;y++) if(y<101||y>104) t.Put(3,y%2==0?144:145,84,y); t.S(1,85,100); t.S(1,85,106); t.S(398,83,99); t.S(396,83,107); t.S(286,82,98); t.S(323,72,92); t.S(326,120,100);
  t.S(612,92,92,0,false); t.S(401,95,88); t.S(402,97,90); t.S(178,99,88); Board=t.S(596,88,98); t.S(141,98,107);   // the post, for the third reminder
  return t; }
 public static void Run(){ Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); int i=0; foreach(var t in new[]{VisAVis(),Providence(),Tollhouse()}){ foreach(var l in t.Log.Where(l=>l.Contains("False")||l.StartsWith("LOT"))) Console.WriteLine(l); Grid.Shot(t.M,0,"shots/n"+(i++)+".png",1900,1200,H(98,102),0.75f,false,10); } }
}
