using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Fabien's retouches by hand. The maps are built from code, so a piece of furniture moved with the mouse in SHELTER would be lost
/// at the next build. Collect compares the maps he edited (those in the game's mods folder) with the copy kept of what install.sh
/// put there, and writes every object that moved into retouches/CARTE.txt ("level type id x y -> x y"); Apply replays those lines
/// at the end of each build, after everything else.
public static class Retouch {
 static string Dir=>Paths.Full("retouches");
 static string FileOf(string map)=>Path.Combine(Dir,Path.GetFileNameWithoutExtension(map).ToUpperInvariant()+".txt");
 public static int Apply(FalloutMap m,string map){ string f=FileOf(map); if(!File.Exists(f)) return 0; int n=0,lost=0;
  foreach(string raw in File.ReadAllLines(f)){ string l=raw.Split('#')[0].Trim(); if(l.Length==0) continue; string[] p=l.Split(new[]{' ','\t'},StringSplitOptions.RemoveEmptyEntries);
   if(p.Length>=6&&p[3]=="+"){   // level type id + x y [side]: a blocker the editor laid
    int le=int.Parse(p[0]),pd=int.Parse(p[1])<<24|int.Parse(p[2]); if(!T.Db.TryGet(pd,out var pr)){ Console.WriteLine("RETOUCHE illisible "+map+": "+raw); continue; }
    m.Objects[le].Add(MapObjectFactory.CreateFromProto(m,pr,BuildingGeometry.Tile(int.Parse(p[4]),int.Parse(p[5])),le,p.Length>6?int.Parse(p[6]):0,false)); n++; continue; }
   if(p.Length<7||p[5]!="->"){ Console.WriteLine("RETOUCHE illisible "+map+": "+raw); continue; }
   int e=int.Parse(p[0]),pid=int.Parse(p[1])<<24|int.Parse(p[2]),from=BuildingGeometry.Tile(int.Parse(p[3]),int.Parse(p[4]));
   var o=m.Objects[e].FirstOrDefault(z=>z.Pid==pid&&z.Tile==from); if(o==null){ lost++; Console.WriteLine("RETOUCHE perdue "+map+": "+raw+"   (plus rien de ce type sur cette case : le code a change)"); continue; }
   if(p[6]=="-"){ m.RemoveObject(o); n++; continue; }
   if(p.Length<8){ Console.WriteLine("RETOUCHE illisible "+map+": "+raw); continue; }
   o.Tile=BuildingGeometry.Tile(int.Parse(p[6]),int.Parse(p[7])); if(p.Length>8) o.Rotation=int.Parse(p[8]); n++; }
  Console.WriteLine("retouches "+map+": "+n+(lost>0?" appliquees, "+lost+" perdues":" appliquees")); return n; }
 /// Everything that differs between two map files, also what Collect does not keep: floor and roof, shifts in pixels, flags, pictures,
 /// objects added or deleted, inventories. For finding out what a save of the editor really wrote.
 public static void Diff(string fa,string fb){ FalloutMap a=FalloutMapIO.ReadBytes(File.ReadAllBytes(fa),T.Db.SubtypeOf), b=FalloutMapIO.ReadBytes(File.ReadAllBytes(fb),T.Db.SubtypeOf);
  Console.WriteLine("octets : "+new FileInfo(fa).Length+" / "+new FileInfo(fb).Length+(File.ReadAllBytes(fa).AsSpan().SequenceEqual(File.ReadAllBytes(fb))?" (identiques)":" (differents)"));
  for(int e=0;e<3;e++){ int fl=0,ro=0; if(a.Tiles[e]!=null&&b.Tiles[e]!=null) for(int s=0;s<a.Tiles[e].Length&&s<b.Tiles[e].Length;s++){ if((a.Tiles[e][s]&0xFFFF)!=(b.Tiles[e][s]&0xFFFF)) fl++; if((a.Tiles[e][s]>>16)!=(b.Tiles[e][s]>>16)) ro++; }
   string Key(MapObject o)=>$"{o.Pid>>24}:{o.Pid&0xffffff} case {BuildingGeometry.Hx(o.Tile)},{BuildingGeometry.Hy(o.Tile)} cote {o.Rotation} decalage {o.X},{o.Y} image {o.Fid:X} vue {o.Frame} drapeaux {o.Flags:X} script {o.ScriptIndex} contenu {o.Inventory.Count}";
   var ka=a.Objects[e].Select(Key).ToList(); var kb=b.Objects[e].Select(Key).ToList(); foreach(string k in ka.ToList()) if(kb.Remove(k)) ka.Remove(k);
   Console.WriteLine($"niveau {e} : {a.Objects[e].Count} / {b.Objects[e].Count} objets, sol different sur {fl} carres, toit sur {ro}, {ka.Count} objet(s) seulement dans le premier, {kb.Count} seulement dans le second");
   foreach(string k in ka.Take(30)) Console.WriteLine("  - "+k); foreach(string k in kb.Take(30)) Console.WriteLine("  + "+k); } }
 static long Dist(int a,int b){ long dx=BuildingGeometry.Hx(a)-BuildingGeometry.Hx(b),dy=BuildingGeometry.Hy(a)-BuildingGeometry.Hy(b); return dx*dx+dy*dy; }
 /// Reads what moved. Only moves are kept: an object added or deleted in the editor is reported, not recorded.
 public static void Collect(string editedDir,string builtDir){ builtDir=builtDir??Paths.Full("work/installe");
  if(!Directory.Exists(builtDir)){ Console.WriteLine("Pas de reference (work/installe) : install.sh la garde a chaque installation."); Console.WriteLine("0 retouche(s)"); return; }
  if(editedDir==null){ string g=Path.Combine(builtDir,"jeu.txt"); if(File.Exists(g)) editedDir=Path.Combine(File.ReadAllText(g).Trim(),"mods","dernier_boulon","maps"); }
  if(editedDir==null||!Directory.Exists(editedDir)){ Console.WriteLine("Dossier des cartes retouchees ? "+editedDir); Console.WriteLine("0 retouche(s)"); return; }
  Directory.CreateDirectory(Dir); int total=0;
  foreach(string f in Directory.GetFiles(editedDir).Where(x=>x.EndsWith(".map",StringComparison.OrdinalIgnoreCase)).OrderBy(x=>x)){
   string name=Path.GetFileName(f), b=Directory.GetFiles(builtDir).FirstOrDefault(x=>Path.GetFileName(x).Equals(name,StringComparison.OrdinalIgnoreCase)); if(b==null) continue;
   byte[] eb=File.ReadAllBytes(f), bb=File.ReadAllBytes(b); if(eb.AsSpan().SequenceEqual(bb)) continue;
   FalloutMap ed=FalloutMapIO.ReadBytes(eb,T.Db.SubtypeOf), bu=FalloutMapIO.ReadBytes(bb,T.Db.SubtypeOf); var lines=new List<string>(); int other=0;
   for(int e=0;e<3;e++){
    var A=bu.Objects[e].Where(o=>o.Tile>=0).GroupBy(o=>o.Pid).ToDictionary(g=>g.Key,g=>g.Select(o=>(o.Tile,o.Rotation)).ToList());
    var B=ed.Objects[e].Where(o=>o.Tile>=0).GroupBy(o=>o.Pid).ToDictionary(g=>g.Key,g=>g.Select(o=>(o.Tile,o.Rotation)).ToList());
    foreach(int pid in A.Keys.Union(B.Keys).OrderBy(x=>x)){ string head=$"{e} {pid>>24} {pid&0xffffff} ";
     string At(int tile)=>BuildingGeometry.Hx(tile)+" "+BuildingGeometry.Hy(tile);
     var a=A.TryGetValue(pid,out var la)?new List<(int Tile,int Rotation)>(la):new List<(int Tile,int Rotation)>(); var c=B.TryGetValue(pid,out var lb)?new List<(int Tile,int Rotation)>(lb):new List<(int Tile,int Rotation)>();
     foreach(var t in a.ToList()) if(c.Remove(t)) a.Remove(t);   // same place, same side
     foreach(var t in a.ToList()){ int j=c.FindIndex(z=>z.Tile==t.Tile); if(j<0) continue; lines.Add(head+At(t.Tile)+" -> "+At(c[j].Tile)+" "+c[j].Rotation); c.RemoveAt(j); a.Remove(t); }   // turned on the spot
     while(a.Count>0&&c.Count>0){ int bi=0,bj=0; long best=long.MaxValue; for(int i=0;i<a.Count;i++) for(int j=0;j<c.Count;j++){ long d=Dist(a[i].Tile,c[j].Tile); if(d<best){ best=d; bi=i; bj=j; } }
      lines.Add(head+At(a[bi].Tile)+" -> "+At(c[bj].Tile)+" "+c[bj].Rotation); a.RemoveAt(bi); c.RemoveAt(bj); }
     // The editor lays and lifts unseen blockers when a piece of furniture moves or turns: those are kept. Anything else added or deleted is only reported.
     bool blocker=pid==(2<<24|67)||pid==(3<<24|622);
     foreach(var t in a){ if(blocker) lines.Add(head+At(t.Tile)+" -> -"); else other++; }
     foreach(var t in c){ if(blocker) lines.Add(head+"+ "+At(t.Tile)+" "+t.Rotation); else other++; } } }
   if(lines.Count>0){ File.AppendAllLines(FileOf(name),lines); total+=lines.Count; }
   File.Copy(f,b,true);   // this state is now known: the same moves are not read twice
   Console.WriteLine(name+": "+lines.Count+" deplacement(s)"+(other>0?", "+other+" ajout(s) ou retrait(s) non repris":"")); }
  Console.WriteLine(total+" retouche(s) ajoutee(s) dans "+Dir); }
}
