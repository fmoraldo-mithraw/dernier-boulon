using System; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// The other places of the plot (scenario/LE-COMPLOT.md): Crane's quarry, the cave under the Spring, the fourth level of Vault 48. Drawn here, brought to life in Works.cs. "town donjons" draws them alone.
public static partial class Quarters{
 public static MapObject QuarryPlain,QuarryWall,SpringCrack,GrateIn,CaveRiver,QuarryBook,QuarryPowder,QuarryHole,QuarryUp,QuarryDown,CaveUp,CaveDown,CaveBack,CaveChest,NoOne; public static int QuarryMouth,CaveMouth,NestMouth;
 static readonly Dictionary<string,int> spots=new();
 /// A floor tile of a cave as near as possible to where one would like it, with room around.
 /// What bars the way on a floor; a gate does not, one can open it.
 static HashSet<int> Shut(Town t,int e){ var b=new HashSet<int>(CaveCheck.Blocked(t.M,e,T.Db)); foreach(var o in t.M.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); return b; }
 static int Near(Town t,int e,int from,int x,int y){ var b=Shut(t,e); var w=new HashSet<int>(CaveCheck.Walk(from,b)); return w.Where(z=>HexLattice.Disc(z,2).All(q=>w.Contains(q))).OrderBy(z=>Math.Pow(Hx(z)-x,2)+Math.Pow(Hy(z)-y,2)).First(); }
 static int Cave(Town t,int e,int seed,(int gx,int gy,int n)[] cells,int mx,int my,out MapObject ladder){ t.M.EnsureElevation(e); foreach(var o in t.M.Objects[e].ToList()) t.M.RemoveObject(o); for(int i=0;i<t.M.Tiles[e].Length;i++) t.M.Tiles[e][i]=0x10001; t.E=e;
  var plan=new CavePlan(); foreach(var (gx,gy,n) in cells) plan.PaintCells(gx,gy,n,CavePlan.Floor); var caves=TownBuild.Caves??(TownBuild.Caves=CaveBrush.Learn(T.Vfs,T.Db,T.Art)); var up=caves.Mouths.First(m=>m.Way!=null&&T.Db.SubtypeOf(m.Way.Pid)==3); plan.PlaceEntrance(up,mx,my); var style=caves.Styles.First(z=>z.Maps.Contains("CAVE6"));
  t.Log.Add(CaveGenerator.Generate(t.M,e,T.Db,CaveGenerator.PrepareModules(caves,style,T.Db),plan,seed,caves.Mouths,out int start,T.Art)); foreach(var p in plan.Problems()) Console.WriteLine("grotte "+e+" : "+p); ladder=t.M.Objects[e].First(o=>T.Db.SubtypeOf(o.Pid)==3); dug=new HashSet<MapObject>(t.M.Objects[e]); return start; }
 /// What a floor was made of when the cave had just been dug, before anything was brought in (Make.Unbury).
 static HashSet<MapObject> dug; static void Clear(Town t,int e,int from,HashSet<MapObject> raw){ int was=t.E; t.E=e; Make.Unbury(t.M,e,raw,()=>new HashSet<int>(CaveCheck.Walk(from,Shut(t,e))),t.Move); t.E=was; }
 static MapObject Spot(Town t,string name,int e,int from,int x,int y){ spots[name]=Near(t,e,from,x,y); return null; }
 public static int At(string name)=>spots.TryGetValue(name,out int z)?z:H(100,100);
 /// Crane's quarry: "to the south, my place, for as long as it takes to pay". Fabien: "j'aimerais que la carrière ressemble plus à une carrière, une pelleteuse, des gros cubes de pierre, de grandes cloisons de pierre lisse".
 /// Then, of the first drawing: "j'aime beaucoup le visuel, mais le reste de la map n'est pas cohérent, il faudrait que ce soit comme une falaise". So a cliff closes the north from one side to the other (tools/carriere.py), as on the
 /// mountain maps of the game: natural rock to the west, the sawn corner of the quarry, and the rock again to the east, fourteen rows closer. What is above it is a plateau; every house stands at its foot, along one track.
 /// The first map had a few heaps of stones in a field: this one has a file of its own, so that a game already begun gets it too.
 public const int FaceX=104,FaceY=86,FaceW=30,FaceD=17;
 /// Drawn again at the size of a man (Fabien: "agrandis la carrière, garde de quoi rollback"): the pieces are in the scenes (tools/decoupe.py), the map is CARRIE3. The smaller one is the git tag "carriere-petite"; its drawings are still written (Drawn.Pit), for the games saved in it.
 public static Town Quarry(){ Kind=null; Trail=new[]{(46,109,84,110),(84,110,126,124)}; var want=new[]{("Shed, DESRT11 1",114,132)}; var t=Ground("CARRIE3.MAP",347,58,110,new[]{(62,60,4),(120,72,4),(94,60,3),(62,140,3)},want.Where(z=>Prog.Kit.Lots.Concat(Prog.Kit.Small).Any(k=>k.Label==z.Item1)).ToArray());
  House(t,"patched",57,94,68,105,62,105); House(t,"plaster",99,110,110,121,105,121); House(t,"ware",113,110,123,121,118,121); Pen(t,76,125,94,139,84);
  // nothing grows on the face, nor on the floor of the pit
  Scenes.Bare(t,(x,y)=>(x<FaceX?y>=FaceY-20&&y<=FaceY+5:y>=FaceY+FaceD-20&&y<=FaceY+FaceD+5)||(x>=FaceX-FaceW-2&&x<=FaceX+6&&y>=FaceY&&y<=112));
  // the rock: a wall from one side of the map to the other, thick enough for nobody to look or walk through it
  Scenes.Rock(t,20,FaceX,FaceY-2,FaceY); Scenes.Rock(t,20,FaceX-FaceW,FaceY+1,FaceY+3); Scenes.Rock(t,FaceX,180,FaceY+FaceD-2,FaceY+FaceD+2); Scenes.Rock(t,FaceX,FaceX+3,FaceY,FaceY+FaceD); Scenes.Lay(t,"carriere",FaceX,FaceY);
  // the digger, its bucket against the lower bench, and what it was made to lift
  void Big(string scene,int x,int y,int x0,int x1,int y0,int y1){ Scenes.Lay(t,scene,x,y); Scenes.Rock(t,x+x0,x+x1,y+y0,y+y1); }
  Big("pelleteuse",90,95,-3,3,-3,3); Scenes.Rock(t,91,94,89,91);
  foreach(var (k,x,y) in new[]{(1,78,92),(2,84,91),(0,78,99),(3,100,97),(0,100,103),(2,80,119),(0,66,118),(3,90,117)}) Big("cube"+(k+1),x,y,k==2?-3:-1,k==2?3:1,-1,1);
  // the wall of the yard: whatever was at hand, from the rock to the plain, and one gap for the wagons
  foreach(int y in Enumerable.Range(92,32)) if(y<106||y>113) t.Put(3,y%2==0?144:145,72,y);
  // the house of accounts, tidy; the men's hut, not at all
  QuarryBook=t.S(3,104,115); t.S(666,104,113,0,false); t.S(2320,102,111); t.S(34,107,112); t.Put(0,128,109,114);   /* a bed always stands with its head to the back wall (Fabien), clear of the shelves */ QuarryPowder=t.S(401,121,112);
  t.S(681,65,94); t.S(681,65,96,1); t.S(206,61,95); t.S(4,62,99); t.S(666,62,97);
  Many(t,true,(402,119,111),(403,121,115)); foreach(var (x,y) in new[]{(80,129),(85,129),(90,129),(91,134),(80,134),(86,134)}) t.S(206,x,y); Many(t,false,(1250,83,137),(82,90,136));
  // what falls from the saw, two carts, a fire for the guards of the gate
  Many(t,true,(281,86,106),(280,94,105),(368,82,105),(368,95,112)); Many(t,false,(278,88,102),(279,97,100),(278,86,101),(279,82,97),(278,93,107),(279,88,109),(278,97,106),(279,81,106),(278,97,92),(279,81,95)); Many(t,true,(1,75,104),(366,69,118),(367,69,120),(366,76,117));
  QuarryHole=t.S(584,119,114,0,false); QuarryPlain=t.S(584,70,127,0,false); t.M.EnteringTile=H(58,110);
  // under it: the first gallery, given up when the roof came down. It opens on the plain, and it ends under the powder.
  int es=t.M.EnteringTile; QuarryMouth=Cave(t,1,23,new[]{(5,9,2),(6,8,1),(7,8,1),(8,7,2),(9,7,1),(10,8,1),(11,9,2),(8,9,1),(8,10,2),(12,7,1),(12,6,2)},30,48,out QuarryUp); t.E=1; int d=Near(t,1,QuarryMouth,126,66); QuarryDown=t.S(139,Hx(d),Hy(d)); { int w=Near(t,1,QuarryMouth,104,86); QuarryWall=Pictured(t,1019,Hx(w),Hy(w),Drawn.Clean,false); QuarryWall.Flags=(QuarryWall.Flags|0x8|0x8000)&~0xF4000; } foreach(var (n,x,y) in new[]{("q1",84,78),("q2",92,72),("q3",104,84),("q4",116,94),("q5",120,90),("q6",86,104),("q7",90,108),("q8",122,74)}) Spot(t,n,1,QuarryMouth,x,y); Litter(t,1,QuarryMouth,17); Clear(t,1,QuarryMouth,dug); t.E=0; t.M.EnteringTile=es; t.M.EnteringElevation=0; return t; }
 static void Litter(Town t,int e,int from,int seed){ var b=CaveCheck.Blocked(t.M,e,T.Db); var free=CaveCheck.Walk(from,b).ToList(); var r=new Random(seed); for(int k=0;k<34;k++){ int z=free[r.Next(free.Count)]; t.S(new[]{82,84,83,85,278,279,280,278,279,85}[r.Next(10)],Hx(z),Hy(z),0,false); } }
 /// Under the Spring: where the water comes from, and why four of those graves are not of the army's making.
 public static Town Cavern(){ var t=Ground("GROTTE.MAP",353,100,98,new[]{(66,70,3)},new (string,int,int)[0]);
  CaveMouth=Cave(t,0,31,new[]{(5,9,2),(6,8,1),(7,8,1),(8,8,2),(9,7,1),(10,7,2),(8,10,1),(8,11,2),(11,9,1),(11,10,2),(12,6,2)},30,48,out CaveUp); int d=Near(t,0,CaveMouth,124,66); CaveDown=t.S(584,Hx(d),Hy(d),0,false); foreach(var (n,x,y) in new[]{("c1",84,84),("c2",92,86),("c3",104,72),("c4",110,76),("c5",86,112),("c6",92,116),("c7",114,104),("c8",118,108),("c9",100,80),("t1",122,72),("t2",118,68),("t3",126,74),("ch",128,68)}) Spot(t,n,0,CaveMouth,x,y);
  CaveChest=Trunk(t,0,CaveMouth,106,74); foreach(var (x,y,k) in new[]{(88,92,0),(108,80,1),(88,116,0),(112,108,1)}){ int z=Near(t,0,CaveMouth,x,y); Pond(t,z,k); } Litter(t,0,CaveMouth,19);
  Clear(t,0,CaveMouth,dug); int s0=CaveMouth; NestMouth=Cave(t,1,37,new[]{(6,9,2),(7,8,1),(8,7,2),(9,7,1),(10,7,3),(8,9,1),(8,10,2),(11,10,2),(11,9,1)},34,48,out CaveBack); foreach(var (n,x,y) in new[]{("n1",104,72),("n2",90,72),("n3",110,80),("n4",88,106),("n5",114,104),("e1",108,68),("e2",106,76),("e3",112,72),("b1",116,106)}) Spot(t,n,1,NestMouth,x,y); foreach(var (x,y,k) in new[]{(90,104,1)}) Pond(t,Near(t,1,NestMouth,x,y),k); Litter(t,1,NestMouth,29); foreach(var n in new[]{"e1","e2","e3"}) t.S(84,Hx(At(n))+1,Hy(At(n)),0,false); { int w=Near(t,1,NestMouth,98,74); CaveRiver=Pictured(t,1019,Hx(w),Hy(w),Drawn.Clean,false); CaveRiver.Flags=(CaveRiver.Flags|0x8|0x8000)&~0xF4000; }
  Clear(t,1,NestMouth,dug); t.E=0; t.M.EnteringTile=s0; t.M.EnteringElevation=0; return t; }
 static void Pond(Town t,int tile,int k){ var o=Pictured(t,1019,Hx(tile),Hy(tile),k==0?Drawn.Flood:Drawn.FloodB,false); o.Flags=(o.Flags|0x8|0x8000|unchecked((int)0xA0000000))&~0xF4000; }
 /// Where Ott's line ends: a fold in the hills that no map shows, and a round grating with water running out of it.
 public static Town Ravine(){ var m=T.Map("MOUNTN1.MAP"); m.Name="DEHORS.MAP"; var t=new Town{M=m}; foreach(var o in m.Objects[0].Where(o=>o.Pid>>24==1).ToList()) m.RemoveObject(o);
  foreach(var o in m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).ToList()){ o.Data[1]=-2; o.Data[2]=-1; o.Data[3]=0; o.Data[4]=-1; }
  GrateIn=t.S(584,104,86,0,false); { var o=Pictured(t,1019,102,89,Drawn.Clean,false); o.Flags=(o.Flags|0x8|0x8000)&~0xF4000; } Many(t,true,(281,107,86),(281,101,85),(280,99,88)); Many(t,false,(278,106,89),(279,98,91),(278,104,92));
  m.GlobalVars.Clear(); m.GlobalVars.AddRange(new int[8]); m.EnteringTile=H(83,94); m.EnteringElevation=0; return t; }
 /// Everything the scripts of the second story must know about its caves (where a beast can stand, where a ladder is) is known before they are written.
 public static Town SQuarry,SCavern,SSpring; public static void SoifMaps(){ SQuarry=Quarry(); SCavern=Cavern(); SSpring=Springs(); HuntMaps(); WatchMaps(); DoctorMaps(); }
 public static void LookCamp(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Prog.Learn(); var t=KhanCamp(); Grid.Shot(t.M,0,"shots/ck.png",1900,1300,H(100,102),1f,true,10); }
 public static void LookDungeons(){ if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Drawn.Draw(); T.Open(); if(!T.Vfs.UseMod(Make.Mod)) throw new Exception("mod"); Prog.Learn(); TownBuild.Street=Prog.Kit.Streets.Kinds().FirstOrDefault(k=>Prog.Kit.Streets.Best(k,0).Worn); var q=Quarry(); var c=Cavern(); var rv=Ravine(); T.Shot(rv.M,0,"shots/rv.png",1900,1300,H(100,102),1f,true); var sp=Springs(); T.Shot(sp.M,0,"shots/w1.png",1900,1300,H(100,104),1f,true);
  foreach(var l in q.Log.Concat(c.Log).Where(l=>l.Contains("False"))) Console.WriteLine(l);
  void See(Town t,int e,string n,int start,params (string,MapObject)[] all){ Grid.Shot(t.M,e,"shots/"+n+".png",1900,1300,H(100,99),1f,false,10); var b=CaveCheck.Blocked(t.M,e,T.Db); foreach(var o in t.M.Objects[e].Where(o=>o.Tile>=0&&BuildingTemplate.IsDoor(T.Db,o.Pid))) b.Remove(o.Tile); var w=new HashSet<int>(CaveCheck.Walk(start,b)); Console.WriteLine(n+" : "+w.Count+" cases, depart "+Hx(start)+","+Hy(start)); foreach(var (what,o) in all) Console.WriteLine((HexLattice.Ring1(o.Tile).Any(w.Contains)?"  ":"!!! hors d'atteinte ")+what+" "+Hx(o.Tile)+","+Hy(o.Tile)); }
  See(q,0,"ca0",H(58,110),("registre",QuarryBook),("poudre",QuarryPowder),("trou",QuarryHole),("plaine",QuarryPlain)); See(q,1,"ca1",QuarryMouth,("echelle",QuarryUp),("sortie",QuarryDown),("mur",QuarryWall)); See(c,0,"gr0",CaveMouth,("echelle",CaveUp),("trou",CaveDown),("coffre",CaveChest)); See(c,1,"gr1",NestMouth,("echelle",CaveBack),("riviere",CaveRiver));  Console.WriteLine(string.Join(" ",spots.Select(z=>z.Key+"="+Hx(z.Value)+","+Hy(z.Value)))); }
}
/// The pictures of the quarry (tools/carriere.py). The engine forgets the pixels an object is shifted by: each slice of the face carries, in its own header, the way from the hex it stands on to its place.
static partial class Drawn{ public static readonly int[] Face={221,222,223,224,225,226,227,509,510,511,512,524,525}, Block={514,520,521,522}; public const int Digger=513;
 const int Slice=192, Turn=224; // the width of a slice, and the column where the right wall of the pit ends
 const int OldX=100,OldY=88,OldD=14;   // the smaller quarry, for the games saved in it
 public static (int x,int y) FaceAt(int k){ int col=(k-6)*Slice; return (OldX+(col<0?(int)Math.Round(col/24.0):col>Turn?(int)Math.Round((col-Turn)/24.0):0),OldY+(col>Turn?OldD:col>0?(int)Math.Round(col/16.0):0)); }
 static void Pit(){ var l=ProtoDatabase.SplitLines(T.Vfs.ReadFile("art/scenery/scenery.lst")); void Put(int slot,string file,int dx,int dy){ var d=System.IO.File.ReadAllBytes(Paths.Full("art/depot/"+file+".frm")); for(int i=0;i<6;i++) foreach(var (at,by) in new[]{(10+i*2,dx),(22+i*2,dy)}){ int v=S16(d,at)+by; d[at]=(byte)(v>>8); d[at+1]=(byte)v; } Slot(slot,l[slot].Split(',',' ',';','\t','.')[0].Trim(),d); }
  int corner=BuildingGeometry.Tile(OldX,OldY); for(int k=0;k<Face.Length;k++){ int col=(k-6)*Slice; var (x,y)=FaceAt(k); int at=BuildingGeometry.Tile(x,y); double down=col<=0?-col*.25:col<=Turn?col*.75:Turn*.75-(col-Turn)*.25; Put(Face[k],"front"+k,(int)Math.Round(col-(Gates.X(at)-Gates.X(corner))),(int)Math.Round(down-(Gates.Y(at)-Gates.Y(corner)))); }
  for(int k=0;k<4;k++) Put(Block[k],"bloc"+(k+1),0,0); Put(Digger,"pelle",0,0); } }
