using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// The second zones of the towns (the Rivets, the Zero, the Not-Yets) and the bunker of the Brotherhood of Steel.
public static partial class Quarters {
 static int H(int x,int y)=>Town.H(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 /// The kind of street of the next Ground, among those of ./build.sh streets; null for the old road of the valley. A place gets the ways it can afford: the highway for the towns along it, narrow worn streets for the ghouls' suburb, the paved lanes of Vault City (Town.Paths) for Providence, bare ground for the Not-Yets.
 static string Kind=null;
 /// Trodden earth for the poorest places: lanes of bare sand between rough ground (hexes x0,y0,x1,y1). Set before Ground, which uses it once.
 static (int x0,int y0,int x1,int y1)[] Trail=null;
 public static HashSet<int> Trails((int x0,int y0,int x1,int y1)[] lanes){ var set=new HashSet<int>(); foreach(var l in lanes) for(int y=l.y0;y<=l.y1;y++) for(int x=l.x0;x<=l.x1;x++) set.Add(Sq(x,y)); return set; }
 static Town Ground(string map,int seed,int sx,int sy,(int x,int y,int r)[] woods,(string label,int x,int y)[] lots,params (int x0,int y0,int x1,int y1)[] streets){
  var kit=Prog.Kit; var plan=EncounterPlanner.Make(kit,new EncounterWish{Terrain="Desert",Map="DESERT3",Seed=seed,Lots=0,Small=0,Woods=0,Rough=Trail!=null?35:28}); plan.Start=H(sx,sy); if(Trail!=null){ plan.Trails=Trails(Trail); Trail=null; } foreach(var w in woods) plan.PaintWoods(Sq(w.x,w.y),w.r,true);
  foreach(var (label,x,y) in lots){ int s=Sq(x,y); var l=kit.Lots.Concat(kit.Small).First(z=>z.Label==label); string why=plan.Problem(l,s%100,s/100); if(why!=null) Console.WriteLine("LOT "+map+" "+label+": "+why); plan.Lots.Add(new EncounterPlan.Spot{Lot=l,X=s%100,Y=s/100}); }
  foreach(var s in streets) plan.Streets.Add((Kind??TownBuild.Street,Sq(s.x0,s.y0),Sq(s.x1,s.y1)));
  var m=EncounterBuilder.Build(kit,plan,map,out string rep); m.Name=map; var t=new Town{M=m}; t.Log.Add(rep); m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[8]); return t; }
 static void House(Town t,string fam,int x0,int y0,int x1,int y1,int doorX,int doorY){ t.Clear(x0-1,y0-1,x1+2,y1+2); t.House(fam,x0,y0,x1,y1); if(doorY==y0&&fam=="brickworn") t.DoorAcross(doorX,y1,y0); else t.Door(doorX,doorY); if(doorY==y0||doorX==x0) t.Ways.Add((doorX,doorY,x0,y0,x1,y1)); }
 /// Furniture against the two walls the player sees: the far one (y0) and the right one (x1).
 static void Fit(Town t,int x0,int y0,int x1,int y1,int kind){
  switch(kind){
   case 0: t.S(680,x1-3,y0); t.S(680,x1-3,y0+2,1); t.S(682,x0+2,y0); t.S(4,x0+5,y0+7); t.S(663,x0+4,y0+8); t.S(666,x0+5,y0+5,0,false); t.Put(0,128,x0+6,y0+2); break;       // a couple
   case 1: t.S(681,x1-3,y0); t.S(681,x1-3,y0+2,1); t.S(681,x1-7,y0); t.S(681,x1-7,y0+2,1); t.Put(0,188,x0+2,y0); t.S(3,x0+4,y0+7); t.S(663,x0+3,y0+8); break;                    // workers
   case 2: t.S(206,x1-3,y0+1); t.S(206,x0+4,y0+1);  t.S(2061,x0+2,y0+6); t.S(5,x0+7,y0+2); break;                                                                 // poor
   case 3: t.S(683,x0+3,y0+2); t.S(494,x0+7,y0+6); t.S(1299,x1-3,y0+2,0,false); t.S(1302,x1-5,y0+3,0,false); t.S(5,x1-2,y0+6); t.S(5,x1-2,y0+8); t.S(2323,x0+8,y0+1); break; } }   // butcher
 static void Fence(Town t,int x0,int x1,int y,int gap0,int gap1){ for(int x=x0;x<=x1;x++) if(x<gap0||x>gap1) t.Put(3,x%2==0?143:142,x,y); }
 static void Pen(Town t,int x0,int y0,int x1,int y1,int gate){ void F(int id,int x,int y)=>t.Put(3,id,x,y); F(149,x0,y0); F(152,x1,y0); F(141,x0,y1); F(146,x1,y1); for(int x=x0+1;x<x1;x++){ F(x%2==0?151:150,x,y0); if(Math.Abs(x-gate)>1) F(x%2==0?143:142,x,y1); } for(int y=y0+1;y<y1;y++){ F(y%2==0?144:145,x0,y); F(y%2==0?148:147,x1,y); } }
 /// The pieces of a bar counter (walls bar001 to bar010) and the unseen block behind them: what is taken from the Harp besides its furniture.
 /// The Harp's pin-up hangs on a partition that is not copied: without its wall it would float in the room.
 static bool Poster(MapObject o)=>Math.Abs(BuildingGeometry.Hx(o.Tile)-120)<=1&&Math.Abs(BuildingGeometry.Hy(o.Tile)-96)<=1;
 static bool Counter(MapObject o){ int id=o.Pid&0xffffff; return (o.Pid>>24)==3&&((id>=467&&id<=476)||id==622); }
 static void Many(Town t,bool block,params (int id,int x,int y)[] all){ foreach(var (id,x,y) in all) t.S(id,x,y,0,block); }

