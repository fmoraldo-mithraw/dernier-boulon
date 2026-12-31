using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Dépôtville (Junktown), eighty years after Fallout 1: the first town of the sequel ("La Soif", scenario/).
/// The three maps of Fallout 1 are read from Fabien's own copy (tools/undat1.py, ../f1/maps, never in git): the numbers of its scenery, walls and floors are the same in Fallout 2, so nothing has to be translated.
/// What the years changed is written here: a town of the Republic now, with its flag over the gate; the casino burned down, and the governor's palace, the court and the water office stand on its ground; the Crash House is a hotel for delegates.
static class Junktown{
 public static readonly string[] Files={"DEPOT1.MAP","DEPOT2.MAP","DEPOT3.MAP"}, From={"junkent","junkcsno","junkkill"};
 static int H(int x,int y)=>Town.H(x,y); static int Hx(int t)=>BuildingGeometry.Hx(t); static int Hy(int t)=>BuildingGeometry.Hy(t);
 static string Folder=>Environment.GetEnvironmentVariable("FALLOUT1_MAPS")??"../f1/maps";
 static readonly int[] Sand={191,191,191,194,193,192,195,196,197,198};
 /// Bare ground, always the same for the same square.
 static uint Ground(int square)=>(uint)Sand[(int)((uint)(square*2654435761L>>7)%(uint)Sand.Length)];
 /// A map of Fallout 1 as a map of Fallout 2: ground, roofs, walls, furniture and the edge of the view. No people, no loot, no scripts, no ways out: those are ours.
 static Town Read(int k){ string file=Path.Combine(Folder,From[k]+".map"); if(!File.Exists(file)) throw new Exception("il manque "+file+" : python3 tools/undat1.py \"<Fallout 1>/MASTER.DAT\" ../f1 maps/junk");
  var old=FalloutMapIO.ReadBytes(File.ReadAllBytes(file),T.Db.SubtypeOf); var m=FalloutMap.CreateNew(Files[k],FalloutGame.Fallout2); var t=new Town{M=m}; m.EnteringTile=old.EnteringTile; m.EnteringElevation=0; m.EnteringRotation=old.EnteringRotation;
  // the dark strips (132) and the brown ones (20) lay under the ways out of Fallout 1: ours are drawn by the exit grids themselves
  // (the same dark tile paves the hospital, where it stays)
  for(int i=0;i<m.Tiles[0].Length;i++){ uint q=old.Tiles[0][i],f=q&0xFFFF; m.Tiles[0][i]=(f==132||f==70||f==71)&&k==0&&!InHospital(i)||f==20||k!=0&&f>=62&&f<=71?q&0xFFFF0000|Ground(i):q; }
  foreach(var o in old.Objects[0].OrderBy(o=>o.Id)){ if(o.Tile<0) continue; int kind=o.Pid>>24; bool box=kind==0&&T.Db.SubtypeOf(o.Pid)==1; int sub=kind==2?T.Db.SubtypeOf(o.Pid)??5:-1; if(kind==1||kind==0&&!box||PidUtil.IsExitGrid(o.Pid)||sub is 1 or 3 or 4) continue; if(!T.Db.TryGet(o.Pid,out _)){ t.Log.Add("False: pas de prototype "+o.Pid.ToString("x")); continue; }
   var c=o.Clone(); c.Elevation=0; c.Id=m.AllocateObjectId(); c.Sid=-1; c.ScriptIndex=-1; c.Inventory.Clear(); Shut(c); m.Objects[0].Add(c); }
  return t; }
 /// Everything goes, down to the bare ground: walls, floor, roof, furniture and their unseen blocks.
 static void Raze(Town t,int x0,int y0,int x1,int y1){ t.Clear(x0,y0,x1,y1); for(int y=y0&~1;y<=y1;y+=2) for(int x=x0&~1;x<=x1;x+=2){ int q=BuildingGeometry.SquareOf(x,y); if((t.M.Tiles[0][q]&0xFFFF)>1) t.M.Tiles[0][q]=0x10000|Ground(q); } }
 static bool InHospital(int i){ int x=(99-i%100)*2,y=i/100*2; return x>=70&&x<=116&&y>=52&&y<=92; }
 /// Fallout 1 kept many doors open, and an open door is only a hole in the wall (Fabien: "il manque plein de portes"): they are all shut.
 static void Shut(MapObject o){ if(!BuildingTemplate.IsDoor(T.Db,o.Pid)) return; o.Frame=0; o.X=o.Y=0; if(o.Data!=null&&o.Data.Length>1) o.Data[1]=0; o.Flags&=~(0x10|0x20000000|unchecked((int)0x80000000)); }
 static void Floor(Town t,int tile,int x0,int y0,int x1,int y1){ for(int y=y0&~1;y<=y1;y+=2) for(int x=x0&~1;x<=x1;x+=2){ int q=BuildingGeometry.SquareOf(x,y); t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|(uint)tile; } }
 static void House0(Town t,string fam,int x0,int y0,int x1,int y1)=>t.House(fam,x0,y0,x1,y1);
 static void House(Town t,string fam,int x0,int y0,int x1,int y1,int dx,int dy){ t.House(fam,x0,y0,x1,y1); t.Door(dx,dy); }
 /// A wall inside a house; row: along y=line, else along x=line. The doors come after all the walls.
 public static void Wall(Town t,string fam,bool row,int line,int from,int to){ var r=BuildingRooms.Line(t.M,0,T.Db,Prog.Styles,Prog.Styles.First(z=>z.Family==fam),row,line,from,to); if(r==null){ t.Log.Add($"False: pas de cloison {fam} {line} {from}-{to}"); return; } var d=r.Draw(); t.Log.Add($"cloison {line} {from}-{to} {d.Done} {d.Message}"); }
 static void Many(Town t,bool block,params (int id,int x,int y)[] all){ foreach(var (id,x,y) in all) t.S(id,x,y,0,block); }
 static void Bed(Town t,int x,int y,int id=680){ t.S(id,x,y); t.S(id,x,y+2,1); }

