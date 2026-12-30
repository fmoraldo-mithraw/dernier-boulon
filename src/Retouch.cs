using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Fabien's retouches by hand. The maps are built from code, so a piece of furniture moved with the mouse in SHELTER would be lost
/// at the next build. Collect compares the maps he edited (those in the game's mods folder) with the copy kept of what install.sh
/// put there, and writes every object that moved into retouches/CARTE.txt ("level type id x y -> x y"); Apply replays those lines
/// at the end of each build, after everything else.
public static class Retouch {
 static string Dir=>Paths.Full(Environment.GetEnvironmentVariable("RETOUCHES_DIR")??"retouches");
 static IEnumerable<(int Pid,int Tile,int Map,int Hex,int Level,int Turn)> Exits(FalloutMap m,int e)=>m.Objects[e].Where(o=>o.Tile>=0&&PidUtil.IsExitGrid(o.Pid)).Select(o=>(o.Pid,o.Tile,o.Data[1],o.Data[2],o.Data[3],o.Data[4]));
 static string FileOf(string map)=>Path.Combine(Dir,Scenes.Disk(Path.GetFileNameWithoutExtension(map)).ToUpperInvariant()+".txt");
 /// One "== releve" line opens each reading. Inside a reading every object is found first and changed after, so that two that swap places are not mixed up.
 public static int Apply(FalloutMap m,string map){ string f=FileOf(map); if(!File.Exists(f)) return 0; int n=0,lost=0; var acts=new List<Action>(); var used=new HashSet<MapObject>(); var gone=new List<MapObject>(); var fresh=new List<MapObject>();
  void Flush(){ foreach(var z in acts) z(); acts.Clear(); used.Clear();
   // A container swapped for another one beside it: what it held goes into the new one.
   foreach(var g in gone.Where(g=>g.Inventory.Count>0&&g.Pid>>24==0)){ var to=fresh.Where(z=>z.Pid>>24==0&&z.Elevation==g.Elevation&&z.Inventory.Count==0&&T.Db.SubtypeOf(z.Pid)==T.Db.SubtypeOf(g.Pid)&&Dist(z.Tile,g.Tile)<=8).OrderBy(z=>Dist(z.Tile,g.Tile)).FirstOrDefault();
    if(to==null){ Console.WriteLine("RETOUCHE "+map+": un contenant plein a disparu ("+(g.Pid&0xffffff)+")"); continue; } to.Inventory.AddRange(g.Inventory); to.InventoryCapacity=Math.Max(to.InventoryCapacity,g.InventoryCapacity); Console.WriteLine("RETOUCHE "+map+": contenu passe de "+(g.Pid&0xffffff)+" a "+(to.Pid&0xffffff)+" : "+string.Join(", ",g.Inventory.Select(i=>i.Quantity+" x "+(T.Db.TryGet(i.Item.Pid,out var q)?q.Name:i.Item.Pid.ToString())))); }
   gone.Clear(); fresh.Clear(); }
  foreach(string raw in File.ReadAllLines(f)){ if(raw.StartsWith("==")){ Flush(); continue; } string l=raw.Split('#')[0].Trim(); if(l.Length==0) continue; string[] p=l.Split(new[]{' ','\t'},StringSplitOptions.RemoveEmptyEntries); int I(int i)=>int.Parse(p[i]);
   try {
    if(p[0]=="entree"){ m.EnteringElevation=I(1); m.EnteringTile=BuildingGeometry.Tile(I(2),I(3)); m.EnteringRotation=I(4); n++; continue; }   // where the player arrives
    if(p[0]=="sol"){ m.Tiles[I(1)][I(2)]=Convert.ToUInt32(p[3],16); n++; continue; }   // a square of floor and roof
    int e=I(0),pid=I(1)<<24|I(2);
    if(p[3]=="+"){ if(!T.Db.TryGet(pid,out var pr)) throw new Exception("prototype"); var add=MapObjectFactory.CreateFromProto(m,pr,BuildingGeometry.Tile(I(4),I(5)),e,p.Length>6?I(6):0,false);
     if(PidUtil.IsExitGrid(pid)){ if(p.Length>10) for(int i=0;i<4;i++) add.Data[1+i]=I(7+i); }   // map, hex, level and side it leads to
     else if(p.Length>10){ add.Fid=Convert.ToInt32(p[7],16); add.Flags=Convert.ToInt32(p[8],16); add.Frame=I(9); }
     fresh.Add(add); acts.Add(()=>{ m.Objects[e].Add(add); if(!PidUtil.IsExitGrid(pid)&&p.Length>10&&I(10)>=0) m.AttachObjectScript(add,I(10)); }); n++; continue; }
    if(p[5]!="->") throw new Exception("fleche");
    int from=BuildingGeometry.Tile(I(3),I(4)); var o=m.Objects[e].FirstOrDefault(z=>z.Pid==pid&&z.Tile==from&&!used.Contains(z)); if(o==null&&pid>>24==1) o=m.Objects[e].FirstOrDefault(z=>z.Pid>>24==1&&Math.Abs(z.Pid-pid)==1&&z.Tile==from&&!used.Contains(z))??m.Objects[e].FirstOrDefault(z=>Courage.Soldier(z)&&z.Tile==from&&!used.Contains(z));   // the same person, given the prototype of the other sex, or that of a soldier (Courage.cs) since
    if(o==null){ lost++; Console.WriteLine("RETOUCHE perdue "+map+": "+raw+"   (plus rien de ce type sur cette case : le code a change)"); continue; } used.Add(o);
    if(p[6]=="-"){ gone.Add(o); acts.Add(()=>m.RemoveObject(o)); } else { int to=BuildingGeometry.Tile(I(6),I(7)), side=p.Length>8?I(8):o.Rotation; acts.Add(()=>{ o.Tile=to; o.Rotation=side; }); } n++;
   } catch(Exception x){ lost++; Console.WriteLine("RETOUCHE illisible "+map+": "+raw+" ("+x.Message+")"); } }
  Flush(); Console.WriteLine("retouches "+map+": "+n+(lost>0?" appliquees, "+lost+" perdues":" appliquees")); return n; }
 /// Everything that differs between two map files, also what Collect does not keep: floor and roof, shifts in pixels, flags, pictures,
 /// objects added or deleted, inventories. For finding out what a save of the editor really wrote.
 public static void Diff(string fa,string fb){ FalloutMap a=FalloutMapIO.ReadBytes(File.ReadAllBytes(fa),T.Db.SubtypeOf), b=FalloutMapIO.ReadBytes(File.ReadAllBytes(fb),T.Db.SubtypeOf);
  Console.WriteLine("octets : "+new FileInfo(fa).Length+" / "+new FileInfo(fb).Length+(File.ReadAllBytes(fa).AsSpan().SequenceEqual(File.ReadAllBytes(fb))?" (identiques)":" (differents)"));
  for(int e=0;e<3;e++){ int fl=0,ro=0; if(a.Tiles[e]!=null&&b.Tiles[e]!=null) for(int s=0;s<a.Tiles[e].Length&&s<b.Tiles[e].Length;s++){ if((a.Tiles[e][s]&0xFFFF)!=(b.Tiles[e][s]&0xFFFF)) fl++; if((a.Tiles[e][s]>>16)!=(b.Tiles[e][s]>>16)) ro++; }
   string Key(MapObject o)=>$"{o.Pid>>24}:{o.Pid&0xffffff} case {BuildingGeometry.Hx(o.Tile)},{BuildingGeometry.Hy(o.Tile)} cote {o.Rotation} decalage {o.X},{o.Y} image {o.Fid:X} vue {o.Frame} drapeaux {o.Flags:X} script {o.ScriptIndex} contenu {o.Inventory.Count}";
   var ka=a.Objects[e].Select(Key).ToList(); var kb=b.Objects[e].Select(Key).ToList(); foreach(string k in ka.ToList()) if(kb.Remove(k)) ka.Remove(k);
   Console.WriteLine($"niveau {e} : {a.Objects[e].Count} / {b.Objects[e].Count} objets, sol different sur {fl} carres, toit sur {ro}, {ka.Count} objet(s) seulement dans le premier, {kb.Count} seulement dans le second");
   foreach(string k in ka.Take(30)) Console.WriteLine("  - "+k); foreach(string k in kb.Take(30)) Console.WriteLine("  + "+k); } }
 /// Self-test on a copy: moves the arrival, takes ten exit grids away, adds one, saves, collects, replays on the first map, compares.
 public static void Test(string map,string tmp){ string ea=Path.Combine(tmp,"edite"),ba=Path.Combine(tmp,"base"); Environment.SetEnvironmentVariable("RETOUCHES_DIR",Path.Combine(tmp,"retouches")); if(Directory.Exists(tmp)) Directory.Delete(tmp,true); Directory.CreateDirectory(ea); Directory.CreateDirectory(ba);
  string n=Path.GetFileName(map); byte[] raw=File.ReadAllBytes(map); File.Copy(map,Path.Combine(ba,n)); var m=FalloutMapIO.ReadBytes(raw,T.Db.SubtypeOf);
  m.EnteringTile=BuildingGeometry.Tile(90,100); m.EnteringRotation=4; var g=m.Objects[0].Where(o=>PidUtil.IsExitGrid(o.Pid)).Take(11).ToList(); var last=g[10]; foreach(var o in g.Take(10)) m.RemoveObject(o); last.Tile=BuildingGeometry.Tile(95,101); last.Data[1]=-2;
  File.WriteAllBytes(Path.Combine(ea,n),FalloutMapIO.WriteBytes(m,T.Db.SubtypeOf)); Collect(ea,ba); var r=FalloutMapIO.ReadBytes(raw,T.Db.SubtypeOf); Apply(r,n);
  bool ok=r.EnteringTile==m.EnteringTile&&r.EnteringRotation==4&&r.EnteringElevation==m.EnteringElevation&&Exits(r,0).OrderBy(x=>x).SequenceEqual(Exits(m,0).OrderBy(x=>x))&&r.Objects.Select(l=>l.Count).SequenceEqual(m.Objects.Select(l=>l.Count));
  Console.WriteLine("ESSAI "+(ok?"OK":"RATE")+" grilles "+Exits(r,0).Count()+" / "+Exits(m,0).Count()); }
 static long Dist(int a,int b){ long dx=BuildingGeometry.Hx(a)-BuildingGeometry.Hx(b),dy=BuildingGeometry.Hy(a)-BuildingGeometry.Hy(b); return dx*dx+dy*dy; }
 /// Reads what moved. Moves, turns, objects added or deleted, floor squares, the arrival point and exit grids; only the contents of an added object are not kept.
 public static void Collect(string editedDir,string builtDir){ builtDir=builtDir??Paths.Full("work/installe");
  if(!Directory.Exists(builtDir)){ Console.WriteLine("Pas de reference (work/installe) : install.sh la garde a chaque installation."); Console.WriteLine("0 retouche(s)"); return; }
  if(editedDir==null){ string g=Path.Combine(builtDir,"jeu.txt"); if(File.Exists(g)) editedDir=Path.Combine(File.ReadAllText(g).Trim(),"mods","dernier_boulon","maps"); }
  if(editedDir==null||!Directory.Exists(editedDir)){ Console.WriteLine("Dossier des cartes retouchees ? "+editedDir); Console.WriteLine("0 retouche(s)"); return; }
  Directory.CreateDirectory(Dir); int total=0;
  foreach(string f in Directory.GetFiles(editedDir).Where(x=>x.EndsWith(".map",StringComparison.OrdinalIgnoreCase)).OrderBy(x=>x)){
   string name=Path.GetFileName(f), b=Directory.GetFiles(builtDir).FirstOrDefault(x=>Path.GetFileName(x).Equals(name,StringComparison.OrdinalIgnoreCase)); if(b==null) continue;
   byte[] eb=File.ReadAllBytes(f), bb=File.ReadAllBytes(b); if(eb.AsSpan().SequenceEqual(bb)) continue;
   FalloutMap ed=FalloutMapIO.ReadBytes(eb,T.Db.SubtypeOf), bu=FalloutMapIO.ReadBytes(bb,T.Db.SubtypeOf); var lines=new List<string>(); int other=0;
   if(ed.EnteringTile!=bu.EnteringTile||ed.EnteringElevation!=bu.EnteringElevation||ed.EnteringRotation!=bu.EnteringRotation) lines.Add($"entree {ed.EnteringElevation} {BuildingGeometry.Hx(ed.EnteringTile)} {BuildingGeometry.Hy(ed.EnteringTile)} {ed.EnteringRotation}");
   for(int e=0;e<3;e++){
    // Exit grids: taken away, added, or leading elsewhere (one taken away and one added on the same hex).
    var xa=Exits(bu,e).ToList(); var xb=Exits(ed,e).ToList(); foreach(var x in xa.ToList()) if(xb.Remove(x)) xa.Remove(x);
    foreach(var x in xa) lines.Add($"{e} {x.Pid>>24} {x.Pid&0xffffff} {BuildingGeometry.Hx(x.Tile)} {BuildingGeometry.Hy(x.Tile)} -> -");
    foreach(var x in xb) lines.Add($"{e} {x.Pid>>24} {x.Pid&0xffffff} + {BuildingGeometry.Hx(x.Tile)} {BuildingGeometry.Hy(x.Tile)} 0 {x.Map} {x.Hex} {x.Level} {x.Turn}");
    if(bu.Tiles[e]!=null&&ed.Tiles[e]!=null) for(int s=0;s<bu.Tiles[e].Length;s++) if(bu.Tiles[e][s]!=ed.Tiles[e][s]) lines.Add($"sol {e} {s} {ed.Tiles[e][s]:X}");
    // Two objects are the same one only with the same prototype, picture, script and contents: two neighbours of one kind must not take each other's place.
    string Kind(MapObject o)=>o.Pid+"/"+(o.Fid&0x0FFFFFFF)+"/"+o.ScriptIndex+"/"+string.Join(",",o.Inventory.Select(i=>i.Item.Pid+"x"+i.Quantity));
    var A=bu.Objects[e].Where(o=>o.Tile>=0&&!PidUtil.IsExitGrid(o.Pid)).GroupBy(Kind).ToDictionary(g=>g.Key,g=>g.ToList());
    var B=ed.Objects[e].Where(o=>o.Tile>=0&&!PidUtil.IsExitGrid(o.Pid)).GroupBy(Kind).ToDictionary(g=>g.Key,g=>g.ToList());
    foreach(string k in A.Keys.Union(B.Keys).OrderBy(x=>x,StringComparer.Ordinal)){ string Head(MapObject o)=>$"{e} {o.Pid>>24} {o.Pid&0xffffff} "; string At(MapObject o)=>BuildingGeometry.Hx(o.Tile)+" "+BuildingGeometry.Hy(o.Tile);
     var a=A.TryGetValue(k,out var la)?la.ToList():new List<MapObject>(); var c=B.TryGetValue(k,out var lb)?lb.ToList():new List<MapObject>();
     foreach(var o in a.ToList()){ int j=c.FindIndex(z=>z.Tile==o.Tile&&z.Rotation==o.Rotation); if(j>=0){ c.RemoveAt(j); a.Remove(o); } }   // same place, same side
     foreach(var o in a.ToList()){ int j=c.FindIndex(z=>z.Tile==o.Tile); if(j<0) continue; lines.Add(Head(o)+At(o)+" -> "+At(c[j])+" "+c[j].Rotation); c.RemoveAt(j); a.Remove(o); }   // turned on the spot
     while(a.Count>0&&c.Count>0){ int bi=0,bj=0; long best=long.MaxValue; for(int i=0;i<a.Count;i++) for(int j=0;j<c.Count;j++){ long d=Dist(a[i].Tile,c[j].Tile); if(d<best){ best=d; bi=i; bj=j; } }
      lines.Add(Head(a[bi])+At(a[bi])+" -> "+At(c[bj])+" "+c[bj].Rotation); a.RemoveAt(bi); c.RemoveAt(bj); }
     foreach(var o in a) lines.Add(Head(o)+At(o)+" -> -");
     foreach(var o in c){ lines.Add(Head(o)+"+ "+At(o)+$" {o.Rotation} {o.Fid:X} {o.Flags:X} {o.Frame} {o.ScriptIndex}"); if(o.Inventory.Count>0) other++; } } }
   if(lines.Count>0){ File.AppendAllLines(FileOf(name),new[]{"== releve"}.Concat(lines)); total+=lines.Count; }
   File.Copy(f,b,true);   // this state is now known: the same moves are not read twice
   Console.WriteLine(name+": "+lines.Count+" changement(s)"+(other>0?", "+other+" objet(s) ajoute(s) dont le contenu n'est pas repris":"")); }
  Console.WriteLine(total+" retouche(s) ajoutee(s) dans "+Dir); }
}