 // ---- Last Bolt: the workers' street
 public static List<MapObject> Holes=new List<MapObject>();
 public static Town Rivets(){ var t=Ground("RIVETS.MAP",51,100,46,new[]{(60,112,3),(136,60,3),(150,92,3),(64,74,2)},new[]{("2 tents, DESERT5",60,94),("Junk, COAST9",140,84),("Shed, DESRT11 1",130,76)},(100,40,100,160));   // those the factory has not housed yet
  House(t,"shack",74,56,88,68,88,62); Fit(t,74,56,88,68,1); House(t,"patched",74,74,88,86,88,80); Fit(t,74,74,88,86,0); House(t,"shack",74,92,88,104,88,98); Fit(t,74,92,88,104,1); House(t,"patched",74,110,88,122,88,116); Fit(t,74,110,88,122,2);
  House(t,"patched",112,56,126,68,112,62); Fit(t,112,56,126,68,3); House(t,"shack",112,76,126,88,112,82); Fit(t,112,76,126,88,0); House(t,"brickworn",112,96,126,108,112,102);
  // The Last Glass, the bar of Last Bolt: in the workers' quarter, last lot of the east row, its door on the street; counter, shelves and tables are those of the Harp of Gecko (GECKSETL.MAP). Main Street has no lot left: its map ends at the last house.
  House(t,"shack",112,110,125,124,112,117); t.CopyBox("GECKSETL.MAP",0,120,94,129,105,114,112,o=>((o.Pid>>24)==2&&!Poster(o)&&o.Pid!=(2<<24|94))||Counter(o)); t.S(94,120,110); Fit(t,112,96,126,108,2);
  // the graveyard, at the end of the street: many holes, and nobody in them
  Pen(t,72,128,90,142,81); foreach(var (x,y) in new[]{(75,131),(79,131),(83,131),(87,131),(77,136),(81,136),(85,136)}){ Holes.Add(t.Put(0,344+(x+y)%4,x,y+1,0,false)); t.S(1013+(x+y)%4,x,y); }
  Many(t,true,(298,94,48),(292,92,52),(292,108,84),(292,92,108),(292,108,118),(1,108,72),(396,91,90),(401,127,72),(402,128,74),(399,110,92),(5,111,71)); Many(t,false,(612,107,72),(105,70,90),(102,72,108),(108,110,130));
  Many(t,true,(383,118,132));
  // The lot of two tents is wider than the ground left of the houses: the pale one, half off the map, goes down to the empty corner.
  foreach(var o in t.M.Objects[0].Where(o=>o.Tile>=0&&((o.Pid>>24)==2||(o.Pid>>24)==3||(o.Pid>>24)==0)&&(o.Pid&0xffffff)!=344&&!Town.Art(o).StartsWith("black")).ToList()){ int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile); if(x>=44&&x<=59&&y>=78&&y<=97) o.Tile=H(x-2,y+32); }
  for(int x=42;x<=62;x+=2) for(int y=78;y<=98;y+=2){ int a=Sq(x,y),b=Sq(x-2,y+32); uint roof=t.M.Tiles[0][a]>>16; if((roof&0xFFF)<=1) continue; t.M.Tiles[0][b]=t.M.Tiles[0][b]&0xFFFF|roof<<16; t.M.Tiles[0][a]=t.M.Tiles[0][a]&0xFFFF|0x10000; }   // its roof goes with it
  return t; }

 // ---- Loggerheads: the dead end where the road stops
 public static Town Zero(){ var t=Ground("ZERO.MAP",61,48,107,new[]{(70,64,3),(136,84,3),(130,132,3),(60,140,2),(112,70,2)},new[]{("Junk, DESERT7",120,122),("Rocks and bones, DESERT5",76,136),("2 tents, DESERT5",100,72),("2 tents, COAST12",96,140),("Junk, COAST9",58,126),("Shed, DESRT11 1",126,72)},(40,103,110,103));   // no side, no house: tents
  House(t,"brickworn",60,84,72,96,66,96); Fit(t,60,84,72,96,1); House(t,"patched",80,84,92,96,86,96); Fit(t,80,84,92,96,2); House(t,"brickworn",60,113,72,125,66,113); Fit(t,60,113,72,125,1); House(t,"patched",80,113,92,125,86,113); Fit(t,80,113,92,125,2);
  House(t,"plaster",112,92,126,106,112,99); Fit(t,112,92,126,106,0);   // number zero, right across the road
  Fence(t,42,94,103,60,64); Pen(t,98,114,110,124,104); t.S(77,104,124);                 // the fence stops, and so does the quarrel; the slaver's pen
  Many(t,true,(298,52,97),(1,104,96),(396,100,111),(401,96,112),(292,106,92),(292,106,110)); Many(t,false,(612,106,103),(279,98,100),(82,96,106));
  return t; }

 // ---- Providence: behind the hill
 public static MapObject Bones, Hatch, ArmoryDoor; public static List<MapObject> Chests=new List<MapObject>();
 public static Town NotYets(){ Trail=new[]{(60,92,132,95),(100,85,103,91),(96,96,99,112),(96,104,117,107)}; var t=Ground("PASENC.MAP",71,88,142,new[]{(60,100,3),(146,92,3),(120,140,2),(80,58,2)},new[]{("2 tents, DESERT5",68,112),("Rocks and bones, DESERT8",112,124),("2 tents, COAST12",86,128),("Shed, DESRT11 1",80,70),("Junk, DESERT7",104,146)});   // nothing grows behind the hill
  House(t,"ware",94,70,110,84,102,84); Many(t,true,(222,97,73),(401,100,72),(402,103,72),(178,106,73),(403,107,77),(220,97,78));   // the reserve, shut for eleven years
  House(t,"shack",70,78,82,90,76,90); Fit(t,70,78,82,90,2); House(t,"shack",118,78,130,90,124,90); Fit(t,118,78,130,90,2); House(t,"patched",118,100,130,112,118,106); Fit(t,118,100,130,112,2);
  Bones=t.S(890,102,94,0,false); Many(t,true,(298,92,140),(450,86,112),(5,99,88),(398,107,88),(326,94,118)); Many(t,false,(612,96,104),(82,110,100),(84,84,100),(105,90,96));
  return t; }

 // ---- Nine Hundred: what the ghouls remember of a suburb
 public static Town NineHundred(){ Kind="Old side street, 3 wide, worn by sand";
  // Narrow old streets in a ring, as in a suburb: an arched adobe door only fits a front wall, so every row of houses has its own street.
  var t=Ground("NEUFCENT.MAP",91,48,98,new[]{(70,56,2),(140,72,3),(150,146,2),(56,150,2)},new[]{("Garden, DESRT11",140,74),("Garden, COAST8",80,108),("Garden, MOUNTN6",104,108),("2 tents, DESERT5",100,64)},(28,98,158,98),(42,134,126,134),(42,98,42,134),(126,98,126,134)); Kind=null;   // the sidewalk starts at the doors
  int n=0; foreach(var (x,y) in new[]{(64,80),(84,80),(104,80),(124,80),(48,116),(68,116),(88,116),(108,116)}){ bool north=y<100;
   // The Bicentennial takes the fourth lot of the north row: a deeper house, its door on the kerb, furnished like the Harp, the ghouls' own bar in Gecko.
   if(n==3){ House(t,"brickworn",118,70,138,92,128,92); Wall(t,118,76,138,76,"shack"); t.Door(124,76); t.CopyBox("GECKSETL.MAP",0,112,96,128,108,120,78,o=>((o.Pid>>24)==2&&!Poster(o)&&o.Pid!=(2<<24|94))||Counter(o));
    t.S(94,134,76); Many(t,true,(1000,132,73),(398,136,73),(401,122,72),(402,130,73),(402,128,72),(401,121,74),(401,127,74)); n++; continue; }   // the back room: crates, barrels, and the still the house whiskey comes from
   House(t,new[]{"brickworn","patched","brickworn","shack","patched","brickworn","shack","brickworn"}[n],x,y,x+12,y+12,x+6,y+12); Fit(t,x,y,x+12,y+12,n%4==3?1:0);
   if(n%3==0){ t.S(309,x+10,y+6); t.S(325,x+9,y+9); }
   n++; }
  Many(t,true,(292,81,93),(292,101,93),(292,121,93),(292,65,129),(292,85,129),(292,105,129),(2310,80,86),(2311,104,122),(450,134,106),(604,102,144),(1,106,146)); Many(t,false,(666,101,142),(666,103,142),(663,101,146),(663,103,146));   // the well and the barbecue: the first ones stood beyond the edge of the map
  return t; }

 // ---- the Brotherhood's bunker: a hut on the surface, two levels below, after the one of the Lost Hills
 public static readonly int[] Lift={H(100,93),H(101,89),H(101,89)}; public static List<MapObject> Lifts=new List<MapObject>(); public static MapObject Toaster;
 static void Wall(Town t,int x0,int y0,int x1,int y1,string family="base"){ var w=BuildingTemplates.DrawWall(t.M,t.E,T.Db,t.Styles.First(z=>z.Family==family),H(x0,y0),H(x1,y1),t.Styles); t.Log.Add("wall "+w.Done+" "+w.Message); }
 public static readonly (int,int,int)[] LiftOne={(160,92,72),(11,95,72),(11,98,72),(160,110,72),(2323,110,77),(2323,110,84),(604,106,81),(178,107,74),(604,95,80)}, LiftOneFlat={(184,101,73),(823,104,73),(666,94,78),(663,95,82)},
  LiftTwo={(160,92,72),(160,110,72),(604,95,80),(39,110,77),(39,110,80),(39,110,83)}, LiftTwoFlat={(184,101,73),(823,96,73),(823,106,73),(39,95,77)};
 public static readonly (int,int,int)[] Engines={(555,118,115),(656,127,114)};
 public static Town Bunker(){ Trail=new[]{(60,118,101,121),(98,97,101,121),(86,97,112,100),(74,91,77,100),(74,97,98,100),(102,118,123,121),(120,117,123,121)}; var t=Ground("BUNKER.MAP",81,60,120,new[]{(66,70,3),(146,100,3),(120,146,3),(56,96,2)},new[]{("2 tents, DESERT5",128,94),("Tent, DESERT7 1",84,64),("Corral, DESERT6",104,138),("Junk, DESERT7",112,128),("Shed, DESRT11 1",104,68),("Garden, DESRT11",140,72),("Garden, COAST8",62,112)});
  House(t,"base",92,82,108,96,100,96); Many(t,false,(141,100,90)); Lifts.Add(t.S(38,101,87)); t.S(286,87,116); Many(t,true,(292,88,100),(292,112,100),(401,111,90),(402,112,92),(396,90,92));
  // Tribute: the village that grew in the shade of the bunker and feeds it. Patched shacks, two small houses of worn brick, a pump, the gecko pen.
  House(t,"patched",116,104,128,116,122,116); t.S(612,132,102,0,false); Many(t,true,(234,130,103),(234,134,104),(398,136,100)); Fit(t,116,104,128,116,2); House(t,"patched",70,78,82,90,76,90); Fit(t,70,78,82,90,2);
  House(t,"brickworn",120,60,132,72,126,72); Fit(t,120,60,132,72,1); House(t,"brickworn",68,128,80,140,74,128); Fit(t,68,128,80,140,1);
  Pen(t,84,126,96,136,90); t.S(77,90,136); Many(t,true,(383,108,109),(157,95,99),(157,105,99),(527,80,112),(529,72,111),(530,71,110));
  foreach(var (wx,wy) in new[]{(80,112),(72,111)}) for(int x=wx-3;x<=wx+1;x++) for(int y=wy-1;y<=wy+1;y++) if(!(x==wx&&y==wy)&&!(x==71&&y==110)) t.S(67,x,y);   // the game rings each wagon with unseen blocks
  for(int e=1;e<=2;e++){ t.M.EnsureElevation(e); t.E=e; t.House("base",70,72,130,124); Wall(t,70,92,130,92); Wall(t,70,104,130,104); foreach(int x in new[]{90,112}){ Wall(t,x,72,x,92); Wall(t,x,104,x,124); } foreach(int x in new[]{80,101,121}){ t.Door(x,92); t.Door(x,104); } }
  // level 1: training, lift, armoury / bunks, mess hall, infirmary
  t.E=1; Lifts.Add(t.S(38,101,82));
  // the quartermaster's post, round the lift: consoles and emblem on the back wall, ammunition on the right, the guards' table on the left
  Many(t,true,LiftOne); Many(t,false,LiftOneFlat);
  ArmoryDoor=t.M.Objects[1].Where(o=>BuildingTemplate.IsDoor(t.Db,o.Pid)).OrderBy(o=>Math.Abs(BuildingGeometry.Hx(o.Tile)-121)+Math.Abs(BuildingGeometry.Hy(o.Tile)-92)).First();
  // Lockers and footlockers of the armoury, locked (their script locks them once): armour, weapons, ammunition.
  foreach(var (box,x,y,loot) in new[]{(188,114,74,new[]{(3,2),(39,60)}),(128,118,86,new[]{(17,2),(23,2),(36,200)}),(188,128,74,new[]{(15,2),(28,1),(39,60)}),(128,115,84,new[]{(12,2),(36,400)}),(128,117,80,new[]{(16,2),(24,2),(38,120)}),(128,122,79,new[]{(13,1),(14,8),(25,8),(26,6)}),(128,124,85,new[]{(40,10),(144,4),(17,1),(3,1)})}){ var o=t.Put(0,box,x,y); foreach(var (pid,n) in loot) t.Item(o,pid,n); Chests.Add(o); }
  Many(t,false,(533,78,80),(534,84,80)); Many(t,true,(542,74,75),(542,79,75),(543,87,80),(540,74,87));
  Many(t,true,(2321,118,74),(2321,124,74),(2323,127,80),(2323,127,86),(604,120,82),(401,114,88),(402,115,86),(178,114,76));
  foreach(var (x,y) in new[]{(75,105),(75,113),(87,105)}) t.S(190,x,y);   // none before the door
   Many(t,true,(616,88,110),(616,88,113),(619,88,116)); t.Put(0,188,73,120); t.Put(0,188,76,121); t.S(4,84,120); t.S(663,82,121);
  foreach(int x in new[]{96,102,108}) { t.S(604,x,113); foreach(int k in new[]{-1,1}){ t.S(666,x+k,111,0,false); t.S(663,x+k,115,0,false); } } Many(t,true,(682,93,107),(2320,104,106),(194,110,107),(5,92,121));
  Many(t,true,(591,118,109),(591,118,115),(15,126,109),(2323,127,117),(11,124,106)); t.Put(0,128,115,106);
  foreach(var (x,y) in new[]{(80,84),(101,84),(121,84),(80,114),(101,114),(121,114),(76,98),(90,98),(104,98),(118,98),(128,98)}) t.S(141,x,y,0,false);
  // level 2: archives, lift, council / relics, command, machines
  t.E=2; Lifts.Add(t.S(38,101,82)); Many(t,true,LiftTwo); Many(t,false,LiftTwoFlat);   // the waiting room of the Council
  foreach(int y in new[]{74,80,86}) foreach(int x in new[]{75,81}) t.S(2319,x,y); Many(t,true,(2322,88,79),(11,87,74),(604,86,88)); 
  t.S(376,120,82,0,false); Many(t,true,(39,117,87),(39,121,87),(39,125,87),(164,128,74),(164,114,74),(522,121,77),(526,121,82),(184,121,73));
  Many(t,true,(2320,73,111),(2320,85,106),(2323,88,110),(2323,88,117),(401,74,114),(402,75,116),(403,74,120),(178,84,120)); Toaster=t.S(1896,80,115);
  Many(t,true,(11,95,106),(12,109,109),(9,109,113),(11,105,106),(604,101,115)); foreach(int k in new[]{-3,0,3}) t.S(663,101+k,118,0,false); Many(t,true,Engines);   // whole machines: a big one of the game comes in pieces that show a cut edge when they stand alone
  Many(t,true,(656,122,108),(553,115,106),(1838,100,111),(823,105,105),(158,94,111),(159,108,118));
  foreach(var (x,y) in new[]{(80,84),(101,84),(121,84),(80,114),(101,114),(121,114),(76,98),(90,98),(104,98),(118,98),(128,98)}) t.S(141,x,y,0,false);
  for(int e=1;e<=2;e++) for(int i=0;i<t.M.Tiles[e].Length;i++) t.M.Tiles[e][i]=t.M.Tiles[e][i]&0xFFFF|0x10000;   // no roof under the ground
  t.E=0; return t; }
 static void Reach(Town t,params (int e,int from)[] levels){ foreach(var (e,from) in levels){ var b=CaveCheck.Blocked(t.M,e,T.Db); foreach(var o in t.M.Objects[e].Where(o=>BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); var w=new HashSet<int>(CaveCheck.Walk(from,b)); Console.WriteLine(t.M.Name+" e"+e+": "+w.Count+" hexes"); for(int y=50;y<146;y+=2){ var s=new System.Text.StringBuilder(y.ToString().PadLeft(4)+" "); for(int x=56;x<136;x+=1) s.Append(b.Contains(H(x,y))?'#':w.Contains(H(x,y))?'.':'?'); Console.WriteLine(s); } } }
 static void Shots(Town t,int e,string name,int x,int y){ Grid.Shot(t.M,e,"shots/"+name+".png",1900,1200,H(x,y),0.75f,false,10); }
 /// The Relay: an old station on the road from Lost Hills, where the Roadcutters open the Brotherhood's crates. Far from the valley.
 public static Town Relay(){ Kind=null; var t=Ground("RELAIS.MAP",97,60,110,new[]{(70,64,3),(140,80,3),(130,136,3),(60,140,2)},new[]{("Tent, DESRT10 4",98,90),("Tent, DESERT7 4",124,78),("Tent, DESRT10 1",100,76),("Junk, COAST9",124,112),("Junk, DESERT7",70,114),("Shed, DESRT11 1",136,98),("Rocks and bones, DESERT8",72,96)},(40,124,150,124));   // the old road they cut
  House(t,"patched",112,96,124,108,112,102); Fit(t,112,96,124,108,2); Pen(t,80,106,92,118,86); t.S(77,86,118); Many(t,true,(383,100,110));
  return t; }
 /// The forward post: two tents, crates, a fence across the caravan road.
  /// The camp of the Funfair: canvas, a ring, three posts in front of the benches, and what is left of the audience.
 public static MapObject FairKeg; public static readonly List<MapObject> FairSigns=new();
 /// The camp of the Funfair, drawn tight around one square (Fabien: the first one was "vague, tout a l'air trop espace"): a lane from the road, the sign, the shooting stand and the ring
 /// on the far side, the stage at the end of the lane, the chairs and the fire on the near side, the tents and the wagons closing it all round. Another file name than the first (KERMES.MAP): a visited map never changes.
 public static Town Fairground(){ Kind=null; Trail=new[]{(46,111,96,116),(88,106,112,121)}; var t=Ground("KERMES2.MAP",157,60,114,new[]{(98,80,3),(118,86,3),(124,138,3),(58,140,2)},FairLots);
  void Sign(int slot,int x,int y){ var o=t.S(1626,x,y,0,false); o.Fid=2<<24|slot; FairSigns.Add(o); }
  // the way in
  Sign(26,70,109); Many(t,true,(1,70,119),(1,79,109),(1,93,109),(1,79,118),(1,94,117),(1,111,107),(1,111,118),(527,64,124),(528,117,115));
  for(int x=56;x<=66;x++){ t.Put(3,x==56?149:x==66?152:x%2==0?151:150,x,108); t.Put(3,x==56?149:x==66?152:x%2==0?151:150,x,119); }   // the visitors go in one by one
  // the shooting stand: the counter, then the three posts (FairFolk)
  Sign(27,FairStand.x,FairStand.y); Many(t,true,(4,79,105),(398,83,105),(4,87,105),(398,91,105)); Many(t,false,(1321,Fair.Posts[0].x,Fair.Posts[0].y+3),(1324,Fair.Posts[1].x+1,Fair.Posts[1].y+3),(1322,Fair.Posts[2].x,Fair.Posts[2].y+3),(1328,86,94),(641,93,97),(642,73,101));
  // musical chairs: seven of them, and those who were too slow
  foreach(var (x,y) in new[]{(98,122),(101,121),(104,122),(105,125),(103,128),(99,128),(97,125)}) t.S(x<100?41:x>103?42:(y<124?39:40),x+1,y-4); Many(t,false,(1327,102,121),(642,102,120),(644,109,123),(643,94,123),(1325,96,118),(1329,108,117));
  // the ring
  Pen(t,98,92,110,104,104); Sign(28,FairRing.x,FairRing.y); Many(t,false,(1323,101,96),(1327,106,100),(1325,104,94),(82,107,96),(84,100,101),(644,108,94),(1326,102,107));
  // the fire where the troupe eats
  Many(t,true,(612,87,120)); Many(t,false,(82,84,122),(1326,89,123));
  FairKeg=t.S(396,Fair.PowderX,Fair.PowderY); Many(t,true,(178,71,121),(179,73,122),(403,79,121));
  return t; }
 public static readonly (int x,int y) FairStand=(77,98), FairRing=(95,106);
 static readonly (string,int,int)[] FairLots={("Tent, DESRT10 4",78,84),("Tent, DESERT7 4",122,104),("Tent, DESRT10 1",84,132),("Tent, MOUNTN4",98,132),("Junk, COAST9",116,126),("Shed, DESRT11 1",54,132)};
 /// Church-City: the church is the Abbey's own building (ABBEY.MAP of the Restoration Project), ground floor only: no stairs, no ladders,
 /// nobody of the Abbey. Canvas tents around it, a well; the blue police box stands where the altar was.
 public static Town Church(){ Kind=null; Trail=new[]{(52,112,132,115)};
  var t=Ground("EGLISE.MAP",113,60,113,new[]{(64,62,3),(146,96,3),(136,140,3),(48,144,2)},new[]{("Tent, DESERT7 1",58,92),("Tent, DESRT10 2",92,58),("Tent, DESERT5",116,58),("Tent, DESRT10 3",72,126),("Tent, MOUNTN4",96,130),("Tent, DESERT7 2",118,126),("Shed, DESRT11 1",56,134)});
  const int X0=66,Y0=64,X1=118,Y1=102,DX=8,DY=8; t.Clear(X0+DX-1,Y0+DY-1,X1+DX+1,Y1+DY+1);
  bool Stairs(MapObject o){ string a=Town.Art(o); return a.Contains("stway")||a.Contains("hole")||a.Contains("stair")||a.Contains("ladd")||a.Contains("ldr")||a.Contains("manh")||a.Contains("trap"); }
  t.CopyBox("ABBEY.MAP",0,X0,Y0,X1,Y1,X0+DX,Y0+DY,o=>((o.Pid>>24)==3||(o.Pid>>24)==2)&&!Stairs(o)&&o.Pid!=(2<<24|484));
  var abbey=T.Map("ABBEY.MAP"); for(int y=Y0&~1;y<=Y1;y+=2) for(int x=X0&~1;x<=114;x+=2) t.M.Tiles[0][Sq(x+DX,y+DY)]=abbey.Tiles[0][Sq(x,y)];   // floor and roof, up to the east wall: beyond it the Abbey's ground is in shadow
  for(int y=92;y<=108;y+=2) foreach(int x in new[]{74,76}) t.M.Tiles[0][BuildingGeometry.SquareOf(x,y)]=t.M.Tiles[0][BuildingGeometry.SquareOf(x,y)]&0xFFFF|0x10000;   // two rows of the roof of the house next door, which was not copied: they hung in the air (Fabien)
  t.S(658,114,83); Many(t,true,(383,86,120));
  return t; }
 /// The pumping station of the vault, under Harmony: where Protocol 9 was carried out, twenty-four years ago. Level 0: the ladder, the watchers' dormitory, the gas, the machine that
 /// still counts to sixty-one, the shaft. Level 1: the flooded gallery where the mold of the remedy has gone wild.
 public static MapObject StationUp, StationHole, StationLadder, StationNotes, StationMachine, Strain; public static int StationCave;
 public static Town Station(){ var t=Ground("STATION.MAP",131,100,118,new[]{(66,70,3)},new (string,int,int)[0]);
  foreach(var o in t.M.Objects[0].ToList()) t.M.RemoveObject(o); for(int i=0;i<t.M.Tiles[0].Length;i++) t.M.Tiles[0][i]=0x10001;
  t.E=0; t.House("vault",74,76,126,120); Wall(t,74,92,126,92); Wall(t,74,104,126,104); foreach(int x in new[]{92,110}) Wall(t,x,76,x,92); Wall(t,98,104,98,120);
  foreach(int x in new[]{82,101,119}) t.Door(x,92); foreach(int x in new[]{86,113}) t.Door(x,104);
  StationUp=t.S(139,118,105,0); 
  // the watchers' dormitory: three beds made, a desk, a basin, and Lucien
  foreach(int x in new[]{80,84}) t.S(680,x,77); t.S(206,86,82); t.Put(0,188,88,77); t.Put(0,188,90,77); StationNotes=t.S(604,80,82); Many(t,true,(53,82,84),(615,91,80),(309,90,83)); Many(t,false,(82,87,85),(279,80,87),(1250,88,83));
  // the gas: four tanks, one of them leaks
  foreach(int x in new[]{95,99,103,107}) t.S(555,x,79); Many(t,true,(835,98,83),(835,96,84),(835,98,85),(179,107,84),(178,107,82),(806,104,85)); Many(t,false,(985,99,84),(987,103,83),(84,98,86),(278,106,89));
  // the machine: it has kept its lights on
  StationMachine=t.S(633,117,77); Many(t,true,(161,112,76),(806,114,78),(161,120,76),(806,122,78),(424,123,78),(425,123,81),(606,116,84),(54,114,85),(53,118,85),(806,118,82),(806,121,82),(424,123,84)); Many(t,false,(82,120,86),(280,114,87),(987,123,87),(279,119,84),(1250,116,84));
  // the corridor
  Many(t,true,(425,86,94),(424,88,94),(606,115,95),(54,113,97),(75,121,101),(835,106,94),(835,104,94),(179,90,94),(803,96,92),(835,95,95),(179,124,95),(80,75,95),(178,108,94),(179,110,94)); Many(t,false,(83,96,99),(987,103,96),(279,88,97),(278,113,99),(82,82,100),(280,120,101));
  // the way in
  t.Put(0,188,102,106); t.Put(0,188,104,106); Many(t,true,(2321,107,106),(178,111,110),(179,111,112),(424,113,111),(806,121,111),(178,124,107),(425,124,110),(606,107,111),(54,105,112),(53,109,112),(835,102,109),(835,103,111)); Many(t,false,(82,113,114),(278,106,115),(279,119,113),(1250,115,112));
  // the shaft room: the pumps
  Many(t,true,(656,80,108),(806,90,106),(806,93,106),(835,96,110),(835,96,112),(179,95,107),(835,79,112),(806,86,108),(178,91,111),(835,84,107)); Many(t,false,(82,91,113),(987,89,109),(1250,82,115),(84,88,113),(985,86,115),(280,90,111));
  // the shaft
  StationHole=t.S(584,84,112,0,false);
  for(int i=0;i<t.M.Tiles[0].Length;i++) t.M.Tiles[0][i]=t.M.Tiles[0][i]&0xFFFF|0x10000;
  // level 1
  t.M.EnsureElevation(1); var plan=new CavePlan(); void P(int gx,int gy,int n)=>plan.PaintCells(gx,gy,n,CavePlan.Floor);
  P(5,9,2); P(6,8,1); P(7,8,1); P(8,7,2); P(9,6,1); P(10,6,1); P(8,9,1); P(8,10,1); P(9,11,2); P(11,10,1); P(12,9,1); P(12,8,1); P(12,6,3);
  var caves=TownBuild.Caves??(TownBuild.Caves=CaveBrush.Learn(T.Vfs,T.Db,T.Art)); var up=caves.Mouths.First(m=>m.Way!=null&&T.Db.SubtypeOf(m.Way.Pid)==3); plan.PlaceEntrance(up,30,48);
  var style=caves.Styles.First(z=>z.Maps.Contains("CAVE6")); int es=t.M.EnteringTile,ee=t.M.EnteringElevation; t.Log.Add(CaveGenerator.Generate(t.M,1,T.Db,CaveGenerator.PrepareModules(caves,style,T.Db),plan,11,caves.Mouths,out StationCave,T.Art)); t.M.EnteringTile=es; t.M.EnteringElevation=ee; t.Log.Add("cave start "+BuildingGeometry.Hx(StationCave)+","+BuildingGeometry.Hy(StationCave)+" "+string.Join(";",plan.Problems()));
  // the gallery: the mold has done very well, and so has what it feeds
  t.E=1; Many(t,false,(985,104,116),(987,98,113),(985,101,120),(84,108,117),(82,103,112),(83,122,84),(82,86,66),(84,79,55),(82,82,94),(888,97,117),(889,106,120),(888,110,113),(889,84,98),(888,78,84),(889,120,95),(888,134,84),(987,121,81),(985,109,72),(82,100,64),(84,92,58),(987,80,80),(83,86,54),(888,113,70),(889,95,62),(82,134,90),(84,86,99),(987,76,90)); Many(t,true,(835,107,112),(835,105,111),(178,99,110),(835,138,86)); Strain=t.S(888,103,118,0,false); t.E=0;
  StationLadder=t.M.Objects[1].First(o=>T.Db.SubtypeOf(o.Pid)==3); t.E=0; t.M.EnteringTile=H(118,108); t.M.EnteringElevation=0; return t; }
 public static void Look(){ Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var t=Station(); foreach(var l in t.Log) Console.WriteLine(l); Shots(t,0,"st0",100,98); int n=0; foreach(var (x,y) in new[]{(83,83),(101,84),(118,83),(84,98),(112,98),(86,112),(112,112)}) Grid.Shot(t.M,0,"shots/stz"+(n++)+".png",760,520,H(x,y),1.45f,false,50); Shots(t,1,"st1",100,98); Reach(t,(0,t.M.EnteringTile),(1,StationCave)); }
 /// A ruined level of the game (Vault 15, the military base), emptied: the walls, the rubble, the furniture and the edge of the view stay; the people, the loot, the scripts and the ways out do not.
 static int Take(Town t,int e,string map,int level){ t.M.EnsureElevation(e); t.E=e; var src=T.Map(map+".MAP"); for(int i=0;i<t.M.Tiles[e].Length;i++) t.M.Tiles[e][i]=src.Tiles[level][i]&0xFFFF|0x10000;
  int n=0; foreach(var o in src.Objects[level].OrderBy(o=>o.Id).ToList()){ if(o.Tile<0) continue; int kind=o.Pid>>24; bool box=kind==0&&T.Db.SubtypeOf(o.Pid)==1; if(kind==1||kind==0&&!box||kind==5&&PidUtil.IsExitGrid(o.Pid)||kind==2&&(T.Db.SubtypeOf(o.Pid)==1||T.Db.SubtypeOf(o.Pid)==3||T.Db.SubtypeOf(o.Pid)==4)) continue;
   var c=o.Clone(); c.Elevation=e; c.Id=t.M.AllocateObjectId(); c.Sid=-1; c.ScriptIndex=-1; c.Inventory.Clear(); t.M.Objects[e].Add(c); n++; } return n; }
 /// The parts of a level one can walk through, doors open: how many hexes, where, and one hex of each.
 static List<HashSet<int>> Parts(Town t,int e){ var b=CaveCheck.Blocked(t.M,e,T.Db); foreach(var o in t.M.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); var seen=new HashSet<int>(); var all=new List<HashSet<int>>(); foreach(var o in t.M.Objects[e].Where(o=>o.Tile>=0&&o.Pid>>24==2).Select(o=>o.Tile).Distinct()) foreach(int z in HexLattice.Ring1(o)) if(!b.Contains(z)&&!seen.Contains(z)){ var w=new HashSet<int>(CaveCheck.Walk(z,b)); seen.UnionWith(w); if(w.Count>40&&w.Count<20000) all.Add(w); } return all.OrderByDescending(w=>w.Count).ToList(); }
 public static void Ruins(){ var t=Ground("FOND1.MAP",141,100,98,new[]{(66,70,3)},new (string,int,int)[0]); Bare(t); foreach(var (e,m,l) in new[]{(0,"VAULT15",1),(1,"MBASE12",1),(2,"MBASE34",1),(0,"MBASE12",0),(1,"VAULT15",2),(2,"MBASE34",0)}){ foreach(var o in t.M.Objects[e].ToList()) t.M.RemoveObject(o); int n=Take(t,e,m,l); Console.WriteLine($"== {m} {l} : {n} objets"); foreach(var w in Parts(t,e)) Console.WriteLine($"   {w.Count} cases, x {w.Min(Hx)}-{w.Max(Hx)}, y {w.Min(Hy)}-{w.Max(Hy)}, par ex. {Hx(w.First())},{Hy(w.First())}"); } }
 /// Under the vault. Level 4: the dormitories of the nine hundred and fifty-seven. Level 5: the archives. Level 6: the pens.
 public static MapObject DeepRegister, DeepSeat; public static readonly List<MapObject> DeepLecterns=new(), DeepDown=new(), DeepUp=new(), DeepTubes=new();
 static void Bare(Town t){ foreach(var o in t.M.Objects[0].ToList()) t.M.RemoveObject(o); for(int i=0;i<t.M.Tiles[0].Length;i++) t.M.Tiles[0][i]=0x10001; }
 static void NoRoof(Town t,int e){ for(int i=0;i<t.M.Tiles[e].Length;i++) t.M.Tiles[e][i]=t.M.Tiles[e][i]&0xFFFF|0x10000; }
 public static readonly List<(MapObject o,string script)> DeepLogs=new(); public static readonly List<MapObject> DeepLifts=new(), DeepFrames=new(); public static readonly Dictionary<int,HashSet<int>> DeepRoom=new();
 static readonly Dictionary<int,Dictionary<int,int>> away=new();
 /// Distance in hexes, up to 60: every hex around one of them is numbered once.
 static int Away(int a,int b){ if(!away.TryGetValue(b,out var d)){ away[b]=d=new Dictionary<int,int>{[b]=0}; var q=new Queue<int>(); q.Enqueue(b); while(q.Count>0){ int z=q.Dequeue(); if(d[z]>=60) continue; foreach(int n in HexLattice.Ring1(z)) if(!d.ContainsKey(n)){ d[n]=d[z]+1; q.Enqueue(n); } } } return d.TryGetValue(a,out int v)?v:99; }
 static readonly int[] Frames={468,469,1684,1685,1686,1687};
 /// A lift of the ruins: the stub is what answers, its frame passes the click on; the hex where one steps out is the nearest one of a large part.
 static int LiftOf(Town t,int e,int key,int x,int y){ var stub=t.M.Objects[e].First(o=>o.Pid==(2<<24|1293)&&o.Tile==H(x,y)); DeepLifts.Add(stub); DeepFrames.AddRange(t.M.Objects[e].Where(o=>o!=stub&&Frames.Contains(o.Pid&0xffffff)&&o.Pid>>24==2&&Away(o.Tile,stub.Tile)<8));
  var part=Parts(t,e).Where(w=>w.Any(z=>Away(z,stub.Tile)<=8)).OrderByDescending(w=>w.Count).First(); DeepRoom[key]=part; var b=CaveCheck.Blocked(t.M,e,T.Db); 
  // on foot from the cabin, doors shut: the nearest hex as the crow flies was in the room behind the wall (Fabien, level 8)
  foreach(var o in t.M.Objects[e].Where(o=>o.Pid==(2<<24|470)&&Away(o.Tile,stub.Tile)<6)) b.Remove(o.Tile);
  var cabin=new[]{-1,-2,-3,197,198,-201,-202,-203}.Select(k=>stub.Tile+k).Where(z=>!b.Contains(z)).ToList(); var step=cabin.ToDictionary(z=>z,z=>0); var walk=new Queue<int>(cabin); while(walk.Count>0){ int z=walk.Dequeue(); if(step[z]>=30) continue; foreach(int n in HexLattice.Ring1(z)) if(!step.ContainsKey(n)&&!b.Contains(n)){ step[n]=step[z]+1; walk.Enqueue(n); } }
  if(cabin.Count==0) Console.WriteLine("!!! cabine sans case libre : niveau "+key); int at=step.Keys.Where(z=>step[z]>=3&&part.Contains(z)&&HexLattice.Ring1(z).Count(q=>!b.Contains(q))>=4).OrderBy(z=>step[z]).ThenBy(z=>z).First(); Depths.At[key]=at; return at; }
 static MapObject There(Town t,int e,int pid,int x,int y)=>t.M.Objects[e].First(o=>o.Pid==(2<<24|pid)&&o.Tile==H(x,y));
 static void Gone(Town t,int e,params (int pid,int x,int y)[] all){ foreach(var (pid,x,y) in all) t.M.RemoveObject(There(t,e,pid,x,y)); }
 public static Town Deep1(){ var t=Ground("FOND1.MAP",141,100,98,new[]{(66,70,3)},new (string,int,int)[0]); foreach(var o in t.M.Objects[0].ToList()) t.M.RemoveObject(o); DeepLogs.Clear(); DeepLifts.Clear(); DeepFrames.Clear();
  // level 4: the quarters. The same plan as Vault 15
  Take(t,0,"VAULT15",1); Gone(t,0,(803,74,124)); t.E=0; DeepRegister=t.S(803,74,124,0,false); DeepLogs.Add((There(t,0,814,69,111),"BOTERMA")); int start=LiftOf(t,0,4,95,114);
  // level 5: the barracks, and the control room where the reports were filed
  Take(t,1,"MBASE12",1); DeepLecterns.Clear(); foreach(var (p,x,y) in new[]{(806,140,79),(805,141,80),(805,141,82)}) { var o=There(t,1,p,x,y); if(y==80){ T.Db.TryGet(2<<24|815,out var lit); o.Fid=lit.Fid; DeepLecterns.Insert(0,o); } else DeepLecterns.Add(o); } t.E=1; DeepLogs.Add((t.S(632,81,100),"BOTERMB")); LiftOf(t,1,5,77,72);
  t.E=0; t.M.EnteringTile=start; t.M.EnteringElevation=0; return t; }
 public static MapObject Meeting;
 /// Level 6: the research department (Fabien: the floor of the military base, with its vats, was one that everybody knows). A floor of ours, in the walls of a Vault, that somebody still keeps clean:
 /// the corridor goes round a glass room, where the department has been in a meeting since March 14, 2096. A map of its own, so that a game already begun gets it too.
 public static Town Deep3(){ Kind=null; var t=Ground("LABO47.MAP",149,100,98,new[]{(66,70,3)},new (string,int,int)[0]); foreach(var o in t.M.Objects[0].ToList()) t.M.RemoveObject(o); t.E=0; const string W="oldvault";
  void Tile(int x,int y,int id)=>t.M.Tiles[0][Sq(x,y)]=(uint)id|0x10000;
  for(int y=0;y<200;y+=2) for(int x=0;x<200;x+=2) Tile(x,y,y/2%2==0&&x/2%2==1?71:70);   // rock all round
  t.House(W,66,72,134,126); Wall(t,66,84,134,84,W); Wall(t,66,114,134,114,W); foreach(int x in new[]{88,112}){ Wall(t,x,72,x,84,W); Wall(t,x,114,x,126,W); } Wall(t,120,84,120,114,W); t.House(W,90,90,112,108);
  // the floor of the other levels (Fabien: the first walls, clean and pale, "juraient trop avec les autres"): brown plates everywhere, a grating at the foot of the back walls
  for(int y=72;y<126;y+=2) for(int x=66;x<134;x+=2) Tile(x,y,18+(x/2+y/2)%2);
  foreach(var (gx0,gx1,gy) in new[]{(66,134,72),(66,134,84),(66,134,114),(90,112,90)}) for(int x=gx0;x<gx1;x+=2) Tile(x,gy,x/2%5==2?3352:3351);
  for(int x=64;x<138;x+=2){ Tile(x,126,70); Tile(x,128,70); }
  foreach(var (x,y) in new[]{(77,84),(100,84),(123,84),(70,114),(100,114),(123,114),(120,98),(112,98)}) t.Door(x,y);
  foreach(var (x,y) in new[]{(96,108),(104,108),(96,90),(104,90)}) t.Door(x,y,false);
  // the walls of level 4 are not all alike: crossed panels at the back of the rooms, vents along the corridors
  void Turn(MapObject o,int id){ T.Db.TryGet(3<<24|id,out var pr); o.Pid=pr.Pid; o.Fid=pr.Fid; } var bare=t.M.Objects[0].Where(o=>o.Pid==(3<<24|666)||o.Pid==(3<<24|670)).ToDictionary(o=>o.Tile,o=>o);
  foreach(int y in new[]{71,83,89,113,125}) for(int x=65;x<133;x++) if(bare.TryGetValue(H(x,y),out var wide)&&wide.Pid==(3<<24|666)&&bare.TryGetValue(H(x+1,y),out var thin)&&thin.Pid==(3<<24|670)){ int k=(x/2)%(y==71||y==89?6:7); var (w1,w2)=y==125?(666,670):y==71||y==89?(k is 1 or 2?(667,668):k==4?(669,670):(666,670)):k==2?(671,672):k==5?(673,674):(669,670); Turn(wide,w1); Turn(thin,w2); }
  var side=t.M.Objects[0].Where(o=>o.Pid==(3<<24|687)||o.Pid==(3<<24|685)).ToDictionary(o=>o.Tile,o=>o); foreach(int x in new[]{87,111,119,133}) for(int y=73;y<124;y++) if(y%10==7&&side.TryGetValue(H(x,y),out var one)&&one.Pid==(3<<24|687)&&side.TryGetValue(H(x,y+1),out var two)&&two.Pid==(3<<24|685)){ Turn(one,684); Turn(two,683); }
  // the rock comes up against the walls in front, as on the other levels
  for(int x=65;x<=134;x++) t.Put(3,x%2==1?new[]{225,227,229}[(x-65)/2%3]:new[]{226,228,224}[(x-66)/2%3],x,x%2==1?126:127,0,false); for(int y=72;y<=126;y++) t.Put(3,new[]{232,233,230,231}[(y+3)%4],64,y,0,false); t.Put(3,653,64,127,0,false);
  // the lift, in its own housing: the one of level 4
  t.CopyBox("VAULT15.MAP",1,93,109,101,116,73,95,o=>o.Pid>>24==3||o.Pid>>24==2); int start=LiftOf(t,0,6,75,100);
  // the operating room. A front wall hides six rows behind it: nothing stands there
  Many(t,true,(2321,72,73),(652,71,76),(594,79,76),(800,78,73),(619,85,73)); t.S(666,75,77,0,false);
  // the project office
  Many(t,true,(554,94,73),(554,97,73),(2320,103,73),(610,99,77)); DeepLogs.Add((t.S(815,109,76),"BOTERMC")); foreach(var (x,y) in new[]{(96,77),(102,77)}) t.S(663,x,y,0,false);
  // the break room: the machine, two tables, and the intern who went for the coffees
  Many(t,true,(194,117,73),(2320,123,73),(608,118,77),(608,126,77)); foreach(var (x,y) in new[]{(115,77),(122,77)}) t.S(663,x,y,0,false); DeepLogs.Add((t.S(633,132,76),"BOTERMD"));
  // where the department slept, when it slept
  foreach(int x in new[]{75,80}) t.S(681,x,116); t.Put(0,188,86,116); t.Put(0,188,86,119);
  // the washrooms
  Many(t,true,(307,93,115),(307,96,115),(619,104,115),(619,107,115)); Many(t,false,(894,110,116),(894,110,119));
  // the stores
  foreach(int x in new[]{115,129}) t.S(2321,x,115); Many(t,true,(2323,132,117)); t.Put(0,128,121,118);
  // the tanks: number 2 is the one that cracked
  Many(t,true,(2002,126,88),(556,126,96),(2002,126,104),(163,132,87),(163,132,102),(815,131,94)); Many(t,false,(2307,123,99),(2329,125,100));
  // the meeting
  Many(t,true,(608,98,97),(608,104,97)); foreach(var (x,y) in new[]{(97,94),(105,94),(98,99),(104,99)}) t.S(y<97?666:663,x,y,0,false); foreach(int x in new[]{96,107}) t.S(789,x,91,0,false);
  // the corridors: a stretcher that was on its way, chairs for whoever was waiting to be told
  Many(t,true,(595,84,86),(1230,115,104)); foreach(int y in new[]{99,101,104}) t.S(663,87,y,0,false);
  foreach(var (p,x,y) in new[]{(278,67,86),(279,132,112),(82,86,112),(280,118,86),(278,67,124),(83,109,120),(279,88,73)}) t.S(p,x,y,0,false);
  foreach(var (x,y) in new[]{(77,78),(100,78),(123,78),(77,120),(100,120),(123,120),(84,88),(100,87),(116,99),(84,106),(100,111),(127,92),(127,106),(101,99),(75,102)}) t.S(141,x,y,0,false);
  for(int i=0;i<t.M.Tiles[0].Length;i++) t.M.Tiles[0][i]=t.M.Tiles[0][i]&0xFFFF|0x10000;
  DeepRoom[6]=Parts(t,0).OrderByDescending(w=>w.Count).First(w=>w.Contains(start)); t.M.EnteringTile=start; t.M.EnteringElevation=0; foreach(var l in t.Log.Where(l=>l.StartsWith("wall")||l.StartsWith("door")||l.StartsWith("window"))) Console.WriteLine("labo "+l); return t; }
 public static List<int> DeepSpots=new();
 /// Level 7: the corridors where the reports were rehearsed before they were sent; a street of Last Bolt without a sky. Level 8: the reading room and the seat.
 public static Town Deep2(){ var t=Ground("FOND2.MAP",143,100,98,new[]{(66,70,3)},new (string,int,int)[0]); foreach(var o in t.M.Objects[0].ToList()) t.M.RemoveObject(o);
  Take(t,0,"MBASE12",0); t.E=0; DeepLogs.Add((t.S(632,71,112),"BOTERME")); t.S(53,71,114); int start=LiftOf(t,0,7,77,72);
  foreach(var (p,x,y) in new[]{(292,99,104),(383,101,121),(54,104,115)}) t.S(p,x,y);
  Take(t,1,"VAULT15",2); t.E=1; Gone(t,1,(681,128,125),(681,128,127),(2038,126,123),(2034,124,123),(659,127,134),(673,130,128),(806,126,119),(806,130,119),(803,128,118));
  foreach(int x in new[]{125,128,131}) DeepTubes.Add(t.S(160,x,118)); DeepSeat=t.S(632,127,133); t.S(53,127,135); foreach(var (p,x,y) in new[]{(82,125,124),(1250,130,131),(313,124,130),(313,131,126),(84,119,124)}) t.S(p,x,y,0,false); DeepLogs.Add((There(t,1,805,85,95),"BOTERMF")); LiftOf(t,1,8,89,84);
  t.E=0; t.M.EnteringTile=start; t.M.EnteringElevation=0; return t; }
 static int Hx(int t)=>BuildingGeometry.Hx(t); static int Hy(int t)=>BuildingGeometry.Hy(t);
 /// From where the script puts the player to where the level is left, doors open: "!!!" when there is no way.
 static void Path(Town t,int e,int x,int y,(int x,int y) to){ var b=CaveCheck.Blocked(t.M,e,T.Db); foreach(var o in t.M.Objects[e].Where(o=>BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); bool shut=b.Contains(H(x,y)); var w=new HashSet<int>(CaveCheck.Walk(H(x,y),b)); int near=Enumerable.Range(0,8).FirstOrDefault(r=>HexLattice.Disc(H(to.x,to.y),r).Any(w.Contains),99); Console.WriteLine((shut||near>2?"!!! ":"")+"chemin "+t.M.Name+" e"+e+" : depart "+x+","+y+(shut?" BOUCHE":"")+", "+w.Count+" cases, sortie a "+near); }
 public static void LookDeep(){ Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var t=Deep1(); Shots(t,0,"fo0",90,113); Shots(t,1,"fo1",108,106); var lab=Deep3(); Shots(lab,0,"fo2",100,100); var u=Deep2(); Shots(u,0,"fo3",104,104); Shots(u,1,"fo4",98,108); foreach(var k in Depths.At.Keys.OrderBy(k=>k)) Console.WriteLine($"niveau {k} : arrivee {Hx(Depths.At[k])},{Hy(Depths.At[k])}, {DeepRoom[k].Count} cases");
  void near(string n,MapObject o,int k){ int d=DeepRoom[k].Min(z=>Away(z,o.Tile)); Console.WriteLine($"{(d>1?"!!! ":"")}{n} @{Hx(o.Tile)},{Hy(o.Tile)} a {d}"); } near("registre",DeepRegister,4); foreach(var o in DeepLecterns) near("archives",o,5); foreach(var (o,n) in DeepLogs) near(n,o,n=="BOTERMA"?4:n=="BOTERMB"?5:n=="BOTERMC"||n=="BOTERMD"?6:n=="BOTERME"?7:8); foreach(var o in DeepTubes) near("tube",o,8); near("siege",DeepSeat,8); }
 public static Town Outpost(){ var t=Ground("AVANT.MAP",103,60,110,new[]{(70,64,2),(140,84,3),(128,138,2)},new[]{("Tent, DESERT5",98,88),("Tent, COAST10 1",112,88),("Shed, DESRT11 1",124,96),("Junk, DESERT7",118,112)},(40,106,150,106));
  Many(t,true,(401,108,96),(402,110,97),(396,94,96),(612,102,95),(4,98,93),(234,96,94),(234,99,91),(401,109,94),(402,112,95),(402,106,92),(398,92,93),(157,104,97),(398,91,97),(397,93,98),(401,114,97),(402,112,98));   // a checkpoint, not a village: water in barrels, no well, and a load of crates by the road, ready to move on
  return t; }
 // ---- the three small posts of the raiders who robbed the Brotherhood (Posts.cs): the trial of the bunker
 public static MapObject[] PostChest=new MapObject[3]; static readonly (int x,int y)[] postChest={(101,86),(104,97),(103,89)}; public static int PostTile(int k)=>H(postChest[k].x,postChest[k].y);
 static void Chest(Town t,int k){ PostChest[k]=t.Put(0,128,postChest[k].x,postChest[k].y); }
 /// The Unleaded: an old filling station across the road, cars pulled over it to make a gate.
 public static Town PostA(){ Kind=null; var t=Ground("POSTE1.MAP",211,60,110,new[]{(66,72,3),(134,84,3),(128,136,3),(70,138,2)},new[]{("Tent, DESERT7 1",112,84),("Shed, DESRT11 1",124,92),("Junk, DESERT7",76,92),("Junk, CITY5",110,118)},(40,106,150,106));
  House(t,"ware",90,86,104,97,97,97); Chest(t,0); t.Put(0,188,93,86); t.S(4,95,91); t.S(666,97,92,0,false); t.S(94,99,87);
  Many(t,true,(1243,91,101),(1294,95,101),(1244,99,101),(1246,86,102),(227,84,104),(225,83,110),(7,86,108),(7,88,109),(224,112,111),(1,88,113),(1,103,102),(396,105,99),(398,107,100)); Many(t,false,(101,90,112),(101,80,113),(1326,85,114));
  return t; }
 /// The scrapyard: no house, only what fell off everything else, piled in a ring.
 public static Town PostB(){ Kind=null; Trail=new[]{(46,108,92,112),(86,98,108,114)}; var t=Ground("POSTE2.MAP",223,60,110,new[]{(64,78,3),(140,90,3),(118,140,3),(60,136,2)},new[]{("Tent, DESRT10 2",96,80),("Wreck, CITY6",80,92),("Wreck, CITY7",112,92),("Junk, CITY2",112,106),("Junk, CITY8",98,120),("Junk, COAST9",80,120),("Shed, DESRT11 1",124,112)});
  Chest(t,1); Many(t,true,(323,90,94),(225,82,104),(226,82,114),(228,106,118),(7,90,117),(7,88,104),(7,108,99),(401,102,96),(403,100,95),(331,110,112),(1,94,102),(612,97,108)); Many(t,false,(101,92,112),(101,101,104),(1326,96,114));
  return t; }
 /// The dead farm: a house, a field nobody weeds, a pen with nothing in it, and the owners, in a row behind the well.
 /// The pumping station of Dépôtville: a sheet-metal hall and two tanks, in the middle of nothing. The pump stands at the back, with its box, and the cabinet of filters beside it.
 public static MapObject PumpBox,PumpBasin; public static Town Pump(){ Kind=null; Trail=new[]{(46,108,104,112)}; var t=Ground("POMPE.MAP",251,60,110,new[]{(66,72,3),(138,132,3),(76,138,2)},new[]{("Junk, CITY5",124,120)}); House(t,"ware",94,86,114,102,104,102);
  PumpBox=t.S(904,104,90); t.S(904,110,91); Many(t,false,(248,101,88),(248,113,88)); t.S(607,98,96); t.S(673,101,96); Many(t,true,(286,90,108));
  // the water tower, its basin and the pipe that goes to the town (Scenes): the first thing one sees, and what the Khans came for
  Scenes.Bare(t,(x,y)=>x>=115&&x<=142&&y>=91&&y<=106); PumpBasin=Scenes.Lay(t,"station",122,98)[1]; Scenes.Under(t,(117,95),(122,95),(117,101),(121,101),(117,98),(121,98),(119,98)); for(int x=124;x<=129;x++) for(int y=97;y<=101;y++) Scenes.Under(t,(x,y)); for(int x=130;x<=137;x++) Scenes.Under(t,(x,99)); t.S(331,136,101); return t; }
 /// The Khan camp of act 1: ten tents round a fire, and only six men to sleep in them. The supplies are out of the way, the tent with the rings too.
 public static MapObject CampStore,CampMask; public static Town KhanCamp(){ Kind=null; Trail=new[]{(46,108,96,106)}; var t=Ground("CAMPKH.MAP",331,58,110,new[]{(70,60,4),(66,140,3),(142,96,3),(134,128,3),(108,58,3)},new[]{("Tent, DESERT4",86,92),("Tent, DESRT10 1",108,88),("Tent, DESERT5",122,94),("Tent, DESERT7 1",118,114),("Tent, DESRT10 4",98,124),("Tent, DESERT7 1",80,118),("Rocks and bones, DESERT8",138,116)});
  // the highway goes over the north of the camp from one side to the other, and it broke above it
  Scenes.Bare(t,(x,y)=>y>=66&&y<=78); Scenes.Lay(t,"autoroute",108,72); for(int k=-9;k<=9;k++){ int px=(int)Math.Round(108+k*270/27.7); if(px>24&&px<176) for(int x=px-1;x<=px+1;x++) for(int y=71;y<=73;y++) Scenes.Under(t,(x,y)); } for(int x=101;x<=117;x++) for(int y=69;y<=76;y++) Scenes.Under(t,(x,y));
  Many(t,true,(1,101,102),(1,112,106)); Many(t,true,(368,92,112),(366,110,96),(401,94,96),(5,108,110)); Many(t,false,(1250,104,112),(279,104,108)); t.S(612,98,106);
  CampStore=t.S(402,128,80); Many(t,true,(401,130,82),(366,126,79),(367,131,80)); CampMask=t.S(5,132,104); Many(t,false,(82,130,108)); return t; }
 // ---- the works under the pumping station (Works.cs)
 public static readonly List<MapObject> WorksWays=new(),WorksDrums=new(); public static MapObject ValveP,ValveF,ValveR,WorksSign,WorksDesk,WorksChest,WorksSpring,WorksIvo,WorksBram,WorksLocker,WorksDown; 
 /// Three levels, one under the other. 0: the galleries, half drowned, two long halls and small rooms, one way through. 1: the hall of the turbine, three valves in three corners. 2: the great tank.
 public static Town Collector(){ Kind=null; WorksWays.Clear(); WorksDrums.Clear(); var t=Ground("COLLEC.MAP",317,100,98,new[]{(66,70,3)},new (string,int,int)[0]); int e=0;
  void Tile(int x,int y,int id)=>t.M.Tiles[e][Sq(x,y)]=(uint)id|0x10000;
  void Shell(int at,string W,int floor){ e=at; t.M.EnsureElevation(e); t.E=e; foreach(var o in t.M.Objects[e].ToList()) t.M.RemoveObject(o); for(int y=0;y<200;y+=2) for(int x=0;x<200;x+=2) Tile(x,y,y/2%2==0&&x/2%2==1?71:70); t.House(W,66,72,134,126);
   for(int y=72;y<126;y+=2) for(int x=66;x<134;x+=2) Tile(x,y,floor==18?18+(x/2+y/2)%2:floor); for(int x=64;x<138;x+=2){ Tile(x,126,70); Tile(x,128,70); } }
  void Rock(){ for(int x=65;x<=134;x++) t.Put(3,x%2==1?new[]{225,227,229}[(x-65)/2%3]:new[]{226,228,224}[(x-66)/2%3],x,x%2==1?126:127,0,false); for(int y=72;y<=126;y++) t.Put(3,new[]{232,233,230,231}[(y+3)%4],64,y,0,false); t.Put(3,653,64,127,0,false); for(int i=0;i<t.M.Tiles[e].Length;i++) t.M.Tiles[e][i]=t.M.Tiles[e][i]&0xFFFF|0x10000; }
  // a doorway that lost its door a long time ago
  void Gap(int x,int y){ t.Door(x,y); foreach(var d in t.M.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid)&&Away(o.Tile,H(x,y))<=2).ToList()) t.M.RemoveObject(d); }
  void Water(params (int x,int y,int k)[] all){ foreach(var (x,y,k) in all){ var o=Pictured(t,1019,x,y,k==0?Drawn.Flood:Drawn.FloodB,false); o.Flags=(o.Flags|0x8|0x8000|unchecked((int)0xA0000000))&~0xF4000; } }
  void Lamps(params (int x,int y)[] all){ foreach(var (x,y) in all) t.S(141,x,y,0,false); }
  // ---- level 0: the galleries. A corridor that goes round, cut by walls into short stretches, with a few small rooms on its side (Fabien did not like the first one, a big square of rooms to cross in zigzag, where one beast woke up half the floor).
  // Two ways round from the foot of the ladder: by the south and the east, or by the west and the north, where Ivo lies. The middle is solid ground.
  Shell(0,"plaster",Junktown.Slab); foreach(int y in new[]{82,104,114}) Wall(t,66,y,134,y,"plaster");
  foreach(var (x,y0,y1) in new[]{(76,72,82),(92,72,82),(108,72,82),(122,72,82),(76,82,104),(122,82,104),(90,104,114),(108,104,114),(80,114,126),(98,114,126),(116,114,126)}) Wall(t,x,y0,x,y1,"plaster"); foreach(var (x,y) in new[]{(66,92),(122,92)}) Wall(t,x,y,x+(x==66?10:12),y,"plaster");
  for(int y=82;y<104;y+=2) for(int x=76;x<122;x+=2) Tile(x,y,y/2%2==0&&x/2%2==1?71:70);
  foreach(var (x,y) in new[]{(76,114),(80,121),(90,109),(108,110),(102,114),(70,104),(128,104),(72,92),(126,92),(70,82),(76,78),(92,79),(108,77),(122,79)}) Gap(x,y); t.Door(124,82); t.Door(126,114);
  WorksWays.Add(t.S(139,68,118)); WorksWays.Add(t.S(197,126,78,0,false));
  Water((84,110,0),(116,109,1),(98,110,1),(128,99,0),(72,99,1),(84,78,1),(100,79,0),(108,121,1),(74,121,1));
  // every pipe ends in a wall or in a tank, every tank stands in a far corner, every drain is at the foot of a far wall
  Many(t,true,(1171,88,73),(1938,118,73),(1171,104,105),(1171,88,115),(1172,94,116),(904,110,116),(1173,130,116),(1190,131,84),(1174,130,95)); Many(t,false,(137,70,72),(137,106,72),(137,80,104),(137,122,104),(137,122,114),(85,86,120),(84,104,121),(82,124,121),(281,114,112),(280,71,110),(279,112,79),(278,84,112),(1921,106,112),(1922,73,90));
  WorksIvo=t.S(642,72,79,0,false); Lamps((74,120),(88,120),(106,120),(124,120),(78,109),(98,109),(120,109),(70,98),(70,87),(128,98),(128,87),(70,77),(84,77),(100,77),(115,77),(128,77)); Rock();
  // ---- level 1: the hall of the valves
  Shell(1,"plaster",Junktown.Slab); foreach(int y in new[]{86,112}) Wall(t,66,y,134,y,"plaster"); foreach(int x in new[]{88,112}){ Wall(t,x,72,x,86,"plaster"); Wall(t,x,112,x,126,"plaster"); }
  foreach(var (x,y) in new[]{(123,86),(77,86),(77,112),(123,112),(100,112)}) Gap(x,y); t.Door(100,86);
  WorksWays.Add(t.S(139,130,75)); WorksWays.Add(WorksDown=t.S(584,100,104,0,false));
  t.S(1965,98,96); Many(t,true,(904,78,92),(904,88,92),(904,110,92),(904,120,92),(1172,130,96),(1190,130,106),(1171,72,102),(1174,84,106),(1175,116,106),(656,108,104)); Water((92,102,0),(108,99,1),(76,106,1),(122,102,1),(76,120,1),(100,120,1));
  ValveP=Pictured(t,1019,72,86,Drawn.Purge); ValveF=Pictured(t,1019,94,112,Drawn.Feed); ValveR=Pictured(t,1019,83,112,Drawn.Press); foreach(var v in new[]{ValveP,ValveF,ValveR}) Stand(v);   // against the walls one sees, not behind those in front (tools/vannes.py)
  Many(t,true,(1171,72,114),(1938,120,114),(1173,84,122),(414,96,122),(178,106,116),(424,109,116)); WorksLocker=t.Put(0,188,70,73); foreach(int x in new[]{73,76}) t.Put(0,188,x,73); t.S(1603,78,80); t.S(681,84,73); Many(t,true,(815,92,74),(806,96,74),(2320,109,73),(608,104,79)); WorksDesk=t.M.Objects[1].First(o=>o.Pid==(2<<24|815)); Many(t,false,(666,104,77),(281,100,88),(280,98,89),(137,82,87),(137,106,87),(138,118,113),(1230,116,98),(279,80,98),(278,112,110)); WorksSign=t.S(803,90,87,0,false); WorksBram=t.S(641,120,119,0,false);
  Lamps((123,79),(100,79),(77,79),(77,99),(100,99),(123,99),(77,119),(100,119),(123,119)); Rock();
  // ---- level 2: the great tank, and what was poured into it
  Shell(2,"plaster",Junktown.Slab); Wall(t,90,72,90,126,"plaster"); Wall(t,90,104,134,104,"plaster"); Wall(t,66,98,90,98,"plaster"); foreach(var (x,y) in new[]{(90,115),(78,98)}) Gap(x,y); t.Door(112,104);
  WorksWays.Add(t.S(139,70,102)); Water((78,116,0),(104,118,1),(72,108,1));
  // the tank itself: open water, wall to wall, that nobody can walk through; the drums lie on its edge
  { var o=Pictured(t,1019,114,82,Drawn.Tank,false); o.Flags=(o.Flags|0x8|0x8000|unchecked((int)0xA0000000))&~0xF4000; for(int x=105;x<=123;x++) for(int y=78;y<=86;y++) t.S(344,x,y,0,false); }
  foreach(var (x,y) in new[]{(104,89),(106,90),(109,89),(111,91),(114,90),(102,87),(117,91)}) WorksDrums.Add(t.S(835,x,y)); 
  Many(t,true,(1171,94,74),(1938,132,77),(1172,130,100),(1190,94,100)); t.S(206,84,74); t.S(206,78,74); WorksChest=t.Put(0,128,86,79); t.Put(0,188,70,75); Many(t,false,(278,96,98),(281,130,94),(280,68,112),(279,86,120),(82,108,120),(279,124,96));
  // the crack in the far corner: the only clean thing down there
  WorksSpring=Pictured(t,1019,126,112,Drawn.Clean,false); WorksSpring.Flags=(WorksSpring.Flags|0x8|0x8000)&~0xF4000; Many(t,false,(281,131,109),(280,130,113),(278,121,113),(279,125,117)); Many(t,true,(281,132,111));
  Lamps((78,110),(78,120),(78,85),(104,115),(126,113),(126,113),(100,94),(114,94),(126,94)); Rock();
  t.E=0; t.M.EnteringTile=H(70,121); t.M.EnteringElevation=0; foreach(var l in t.Log.Where(l=>l.Contains("False"))) Console.WriteLine("collecteur "+l); return t; }
 public static void LookWorks(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var t=Collector(); foreach(var (z,x,y) in new[]{(0,70,121),(1,127,78),(2,73,104)}){ Grid.Shot(t.M,z,"shots/co"+z+".png",1700,1150,H(100,99),1f,false,10); var b=CaveCheck.Blocked(t.M,z,T.Db); foreach(var o in t.M.Objects[z].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); var w=new HashSet<int>(CaveCheck.Walk(H(x,y),b)); Console.WriteLine("niveau "+z+" : "+w.Count+" cases depuis l'echelle"); foreach(var (what,o) in new[]{("ivo",WorksIvo),("bram",WorksBram),("purge",ValveP),("alimentation",ValveF),("pression",ValveR),("casier",WorksLocker),("bureau",WorksDesk),("descente",WorksDown),("futs",WorksDrums[2]),("source",WorksSpring),("caisse",WorksChest)}.Concat(WorksWays.Select(q=>("echelle",q)))) if(t.M.Objects[z].Contains(o)&&!HexLattice.Ring1(o.Tile).Any(w.Contains)) Console.WriteLine("!!! hors d'atteinte : "+what+" "+Hx(o.Tile)+","+Hy(o.Tile)); } }
 // ---- Vault 48 (Vault48.cs)
 public static Town Bare4(){ var g=Ground("NIVO48.MAP",359,100,98,new[]{(66,70,3)},new (string,int,int)[0]); g.E=0; return g; } public static MapObject Shown(Town t,int x,int y,int slot,bool block)=>Pictured(t,1019,x,y,slot,block);
 public static Town Bare48()=>Ground("ABRI48.MAP",307,100,98,new[]{(66,70,3)},new (string,int,int)[0]);
 // ---- the campaign of Dépôtville (scenario/LA-SOIF-ACTES.md, act 2)
 public static MapObject FordGrass,FordWell,KhanChest,TullyWagon,SpringPool; public static readonly List<MapObject> TullyWells=new();
 /// Grass that grew by itself: a round patch with a ragged edge, never a square, and nothing dry left in it.
 static void Lawn(Town t,int cx,int cy,double r,int seed){ uint g=T.Map("NCR2.MAP").Tiles[0][BuildingGeometry.SquareOf(98,96)]&0xFFFF; var rnd=new Random(seed); double a1=rnd.NextDouble()*6,a2=rnd.NextDouble()*6; bool In(int x,int y,double k){ double dx=x-cx,dy=y-cy,a=Math.Atan2(dy,dx); return Math.Sqrt(dx*dx+dy*dy)<r*k*(1+.16*Math.Sin(3*a+a1)+.10*Math.Sin(5*a+a2)); }
  for(int y=(cy-(int)(r*1.4))&~1;y<=cy+r*1.4;y+=2) for(int x=(cx-(int)(r*1.4))&~1;x<=cx+r*1.4;x+=2){ bool deep=In(x,y,.78),rim=In(x,y,1.08); if(!rim||!deep&&rnd.NextDouble()<.38) continue; int q=BuildingGeometry.SquareOf(x,y); t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|g; }
  foreach(var o in t.M.Objects[0].Where(o=>o.Tile>=0&&o.Pid>>24==2&&(o.Pid&0xffffff) is >=100 and <=126&&In(BuildingGeometry.Hx(o.Tile),BuildingGeometry.Hy(o.Tile),1)).ToList()) t.M.RemoveObject(o); }
 public static MapObject Pictured(Town t,int pid,int x,int y,int slot,bool block=true){ var o=t.S(pid,x,y,0,block); o.Fid=2<<24|slot; return o; }
 /// "town wilds": the four maps of the campaign alone, in a few seconds.
 public static void LookWild(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var all=new[]{Ford(),Springs(),Farm(),Post()}; System.Threading.Tasks.Parallel.For(0,4,k=>{}); for(int k=0;k<4;k++){ foreach(var l in all[k].Log.Where(l=>l.Contains("False")||l.StartsWith("wall")||l.StartsWith("cloison"))) Console.WriteLine(l); all[k].Snug(); T.Shot(all[k].M,0,"shots/w"+k+".png",1900,1300,H(98,104),1f,true); } }
 /// The Ford: one track, five houses along it, and a barn whose grass is too green.
 public static Town Ford(){ Kind=null; Trail=new[]{(46,107,88,108),(107,107,136,110)}; var t=Ground("GUE.MAP",263,60,110,new[]{(66,68,3),(134,130,3),(76,142,2),(112,70,3)},new[]{("Garden, DESERT8",122,128),("Shed, DESRT11 1",134,80)});
  // the river left thirty years ago: its bed goes through the village from one side of the map to the other, and the bridge of the road has fallen into it
  double Mid(int y){ double u=(y-94)*20; return 98+1.6*(44*Math.Sin(u*.0052+.6)+18*Math.Sin(u*.013))/27.7; } Scenes.Bare(t,(x,y)=>Math.Abs(x-Mid(y))<8.6);
  House(t,"patched",62,90,74,101,68,101); Fit(t,62,90,74,101,0); House(t,"shack",72,70,84,80,78,80); Fit(t,72,70,84,80,1); House(t,"shack",114,86,129,101,121,101); Many(t,true,(401,119,91),(402,122,90),(494,124,97),(399,124,88),(401,126,88),(402,126,90)); Many(t,false,(607,118,95));
  House(t,"shack",110,117,121,127,115,117); t.S(206,118,118); t.S(2061,112,124); House(t,"patched",74,117,85,127,79,117); t.S(206,82,118); t.S(2061,76,123); t.S(5,83,122);
  Pen(t,56,118,69,129,63); FordWell=t.S(383,86,109); FordGrass=Pictured(t,1019,94,122,Drawn.Carrion,false); FordGrass.Flags=(FordGrass.Flags|0x8000)&~0xF4000; 
  Many(t,true,(528,130,106)); Scenes.Lay(t,"lit",98,94); Scenes.Lay(t,"pont",98,94); for(int x=82;x<=111;x++) for(int y=92;y<=96;y++) Scenes.Under(t,(x,y)); return t; }
 /// The Spring: water in the open, tents round it, graves above it, and one ditch dug very straight.
 public static Town Springs(){ Kind=null; Trail=new[]{(46,110,90,106)}; var t=Ground("SOURCE.MAP",277,60,112,new[]{(66,62,3),(142,66,3),(140,136,3),(70,140,3),(104,60,4)},new[]{("Tent, DESERT4",80,100),("Tent, DESRT10 1",64,98),("Tent, DESERT5",134,108),("Tent, DESERT7 1",116,122),("Tent, DESRT10 4",98,126),("Graves, DESERT6",62,126),("Garden, DESERT8",78,124)});
  // a cliff from one side to the other, and the water comes out of it (Fabien: "il faudrait faire comme la carrière, une falaise avec une source"); the crack behind the water is the way into the cave
  Lawn(t,103,100,15,8); var rock=Scenes.Cliff(t,"source",102,86); SpringCrack=rock.First(o=>o!=null&&(o.Fid&0xfff)==Scenes.Slot("source",-10,3)); SpringPool=rock.First(o=>o!=null&&(o.Fid&0xfff)==Scenes.Slot("source",0,0)); for(int x=92;x<=114;x++) for(int y=88;y<=97;y++){ double u=((x-102)*27.7-24)/225,v=((y-86)*32-177)/138; if(u*u+v*v<1&&!(x==92&&y==89)) t.S(344,x,y,0,false); }
  Many(t,true,(1,96,116),(1,106,112),(368,88,118)); Many(t,false,(943,90,96),(944,114,104),(943,92,102),(944,118,100)); foreach(int by in new[]{119,121,123}) for(int bx=78;bx<=84;bx+=2) t.S(by==121?366:367,bx,by,0,false); return t; }
 /// The Tully farm: nobody, two wells with a lid of cement, and a wagon that never came home.
 public static Town Farm(){ Kind=null; Trail=new[]{(46,107,124,110)}; var t=Ground("FERME.MAP",281,60,110,new[]{(68,72,3),(140,128,3),(74,140,2)},new[]{("Garden, COAST7",122,122),("Shed, DESRT11 1",130,92),("Graves, DESERT6",76,90)});
  House(t,"patched",92,88,106,100,99,100); Fit(t,92,88,106,100,2); Pen(t,86,118,102,130,94); t.S(77,95,130); TullyWells.Clear(); foreach(var (x,y) in new[]{(112,106),(116,130)}) TullyWells.Add(Pictured(t,383,x,y,Drawn.Sealed));
  t.S(527,82,107); { var lyle=TullyWagon=Pictured(t,1019,79,111,Drawn.Driver,false); lyle.Flags=(lyle.Flags|0x8|0x8000)&~0xF4000; }   // that prototype is water, and see-through
   Many(t,true,(401,80,104),(368,108,112)); return t; }
 /// The trading post of San Francisco: a brick house kept very clean, tea, and a workshop that is not.
 public static Town Post(){ Kind=null; Trail=new[]{(46,107,104,110)}; var t=Ground("COMPTO.MAP",293,60,110,new[]{(66,70,3),(142,96,3),(130,138,3),(66,138,2)},new[]{("Garden, COAST7",78,92),("Shed, DESRT11 1",130,112)});
  House(t,"brick",92,84,122,102,101,102);
  Junktown.Pavement(t,92,84,122,102); Many(t,false,(943,94,107),(944,95,107),(943,108,107),(944,109,107),(943,118,107),(944,119,107)); Many(t,true,(528,74,112),(401,82,110),(402,84,111),(403,83,108)); Lawn(t,132,96,6,5); Many(t,true,(1843,131,95)); Many(t,false,(943,128,98),(944,134,98)); t.S(2061,112,108); t.S(666,111,106,0,false);
  Junktown.Wall(t,"brick",false,107,84,102); t.Door(107,95); t.S(1643,98,92); Many(t,false,(607,95,97),(248,94,86),(248,105,86)); t.S(5,104,88); t.S(666,97,95,0,false); t.S(2061,101,86);   // the office
  Many(t,true,(815,120,90),(815,120,94),(494,113,97),(494,113,90),(806,110,86)); Many(t,false,(248,118,86)); t.S(401,117,99); t.S(402,119,99); return t; }
 public static Town PostC(){ Kind=null; Trail=new[]{(46,108,100,112)}; var t=Ground("POSTE3.MAP",239,60,110,new[]{(68,70,3),(138,96,3),(110,140,3),(58,138,2)},new[]{("Garden, DESERT8",78,92),("Garden, COAST7",112,112),("Graves, DESERT6",116,88),("Shed, DESRT11 1",122,104),("Tent, DESERT4",84,122)});
  House(t,"patched",92,88,106,100,99,100); Chest(t,2); t.S(680,102,88); t.S(682,94,88); t.S(4,97,94); t.S(666,99,95,0,false); Pen(t,104,106,114,116,109);
  Many(t,true,(77,92,116),(896,82,98),(1,96,105),(401,89,104),(383,88,108),(397,107,102)); Many(t,false,(1326,98,114),(1327,101,117));
  return t; }
 public static void Run(){ Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var all=new[]{Rivets(),Zero(),NotYets(),Bunker(),NineHundred()}; for(int i=0;i<4;i++){ foreach(var l in all[i].Log.Where(l=>l.Contains("False")||l.StartsWith("door")||l.StartsWith("wall"))) Console.WriteLine(l); Shots(all[i],0,"q"+i,98,102); } Shots(all[4],0,"q6",98,102); Shots(all[3],1,"q4",100,98); Shots(all[3],2,"q5",100,98); Reach(all[4],(0,all[4].M.EnteringTile)); for(int i=0;i<3;i++) Reach(all[i],(0,all[i].M.EnteringTile)); Reach(all[3],(0,all[3].M.EnteringTile),(1,Lift[1]),(2,Lift[2])); }
}