 /// Furniture of another map, without its unseen blocks: they are laid again by S.
 static void Trees(Town t,params (int x,int y)[] all){ foreach(var (x,y) in all){ t.S((x+y)%4==0?1842:1843,x,y); foreach(var (dx,dy) in new[]{(1,1),(-1,1),(0,2)}) t.S(943+((x+dx)&1),x+dx,y+dy,0,false); } }
 static void Gone(Town t,int x0,int y0,int x1,int y1,params int[] ids){ foreach(var o in t.M.Objects[0].Where(o=>o.Pid>>24==2&&ids.Contains(o.Pid&0xffffff)&&Hx(o.Tile)>=x0&&Hx(o.Tile)<=x1&&Hy(o.Tile)>=y0&&Hy(o.Tile)<=y1).ToList()){ var b=SceneryBlockers.Of(t.M,o,T.Db,T.Art,out _); foreach(var z in b) t.M.RemoveObject(z); t.M.RemoveObject(o); } }
 static readonly int[] Junk={3,4,5,6,7,90,92,96,97,98,99,100,101,220,221,222,223,271,272,273,274,275,276,277,281,396,397,398,399,401,402,403,1};

 // ---- the gate
 static Town Gate(){ var t=Read(0); Raze(t,76,12,109,42); Raze(t,154,40,188,94); Raze(t,28,110,34,116);   // houses that the edge of the map of Fallout 1 cut in two
  Gone(t,70,100,95,122,Junk);
  Board=t.S(1259,102,143); Board.Fid=2<<24|Drawn.Welcome; Many(t,true,(1657,113,136)); Many(t,false,(1658,116,131)); t.S(406,91,75,0,false);   // in the hole, as in Broken Hills (Fabien: "la porte de l'hopital n'est pas au bon endroit")
  return t; }

