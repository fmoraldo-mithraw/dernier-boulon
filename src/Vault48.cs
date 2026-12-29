using System; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Vault 48, on four levels of our own, built with the pieces and the habits of the Vaults of the game (VaultKit): homes of one room with their washing corner, crossed panels, consoles in the walls, pipes behind the pumps.
/// What is peculiar to it is on the walls and in the rooms: the letters of the travelers, their portraits, the workshop where one suitcase a year is made, the flat that is kept ready for each of them. Words in content/67_abri48.txt. "town abri48" draws it alone.
public static class Vault48{
 static int H(int x,int y)=>BuildingGeometry.Tile(x,y); static int Sq(int x,int y)=>BuildingGeometry.SquareOf(x,y);
 /// Where the lift leaves one, on each level; the end of the duct; the hatch marked "maintenance"; the foot of its ladder.
 public static readonly (int x,int y)[] Out={(98,113),(98,113),(98,108)}; public static readonly (int x,int y) Duct=(125,107), Trap=(131,86), Foot=(81,91);
 public static List<MapObject>[] Lifts; public static MapObject Top,Hole,Hatch,Mike,Letters,OakesDesk, FourDesk,FourPost,FourDoor,FourLift,FourGreen; public static readonly List<MapObject> Turrets=new();
 static Town t; static VaultKit k; static int lvl;
 static void B(params (int id,int x,int y)[] all){ foreach(var (id,x,y) in all) t.S(id,x,y); } static void N(params (int id,int x,int y)[] all){ foreach(var (id,x,y) in all) t.S(id,x,y,0,false); }
 static MapObject Pic(int slot,int x,int y,bool block=false){ var o=Quarters.Shown(t,x,y,slot,block); o.Flags&=~(0xF4000|0x8); return o; }
 static MapObject Hang(int slot,int x,int y){ var o=Pic(slot,x,y+1); o.Flags=(o.Flags|unchecked((int)0xA0000010))&~0x8; return o; }
 /// Tables with their chairs, as in the common room of Vault 13. TableA stands along y, TableB along x.
 static void TableA(int x,int y,int chairs=15){ t.S(61,x,y); if((chairs&1)>0) N((52,x,y-2)); if((chairs&2)>0) N((51,x+2,y-1)); if((chairs&4)>0) N((53,x,y+2)); if((chairs&8)>0) N((54,x-2,y)); }
 static void TableB(int x,int y,int chairs=15){ t.S(62,x,y); if((chairs&1)>0) N((52,x,y-2)); if((chairs&2)>0) N((51,x+2,y)); if((chairs&4)>0) N((53,x-1,y+2)); if((chairs&8)>0) N((54,x-2,y+1)); }
 static void Lamp(params (int x,int y)[] all){ foreach(var (x,y) in all) t.S(141,x,y,0,false); }
 static void Bath(int x,int y){ for(int sy=(y+1)/2;sy<=(y+5)/2;sy++) for(int sx=(x+1)/2;sx<=(x+3)/2;sx++) t.M.Tiles[lvl][Sq(sx*2,sy*2)]=(uint)(sx==(x+3)/2?3321:275)|0x10000; }
 /// A home whose door is in its front wall, or in its back wall; the washing corner behind a partition, a shelf on it, an air vent.
 static readonly List<(int x,int y,bool up)> homes=new();
 static void HomeUp(int x,int y){ k.Room(x,y,x+12,y+14,'c'); k.Across(x+8,x+12,y+6); k.Down(x+8,y+2,y+6); k.DoorAcross(x+4,y+14); k.Panel(x+2,y,3); homes.Add((x,y,true)); }
 static void HomeDown(int x,int y){ k.Room(x,y,x+12,y+14,'c'); k.Across(x+8,x+12,y+8); k.Down(x+8,y+8,y+12); k.DoorAcross(x+4,y); k.Panel(x+10,y,1); homes.Add((x,y,false)); }
 static void Fit(){ foreach(var (x,y,up) in homes) if(up){ Bath(x+8,y); N((613,x+12,y+4),(615,x+12,y+4),(616,x+11,y+2),(17,x+8,y+7),(21,x+12,y+10)); } else { Bath(x+8,y+8); N((622,x+11,y+9),(624,x+11,y+10),(616,x+11,y+13),(613,x+12,y+12),(615,x+12,y+12),(17,x+8,y+12),(21,x+12,y+6),(13,x+10,y+1),(41,x+9,y+2)); } }
 public static Town Build(){ Lifts=new List<MapObject>[3]; homes.Clear(); t=Quarters.Bare48(); First(); Second(); Third(); t.E=0; t.M.EnteringTile=H(Out[0].x,Out[0].y); t.M.EnteringElevation=0; return t; }
 static void Start(int e){ lvl=e; k=new VaultKit(t,e); }
 // ---- level 1, "common rooms": the canteen and its kitchen, the room of the travelers, the school, the Overseer and his microphone, the lounge
 static void First(){ Start(0);
  k.Room(85,97,113,119,'s'); k.Room(85,75,113,97,'s'); k.Room(113,75,125,87,'l'); k.Room(59,103,85,111,'s'); k.Room(59,81,85,103,'c'); k.Room(63,111,85,127,'c'); k.Room(113,101,143,109,'s'); k.Room(125,81,143,101,'c'); k.Room(113,87,125,101,'l'); k.Room(113,109,137,125,'c');
  k.OpenDown(113,79,85); k.OpenDown(85,103,111); k.OpenDown(113,101,109); k.Shaft(95,103);
  k.Across(63,75,119); foreach(int x in new[]{67,71,75}) k.Down(x,119,121); foreach(int x in new[]{67,71}) k.Down(x,111,113);
  k.DoorAcross(97,97); k.Window(87,97,1); k.Window(103,97,1); k.DoorAcross(63,103); k.Window(71,103,2); k.DoorAcross(75,111); k.DoorAcross(129,101); k.Window(135,101,0); k.DoorAcross(117,101); k.DoorAcross(121,109); k.Window(127,109,1);
  k.Dress(85,113,75); k.Dress(59,85,81); k.Dress(125,143,81); k.Dress(113,125,75); k.Dress(113,125,87); k.Panel(65,111,2,8); k.Panel(87,119,2,8); k.Build(); Lifts[0]=k.Lift(95,103);
  // the canteen: six tables, a rug in the middle where the parties are, the paper chain for June
  k.Rug(95,83,105,91); TableA(89,80); TableA(90,88); TableB(97,80); TableB(109,81); TableB(109,89); TableA(100,87,0); Hang(Drawn.Party_,99,75); N((13,88,76),(13,108,76),(33,113,93),(20,92,76),(30,94,98)); B((194,112,77)); Pic(Drawn.Case,100,90);
  // its kitchen, open on it
  B((682,116,76),(684,120,76),(604,119,82)); N((282,123,76),(17,125,81),(33,125,85),(16,118,76)); t.Put(0,134,124,79); 
  // the travelers' room: benches before the letters and the portraits, a lectern where they are read out
  k.Rug(63,85,81,99); Letters=Hang(Drawn.Frames,69,81); Hang(Drawn.Faces,75,81); Hang(Drawn.Faces,63,81); Hang(Drawn.Frames,81,81); t.S(526,72,86); foreach(int y in new[]{91,95}) foreach(int x in new[]{66,71,76}) t.S(1603,x,y); N((248,61,83),(248,83,83),(33,85,91)); Pic(Drawn.Case,68,86); 
  // the school: five booths with their screens, a table for the little ones
  foreach(var (x,y) in new[]{(65,112),(69,112),(65,120),(69,120),(73,120)}){ t.S(13,x,y,0,false); t.S(53,x,y+2,0,false); } TableB(80,118,7); t.S(604,79,124); N((54,77,124),(51,81,123),(14,85,121),(17,85,125),(2021,82,112)); 
  // the Overseer: a desk that faces the door, his files, a console that has been silent
  k.Rug(129,85,141,97); OakesDesk=t.S(1643,135,88); N((39,135,86),(666,133,93),(666,137,93),(2022,130,82),(13,137,82),(14,143,95)); B((12,142,87),(12,142,91)); t.Put(0,134,127,84); t.Put(0,132,127,83); N((17,143,85),(248,128,99));
  // the microphone
  Mike=t.S(11,119,88); N((57,119,90),(43,119,88),(14,125,93),(33,125,97)); t.S(11,116,88); t.S(605,120,94); N((596,116,90),(53,120,96));
  // the lounge
  k.Rug(117,113,133,121); TableB(124,117,0); N((99,121,115),(100,124,113),(97,127,117),(42,121,119),(13,132,110),(17,137,114),(21,137,119),(248,115,111),(248,135,111)); B((451,130,121)); foreach(var o in t.M.Objects[0].Where(o=>o.Pid==(2<<24|451)).ToList()) t.M.RemoveObject(o); TableA(131,121); B((194,115,121));
  // the hall
  N((13,95,98),(170,86,113),(170,60,107),(31,112,115),(13,81,104),(56,125,102),(30,141,102),(32,120,102),(596,109,117)); N((100,90,106),(100,90,110),(99,108,112)); Lamp((90,103),(107,103),(98,115),(99,85),(90,82),(108,85),(119,81),(66,107),(78,107),(72,92),(72,117),(79,121),(121,105),(136,105),(134,92),(119,94),(125,117)); }
 // ---- level 2, "workshops": the river under the pumps, the generator, the stores, the bench where the suitcase is made, Ada, the end of the duct
 static void Second(){ Start(1);
  k.Room(87,97,111,121,'s'); k.Room(79,69,115,97,'s'); k.Room(115,75,135,95,'s'); k.Room(63,97,87,113,'l'); k.Room(67,113,87,129,'c'); k.Room(111,99,133,115,'s'); k.Room(111,115,133,131,'l'); k.Shaft(95,103);
  k.Down(71,97,101); k.Down(79,97,101); k.DoorAcross(97,97); k.Window(87,97,1); k.Window(103,97,1); k.DoorDown(115,83); k.DoorDown(87,103); k.DoorDown(87,115); k.DoorDown(111,105); k.DoorDown(111,117);
  k.Dress(79,115,69); k.Dress(115,135,75); k.Dress(67,87,113); k.Dress(111,133,115); k.Panel(113,99,4,8); k.Panel(121,99,4,8); k.Build(); Lifts[1]=k.Lift(95,103);
  // the pumps stand over the river: one sees it through the floor
  foreach(int x in new[]{82,102}) t.CopyBox("VAULT13.MAP",1,108,107,118,110,x,71,o=>o.Pid>>24==3);
  { var o=Pic(Drawn.River,98,87); o.Flags|=0x8|unchecked((int)0xA0000010); for(int y=82;y<=91;y++) for(int x=89;x<=107;x++) t.Put(2,49,x,y,0,false); } t.S(904,87,77); t.S(904,107,77); t.S(331,97,75); B((12,114,91),(12,114,89),(11,82,80),(11,85,80)); N((14,115,93),(46,113,91),(30,81,96),(33,115,73)); B((835,81,93),(835,83,94));
  // the generator, as under the vault of Vault City
  t.CopyBox("VCTYVLT.MAP",2,134,100,142,109,122,78,o=>o.Pid>>24==2&&(o.Pid&0xffffff) is 24 or 27 or 1468 or 554 or 30 or 11 or 12 or 43 or 44 or 46 or 47); N((21,135,87),(14,135,91)); B((553,134,84),(835,131,92),(835,129,93),(604,119,91)); N((53,119,93));
  // the stores: a passage between shelves and crates, bay by bay
  B((2321,67,98),(2320,75,98),(2320,83,98)); foreach(var (id,x,y) in new[]{(178,65,103),(424,65,105),(179,67,103),(425,65,107),(178,75,105),(424,77,105),(425,75,107),(179,77,107),(178,65,111),(424,67,111),(178,69,111),(425,71,111),(178,77,111),(424,79,111),(425,81,111)}) t.S(id,x,y); t.Put(0,134,72,99); t.Put(0,132,80,99); t.Put(0,128,71,106); N((21,87,109));
  // the bench of the suitcase
  t.S(604,75,117); Pic(Drawn.Green,75,121,true); t.S(608,80,121); N((53,75,119),(52,80,119),(13,71,114),(17,87,122),(2023,87,126)); Pic(Drawn.Case,78,124,true); Pic(Drawn.Cases,71,124,true); t.S(2320,83,114); B((178,71,127),(425,73,127)); 
  // Ada: a bench, valves, a bunk she sleeps in more than at home
  B((604,120,120),(605,127,120),(2321,117,116),(806,124,116),(424,131,118),(425,131,120)); N((53,120,122),(17,133,124),(21,133,128),(13,128,116),(41,122,124)); t.S(37,130,125); t.Put(0,134,132,116);
  // the end of the duct
  Hole=t.S(584,127,105,0,false); B((1171,121,102),(655,118,111)); N((57,130,109),(14,133,109),(33,133,105)); B((12,131,109),(835,131,113),(178,113,101),(425,115,101));
  N((13,95,98),(170,88,111),(31,110,101),(13,109,98),(39,91,119),(596,108,119)); B((178,93,118),(424,95,118)); Lamp((90,103),(107,103),(98,115),(86,86),(98,86),(110,86),(125,86),(70,105),(80,105),(77,121),(122,107),(122,123)); }
 // ---- level 3, "homes": eight of them, no two alike; the infirmary, the nursery, the garden, and behind the corn a door marked MAINTENANCE
 static void Third(){ Start(2); 
  foreach(int x in new[]{73,85,97,109}) HomeUp(x,75); k.Room(73,89,121,97,'s'); k.Room(87,97,111,109,'s'); k.Room(73,109,125,117,'s'); foreach(int x in new[]{75,87,99,111}) HomeDown(x,117); k.OpenAcross(87,111,97); k.OpenAcross(87,111,109); k.Shaft(95,99);
  k.Room(73,97,87,109,'l'); k.Room(111,97,125,109,'c'); k.DoorDown(87,101); k.DoorDown(111,101); k.Dress(73,87,97); k.Panel(113,97,1); k.Panel(121,97,1); k.Room(125,93,149,117,'c'); k.DoorDown(125,111); k.Room(125,79,139,93,'l'); k.DoorAcross(129,93); k.Dress(125,139,79); k.Panel(135,93,1,8); k.Panel(139,93,4,4); k.Build(); Lifts[2]=k.Lift(95,99); Fit();
  // 1 Martin: a table for two, and the bed of a girl who left nine years ago
  B((37,82,83),(34,78,80)); N((53,79,85)); t.Put(0,128,78,84);
  // 2 the Hales: two grown people, two children and one table
  B((37,94,83),(35,88,79),(62,90,83)); N((52,90,81),(51,92,83),(53,89,85)); B((604,87,86));
  // 3 the flat they keep ready: nobody lives here, the bed is made, there are flowers
  t.S(37,106,83); Pic(Drawn.Cases,103,79,true); N((2021,101,76),(99,101,83)); 
  // 4 June
  B((37,118,83)); Pic(Drawn.Case,115,83,true); t.S(605,113,79); N((53,113,81),(2022,112,76),(97,117,79)); t.Put(0,128,120,87);
  // 5 Ada, who is never there
  B((37,84,122),(2321,79,129),(604,78,124)); N((53,78,126)); 
  // 6 the old Prestons: two armchairs, a lamp
  B((37,96,122),(62,91,127)); N((42,91,124),(39,89,127),(248,89,122)); 
  // 7 Vance, of Security
  B((37,108,122)); t.Put(0,132,102,122); t.Put(0,134,101,126); t.Put(0,128,105,129); N((60,104,125));
  // 8 three boys
  B((35,115,122),(37,120,122),(190,114,127)); N((97,118,129)); 
  // the infirmary
  B((903,78,99),(903,82,99),(591,83,104)); N((282,86,98),(17,87,106),(53,80,103)); t.Put(0,134,85,98);
  // the nursery
  k.Rug(115,101,123,107); B((604,119,104)); N((54,117,104),(52,119,102),(51,121,103),(97,122,99),(17,125,105)); Hang(Drawn.Party_,118,97);
  // the garden: corn, cabbages, mushrooms, and the lamps that stand for the sun
  k.Soil(134,96,147,101); k.Soil(130,104,147,109); k.Soil(130,112,147,115);
  foreach(int y in new[]{96,98,100}) for(int x=135;x<=145;x+=2) t.S(new[]{369,370,371,963}[(x*3+y)%4],x+(y/2)%2,y); foreach(int y in new[]{104,106,108}) for(int x=131;x<=145;x+=2) t.S(366+(x+y)/2%2,x+(y/2)%2,y); foreach(int y in new[]{112,114}) for(int x=131;x<=145;x+=2) t.S(new[]{963,371,370,369}[(x+y)%4],x+(y/2)%2,y); foreach(int y in new[]{96,99}) t.S(888+(y/3)%2,130,y); N((248,133,102),(248,147,102),(248,140,110),(14,149,101),(33,149,109)); B((12,147,111)); 
  // "maintenance"
  Hatch=t.S(140,Trap.x+2,Trap.y,0,false); B((178,127,81),(425,129,81),(835,137,82)); N((13,133,80),(248,127,90));
  // the two passages
  N((33,121,93),(13,81,90),(30,93,90),(30,105,90),(20,117,90),(13,115,110),(30,107,110),(30,79,110),(170,74,113),(170,74,93),(596,117,95),(39,113,95),(39,115,95),(169,86,116),(169,98,116)); Lamp((80,93),(98,95),(114,93),(82,113),(98,112),(116,113),(80,103),(118,103),(80,84),(92,84),(104,84),(116,84),(80,125),(92,125),(104,125),(116,125),(138,100),(138,110),(130,102),(132,86)); }
 // ---- the level "with the leak": the guard and his calendar, the passage and its turrets, the desk where the letters are written, the suitcases that came back, and the airlock with its great door
 public static Town Fourth(Town ground){ t=ground; Start(0); Turrets.Clear();
  k.Room(75,85,91,101,'s'); k.Room(91,93,123,109,'s'); k.Room(93,75,109,93,'c'); k.Room(109,75,125,93,'l'); k.Room(99,109,107,127,'s'); k.DoorDown(91,95); k.DoorAcross(97,93); k.DoorAcross(113,93); k.DoorAcross(101,109); k.Dress(75,91,85); k.Dress(93,109,75); k.Panel(111,75,6,8); k.Panel(117,93,2,6); k.Build();
  // the great door: nothing has ever turned it
  foreach(int plain in new[]{2055,2056}) if(FourDoor==null||!t.M.Objects[0].Contains(FourDoor)) if(T.Db.TryGet(2<<24|plain,out var p)&&T.Art.ResolveObjectArt(p.Fid).ToLowerInvariant().Contains("v13secd1")){ foreach(var o in t.M.Objects[0].Where(o=>o.Pid>>24==3&&BuildingGeometry.Hy(o.Tile)>=127&&BuildingGeometry.Hx(o.Tile)>=98&&BuildingGeometry.Hx(o.Tile)<=106).ToList()) t.M.RemoveObject(o); FourDoor=t.S(plain,103,127); FourDoor.Fid=2<<24|Drawn.Door48; t.S(174,103,127,0,false); for(int y=126;y<=128;y++) for(int x=y==126?107:97;x<=109;x++) t.S(344,x,y,0,false); }
  FourLift=t.S(139,81,88); FourPost=t.S(604,85,91); N((57,85,93),(13,86,86),(596,89,87)); t.Put(0,132,77,87); t.Put(0,134,77,89); t.S(561,86,98); N((17,91,90)); 
  FourDesk=t.S(1643,102,81); N((39,102,79),(2021,97,76),(2023,109,82),(17,109,87)); Hang(Drawn.Frames,105,75); B((2320,95,89)); foreach(var o in t.M.Objects[0].Where(o=>o.Pid==(2<<24|2320)).ToList()) t.M.RemoveObject(o); t.Put(0,134,107,78); t.S(605,98,85); N((248,107,89));
  foreach(var (x,y) in new[]{(115,78),(118,77),(121,79),(123,82),(115,84),(122,87)}) Pic(Drawn.Cases,x,y,true); foreach(var (x,y) in new[]{(117,81),(120,82),(120,85)}) Pic(Drawn.Case,x,y,true); B((2320,122,76));
  foreach(var (x,y) in new[]{(120,97),(120,105)}) Turrets.Add(t.Put(1,470,x,y,4)); N((30,95,94),(30,107,94),(33,123,101),(169,111,108),(169,119,108),(30,121,94));
  // the hundred and sixty-four, as many as one can bear to see: the oldest against the door
  int q=0; foreach(int y in new[]{124,122,119,116,113}) foreach(int x in new[]{101,103,105}) if(!(y==113&&x!=105)) t.S(new[]{890,82,84,85,83,890}[q++%6],x+(y%2),y,0,false); foreach(var (x,y,g) in new[]{(104,123,Drawn.Cases),(105,121,Drawn.Case),(103,118,Drawn.Case),(105,117,Drawn.Cases),(103,115,Drawn.Case),(104,114,Drawn.Green)}){ var o=Pic(g,x,y); if(g==Drawn.Green) FourGreen=o; }
  Lamp((83,95),(100,84),(116,84),(97,101),(108,101),(118,101),(103,113),(103,121)); t.M.EnteringTile=H(Foot.x,Foot.y); t.M.EnteringElevation=0; return t; }
 /// "town abri48": the pictures, and whether one can walk to everything that matters.
 public static void Look(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(z=>Prog.Kit.Streets.Best(z,0).Worn); var v=Build(); var f=Fourth(Quarters.Bare4()); foreach(var l in v.Log.Concat(f.Log).Where(l=>l.StartsWith("asc"))) Console.WriteLine(l);
  void See(Town m,int e,string file,(int x,int y) from,params (string what,int x,int y)[] all){ Grid.Shot(m.M,e,"shots/"+file+".png",2200,1300,H(101,100),1f,false,10); var b=CaveCheck.Blocked(m.M,e,T.Db); foreach(var o in m.M.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); if(b.Contains(H(from.x,from.y))) Console.WriteLine("!!! arrivee bouchee "+file); var w=new HashSet<int>(CaveCheck.Walk(H(from.x,from.y),b)); Console.WriteLine((w.Count>8000?"!!! on sort des murs : ":"")+file+" : "+w.Count+" cases"); foreach(var (what,x,y) in all) if(!HexLattice.Disc(H(x,y),2).Any(w.Contains)) Console.WriteLine("!!! hors d'atteinte : "+what); }
  See(v,0,"vt0",Out[0],("Oakes",135,86),("lettres",70,84),("cantine",100,92),("cuisine",119,80),("salon",125,121),("ecole",73,116),("micro",119,90)); See(v,1,"vt1",Out[1],("Ada",122,122),("conduit",127,106),("reserve",71,104),("valises",78,118),("pompes",97,91),("generateur",120,90)); See(v,2,"vt2",Out[2],("1",78,86),("2",91,86),("3",103,87),("4",115,85),("5",81,120),("6",93,120),("7",105,120),("8",117,120),("infirmerie",80,103),("enfants",116,106),("jardin",131,105),("trappe",132,88)); See(f,0,"ni0",Foot,("bureau",102,84),("valises",117,86),("sas",103,112)); }
}