 // ---- the square of the Republic, on the ashes of the casino
 /// A pavement of slabs around a building, on the beaten earth of the town: no asphalt here (Fabien).
 public static void Pavement(Town t,int x0,int y0,int x1,int y1,int side=2,int front=4)=>Floor(t,Slab,x0-side,y0-side,x1+side-1,y1+front-1);
 /// Broken slabs all round a pavement that lies on bare earth, their broken side outwards (Fabien: a clean straight edge looks fake). They go on the first squares of earth outside, so that the pavement keeps its size:
 /// curb20 to curb35 of the game are the four sides (twice), the four hollow corners and the four outer ones. A few slabs inside are cracked. x grows up and right, y down and right.
 public static int Rough(Town t,int e=0){ string[] names=ProtoDatabase.SplitLines(T.Vfs.ReadFile("art/tiles/tiles.lst")); var g=t.M.Tiles[e]; var was=g.Select(q=>(int)(q&0xFFFF)).ToArray(); int n=0; string Name(int i)=>was[i]>0&&was[i]<names.Length?names[was[i]].ToLowerInvariant():"";
  bool Earth(int i)=>Name(i).StartsWith("edg");
  // the edge is not a straight line either: here and there two or three slabs are gone, where nothing stands on them and where enough pavement is left to walk on
  { var busy=t.M.Objects[e].Where(o=>o.Tile>=0).SelectMany(o=>HexLattice.Disc(o.Tile,2)).Select(h=>BuildingGeometry.SquareOf(Hx(h),Hy(h))).ToHashSet(); var gone=new List<int>();
   for(int y=8;y<192;y+=2) for(int x=8;x<192;x+=2){ int q=BuildingGeometry.SquareOf(x,y); if(was[q]!=Slab||busy.Contains(q)) continue; int At(int dx,int dy)=>BuildingGeometry.SquareOf(x+2*dx,y+2*dy);
    foreach(var (dx,dy) in new[]{(1,0),(-1,0),(0,1),(0,-1)}){ if(!Earth(At(dx,dy))||was[At(-dx,-dy)]!=Slab||was[At(-2*dx,-2*dy)]!=Slab||was[At(-3*dx,-3*dy)]!=Slab||was[At(dy,dx)]!=Slab||was[At(-dy,-dx)]!=Slab) continue; int along=(dx!=0?y:x)/2, across=(dx!=0?x:y); uint h=(uint)((along/6*7919+across*104729+dx*31+dy*17)*2654435761L>>11)%100; if(h<48&&along%6<2+h%3&&along%6>0) gone.Add(q); } }
   var more=new List<int>(); for(int y=8;y<192;y+=2) for(int x=8;x<192;x+=2){ int q=BuildingGeometry.SquareOf(x,y); if(!Earth(q)||busy.Contains(q)) continue; int At(int dx,int dy)=>BuildingGeometry.SquareOf(x+2*dx,y+2*dy);
    foreach(var (dx,dy) in new[]{(1,0),(-1,0),(0,1),(0,-1)}){ if(was[At(-dx,-dy)]!=Slab||!Earth(At(dx,dy))||!Earth(At(2*dx,2*dy))||!Earth(At(dy,dx))||!Earth(At(-dy,-dx))||was[At(-dx+dy,-dy+dx)]!=Slab||was[At(-dx-dy,-dy-dx)]!=Slab) continue; int along=(dx!=0?y:x)/2, across=(dx!=0?x:y); uint h=(uint)((along/7*6007+across*50021+dx*13+dy*37)*2654435761L>>11)%100; if(h<55&&along%7<3+h%3&&along%7>0) more.Add(q); } }
   foreach(int q in more){ g[q]=g[q]&0xFFFF0000|(uint)Slab; was[q]=Slab; } n+=more.Count;
   foreach(int q in gone){ g[q]=g[q]&0xFFFF0000|Ground(q); was[q]=(int)Ground(q); } n+=gone.Count; }
  for(int y=2;y<198;y+=2) for(int x=2;x<198;x+=2) if(was[BuildingGeometry.SquareOf(x,y)]==118&&(x*7+y*13)%11==0) g[BuildingGeometry.SquareOf(x,y)]=g[BuildingGeometry.SquareOf(x,y)]&0xFFFF0000|123;
  for(int y=2;y<198;y+=2) for(int x=2;x<198;x+=2){ int q=BuildingGeometry.SquareOf(x,y); int At(int dx,int dy)=>BuildingGeometry.SquareOf(x+2*dx,y+2*dy); bool S(int dx,int dy)=>was[At(dx,dy)] is >=132 and <=135; uint dice=(uint)(q*2654435761L>>9)%97; int put=0;
   if(was[q]==Slab){ if(dice<3) put=135; else if(dice<5) put=134; }
   else if(Earth(q)){ bool xm=S(-1,0),xp=S(1,0),ym=S(0,-1),yp=S(0,1); bool two=dice%2==0;
    if(xm&&xp||ym&&yp) put=Slab; else if(xm&&ym) put=136; else if(xp&&ym) put=137; else if(xp&&yp) put=138; else if(xm&&yp) put=139; else if(xm) put=two?140:141; else if(xp) put=two?142:143; else if(yp) put=two?144:145; else if(ym) put=two?146:147;
    else if(S(1,-1)) put=148; else if(S(1,1)) put=149; else if(S(-1,-1)) put=150; else if(S(-1,1)) put=151; }
   if(put>0){ g[q]=g[q]&0xFFFF0000|(uint)put; n++; } } Console.WriteLine("trottoir abime : "+n+" dalles"); return n; }
 public const int Slab=132; public static void Slabs(Town t,int x0,int y0,int x1,int y1)=>Floor(t,Slab,x0,y0,x1,y1);
 /// Another wing for a house already standing: the walls between the two go, the roofs join.
 static void Wing(Town t,string fam,int x0,int y0,int x1,int y1){ var m=BuildingMerge.Find(t.M,0,T.Db,Prog.Styles,Prog.Styles.First(z=>z.Family==fam),x0,y0,x1,y1); if(m==null){ t.Log.Add($"False: pas d'aile {fam} {x0},{y0}"); return; } var d=m.Draw(); t.Log.Add($"aile {x0},{y0}-{x1},{y1} {d.Done} {d.Message}"); }
 /// Fitted carpet from wall to wall, given by the lines of the walls. Its tiles have a dark edge for each side (1893 back, 1894 front, 1895 right, 1896 left) and for each corner (1897 to 1900); the middle is plain (1892).
 public static void Moquette(Town t,int x0,int y0,int x1,int y1){ int a=(x0+1)/2,b=(x1-1)/2,c=(y0+1)/2,d=(y1-2)/2;   // the last row lies under the front wall and would show outside
   for(int sy=c;sy<=d;sy++) for(int sx=a;sx<=b;sx++){ bool n=sy==c,s=sy==d,w=sx==a,e=sx==b; int f=n&&w?1899:n&&e?1897:s&&w?1898:s&&e?1900:n?1893:s?1894:w?1896:e?1895:1892; int q=sy*100+(99-sx); t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|(uint)f; } }
 public const int PlazaX=109,PlazaY=71; public static MapObject Basin,Bucket,Board,LoweChest,Urn,Plaque,Books,Trunk;
 static Town Palace(){ var t=Read(1); Raze(t,58,75,103,146); Raze(t,94,54,122,82); Gone(t,96,60,124,90,Junk); Gone(t,106,111,118,120,Junk);
  foreach(var o in t.M.Objects[0].Where(o=>o.Pid>>24==3&&Town.Art(o).StartsWith("fen")||Hx(o.Tile)>=98&&Hx(o.Tile)<=114&&Hy(o.Tile)>=66&&Hy(o.Tile)<=85&&o.Pid>>24!=5).ToList()) t.M.RemoveObject(o);
  foreach(var o in t.M.Objects[0].Where(o=>o.Pid>>24==2&&Hx(o.Tile)>=103&&Hx(o.Tile)<=112&&Hy(o.Tile)>=111&&Hy(o.Tile)<=120&&!Town.Art(o).StartsWith("weed")).ToList()) t.M.RemoveObject(o);
  Raze(t,146,56,172,84); Raze(t,145,120,166,144);   // half a house, cut by the edge of the map of Fallout 1: a wide screen shows it. The black cave tiles (62 to 71) that marked that edge are gone too (Read)
  int grass=(int)(T.Map("NCR2.MAP").Tiles[0][BuildingGeometry.SquareOf(98,96)]&0xFFFF); const string A="adobe",B="brick";
  // the governor's palace: a long house of stone with its hall thrown forward, and a garden on each side of the door. The inner walls end on the straight front wall: on the corner of the wing they left a hole (Fabien).
  Pavement(t,63,85,97,109); Floor(t,grass,64,102,70,107); Floor(t,grass,88,102,96,107); House0(t,A,63,85,97,101); Wing(t,A,73,95,85,109); Wall(t,A,false,71,85,101); Wall(t,A,false,87,85,101); foreach(var (x,y) in new[]{(79,109),(71,93),(87,93)}) t.Door(x,y);
  foreach(var (x,y) in new[]{(67,101),(93,101)}) t.Door(x,y,false);
  Moquette(t,71,85,87,101); Moquette(t,73,99,85,109); for(int sx=37;sx<=42;sx++) for(int sy=49;sy<=50;sy++){ int q=sy*100+(99-sx); t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|1892u; } Moquette(t,87,85,97,101);
  // the hall is the council room: the long black table of the Congress (NCR2) under the flag, a chair for everybody, and benches by the door for those who wait
  t.CopyBox("NCR2.MAP",0,149,90,157,104,77,88,o=>o.Pid>>24==2&&((o.Pid&0xffffff) is 67 or 344||T.Art.ResolveObjectArt(o.Fid) is string a&&(a.Contains("brotbl")||a.Contains("/ss1"))));
  Plaque=t.S(2076,79,86,0,false); Many(t,false,(246,73,87),(246,85,87)); foreach(var (x,y) in new[]{(75,103),(83,103)}) t.Put(3,1518,x,y); Many(t,true,(1604,73,97),(1604,85,97),(382,77,107),(382,81,107)); t.S(596,73,91);
  Many(t,true,(659,67,91),(659,67,95)); foreach(int y in new[]{90,92,94,96}) t.S(673,70,y); t.S(668,66,88); Many(t,false,(248,70,87)); Books=t.Put(0,145,67,86);
  t.S(1643,91,92); t.S(39,91,89); t.Put(0,145,94,86); Many(t,false,(248,89,87),(382,96,99)); t.S(229,95,96); Trees(t,(66,104),(93,104)); Many(t,true,(1603,69,112),(1603,89,112),(1657,99,113)); Many(t,false,(1658,102,108));
  // the court, in brick: one enters behind the public, the benches look at the judge, who sits under the flag at the far end; the witness stands on one side, the clerk writes on the other. The police and its cell are in the other wing.
  Pavement(t,63,121,101,137); Pavement(t,63,131,77,145); House0(t,B,63,121,101,137); Wing(t,B,63,131,77,145); Wall(t,B,false,77,121,137); Wall(t,B,true,137,63,77); foreach(var (x,y) in new[]{(90,137),(77,128),(70,137),(70,145)}) t.Door(x,y); t.Door(83,137,false); t.Door(97,137,false); t.Door(63,127,false); t.Door(63,141,false);
  Moquette(t,77,121,101,137); foreach(int x in new[]{81,84,87}) foreach(int y in new[]{124,131}) t.S(525,x,y);
  t.S(1644,96,127); t.S(672,99,127); Many(t,false,(2077,101,125),(246,100,122),(246,100,133),(2078,84,122),(248,78,122)); t.S(526,92,123); t.S(607,93,133); t.S(673,95,133); Urn=t.Put(0,367,91,127);
  t.S(1643,68,141); t.S(39,68,139); t.Put(0,188,74,139); Many(t,false,(246,65,139),(1228,73,138)); t.S(561,67,124); t.S(561,67,130); t.S(690,75,123); t.S(3,73,131); t.S(663,72,132);
  // the water office, across the way, with the tank that everybody looks at
  Pavement(t,129,113,143,125); House0(t,A,129,113,143,125); t.Door(129,119); t.S(1643,136,118); t.S(39,136,115); Many(t,false,(2078,133,114),(248,141,115)); t.Put(0,188,139,115); t.S(331,136,131);
  // the public fountain, around the statue of the Vault Dweller
  Floor(t,Slab,99,61,119,82); foreach(var (x,y) in new[]{(102,64),(114,64),(102,76),(114,76)}) Floor(t,grass,x-2,y-2,x+1,y+1);
  Basin=t.S(1019,PlazaX,PlazaY,0,false); Basin.Fid=2<<24|Drawn.Clear; Basin.Flags=(Basin.Flags|0x8|0x8000)&~0xF4000;   // flat on the ground, and not see-through as the water of the game is: the engine would paint it gray
  Bucket=t.S(365,PlazaX,PlazaY+5,0,false); t.S(1416,PlazaX,PlazaY); foreach(int h in HexLattice.Disc(H(PlazaX,PlazaY),4)) t.S(67,Hx(h),Hy(h),0,false); Many(t,true,(1603,109,62),(1603,109,80),(1604,101,70),(1604,117,72)); foreach(var (x,y) in new[]{(102,64),(114,64),(102,76),(114,76)}) Many(t,false,(943,x-1,y),(944,x,y-1),(943,x+1,y));
  return t; }

 // ---- Killian's quarter
 static Town Quarter(){ var t=Read(2); Raze(t,24,92,49,120); Raze(t,151,102,172,130); Raze(t,74,18,104,43);   // the same, on three sides
  Raze(t,62,60,124,113); Gone(t,84,114,140,150,1,5,6,7,101,396,397,398,399,220,221,222,223); Gone(t,130,104,142,112,Junk);
  const string B="brick"; House(t,B,75,77,117,105,100,105);
  Wall(t,B,true,89,75,117); foreach(int x in new[]{85,95,107}) Wall(t,B,false,x,77,89); Wall(t,B,true,95,75,89); Wall(t,B,false,89,95,105); Wall(t,B,true,95,107,117); Wall(t,B,false,107,95,105);
  foreach(var (x,y) in new[]{(80,89),(90,89),(101,89),(112,89),(82,95),(112,95)}) t.Door(x,y);
  foreach(var (x,y) in new[]{(80,105),(112,105)}) t.Door(x,y,false); foreach(int y in new[]{83,100}) t.Door(75,y,false);
  // four rooms at the back: a real bed, a chest of drawers, a rug, a lamp
  // carpet from wall to wall, in the rooms as in the lobby; the dining room keeps its boards
  foreach(var (a,b) in new[]{(75,85),(85,95),(95,107),(107,117)}) Moquette(t,a,77,b,89); Moquette(t,75,89,117,95); Moquette(t,89,95,107,105); Moquette(t,75,95,89,105); 
  // the lobby opens on the corridor: one carpet, no edge across the middle and no bare board left at the end of it (Fabien)
  for(int sy=46;sy<=48;sy++) for(int sx=45;sx<=(sy==47?54:53);sx++){ /* 54,47: the bare board behind the lamp */ int q=sy*100+(99-sx); t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|(sy==48&&sx==45?1896u:sy==48&&sx==53?1895u:1892u); }
  foreach(int x in new[]{76,86,96,108}){ t.S(34,x+5,80); Many(t,false,(248,x+3,78)); t.S(662,x+2,86); }
  // the lobby: the desk faces the door, armchairs round a low table, the red carpet runs out to the street
  t.S(1643,95,99); t.S(39,95,96); Many(t,false,(248,91,97),(248,105,97),(2076,93,90),(382,105,96),(382,91,103)); t.S(659,103,99); t.S(229,102,96);
  // the suite, and the dining room with its bottles
  t.S(37,84,99); Many(t,false,(248,77,97)); t.S(1644,78,101); t.S(230,79,103);
  foreach(int x in new[]{110,115}){ t.S(661,x,99); t.S(666,x,96); t.S(676,x,102); } Many(t,false,(248,116,96));
  // the pavement of the capital runs along the front, with its kerb and its street lamps
  { var src=T.Map("NCR1.MAP"); for(int y=106;y<=112;y+=2) for(int x=74;x<=118;x+=2){ uint f=src.Tiles[0][BuildingGeometry.SquareOf(100+x%4,y-16)]&0xFFFF; if(y==106) f=132; int q=BuildingGeometry.SquareOf(x,y); if(f!=1&&f<3500&&!(f>=232&&f<=250)&&!(f>=191&&f<=198)) t.M.Tiles[0][q]=t.M.Tiles[0][q]&0xFFFF0000|f; } t.Log.Add("trottoir "+string.Join(" / ",Enumerable.Range(44,6).Select(k=>k*2+": "+string.Join(",",new[]{84,86,100,120,122}.Select(x=>src.Tiles[0][BuildingGeometry.SquareOf(x,k*2)]&0xFFFF))))); }
  Many(t,true,(292,92,109),(292,112,109),(246,94,107),(246,105,108)); foreach(int x in new[]{78,82,86,108,114}) foreach(int d in new[]{0,1}) t.S(943+d,x+d,107,0,false);
  LoweChest=t.Put(0,128,113,83); Trunk=t.Put(0,128,102,83); Many(t,false,(875,104,106)); foreach(var o in t.M.Objects[0].Where(o=>o.Pid==(2<<24|582))) o.Fid=2<<24|Drawn.Darkwaters;
  // behind it, the dormitory of the clerks who follow the delegates
  House(t,"shack",87,57,111,69,100,69); foreach(int x in new[]{91,96,101,106}) t.S(629,x,60); t.Put(0,188,109,58); t.S(4,95,65); t.S(663,94,66); t.S(248,108,62,0,false);
  return t; }

 static void Shots(Town t,string name,int x,int y){ Grid.Shot(t.M,0,"shots/"+name+".png",2000,1250,H(x,y),0.62f,false,10); T.Shot(t.M,0,"shots/"+name+"t.png",2000,1250,H(x,y),0.62f); }
 /// The ways out of Fallout 1, where they were: orange to the world map, green to the next part of the town. Each arrival is the one of the old game.
 static void Exits(Town t,int k,int[] number){ var old=FalloutMapIO.ReadBytes(File.ReadAllBytes(Path.Combine(Folder,From[k]+".map")),T.Db.SubtypeOf); int n=0; foreach(var o in old.Objects[0].Where(o=>o.Tile>=0&&PidUtil.IsExitGrid(o.Pid))){ var c=o.Clone(); c.Elevation=0; c.Id=t.M.AllocateObjectId(); c.Sid=-1; c.ScriptIndex=-1; int to=o.Data[1]; if(to<0){ c.Data[1]=-2; c.Data[2]=-1; c.Data[3]=0; c.Data[4]=-1; } else c.Data[1]=number[to==10?0:to==11?1:2]; t.M.Objects[0].Add(c); n++; } t.Log.Add("sorties "+n); }
 /// Fallout 1 let one walk off the painted ground, into the black. The edge is closed as in the other maps: an unseen block on every black hex that touches the ground.
 static void Edge(Town t){ var m=t.M; bool Black(int h)=>(m.Tiles[0][BuildingGeometry.SquareOf(Hx(h),Hy(h))]&0xFFFF)<=1; var b=CaveCheck.Blocked(m,0,T.Db); int n=0; for(int y=1;y<199;y++) for(int x=1;x<199;x++){ int h=H(x,y); if(!Black(h)||b.Contains(h)||!HexLattice.Ring1(h).Any(z=>!Black(z))) continue; t.S(344,x,y,0,false); n++; } t.Log.Add("bord ferme "+n); }
 public static Town[] All(int[] number){ var all=new[]{Gate(),Palace(),Quarter()}; for(int k=0;k<3;k++) { Exits(all[k],k,number); Gates.Junk(all[k].M,k); Edge(all[k]); Rough(all[k]); } return all; }
 public static void Shoot(Town[] all){ for(int k=0;k<3;k++) Shots(all[k],"dep"+(k+1),98,102); T.Shot(all[1].M,0,"shots/dz1.png",1900,1200,H(82,112),1f,false); T.Shot(all[1].M,0,"shots/dz3.png",1900,1200,H(110,78),1f,false); T.Shot(all[2].M,0,"shots/dz2.png",1900,1200,H(100,104),1f,false); T.Shot(all[0].M,0,"shots/dz0.png",1900,1200,H(108,100),1f,false); T.Shot(all[0].M,0,"shots/dz4.png",1900,1200,H(104,126),1f,true); }
 public static void Look(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); foreach(int f in new[]{Drawn.Clear,Drawn.Darkwaters}) Console.WriteLine(T.Art.ResolveObjectArt(2<<24|f)+" "+(T.Vfs.ReadFile(T.Art.ResolveObjectArt(2<<24|f)??"")?.Length??-1)); Prog.Learn(); var all=All(new[]{0,1,2}); for(int k=0;k<3;k++){ foreach(var l in all[k].Log) Console.WriteLine(l); Console.WriteLine(Files[k]+" "+all[k].M.Objects[0].Count+" objets, arrivee "+Hx(all[k].M.EnteringTile)+","+Hy(all[k].M.EnteringTile)); } Shoot(all); }
}
