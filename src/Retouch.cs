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
   if(p.Length<8||p[5]!="->"){ Console.WriteLine("RETOUCHE illisible "+map+": "+raw); continue; }
   int e=int.Parse(p[0]),pid=int.Parse(p[1])<<24|int.Parse(p[2]),from=BuildingGeometry.Tile(int.Parse(p[3]),int.Parse(p[4])),to=BuildingGeometry.Tile(int.Parse(p[6]),int.Parse(p[7]));
   var o=m.Objects[e].FirstOrDefault(z=>z.Pid==pid&&z.Tile==from); if(o==null){ lost++; Console.WriteLine("RETOUCHE perdue "+map+": "+raw+"   (plus rien de ce type sur cette case : le code a change)"); continue; }
   o.Tile=to; n++; }
  Console.WriteLine("retouches "+map+": "+n+(lost>0?" appliquees, "+lost+" perdues":" appliquees")); return n; }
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
    var A=bu.Objects[e].Where(o=>o.Tile>=0).GroupBy(o=>o.Pid).ToDictionary(g=>g.Key,g=>g.Select(o=>o.Tile).ToList());
    var B=ed.Objects[e].Where(o=>o.Tile>=0).GroupBy(o=>o.Pid).ToDictionary(g=>g.Key,g=>g.Select(o=>o.Tile).ToList());
    foreach(int pid in A.Keys.Union(B.Keys).OrderBy(x=>x)){
     var a=A.TryGetValue(pid,out var la)?new List<int>(la):new List<int>(); var c=B.TryGetValue(pid,out var lb)?new List<int>(lb):new List<int>();
     foreach(int t in a.ToList()) if(c.Remove(t)) a.Remove(t);   // those that did not move
     other+=Math.Abs(a.Count-c.Count);
     while(a.Count>0&&c.Count>0){ int bi=0,bj=0; long best=long.MaxValue; for(int i=0;i<a.Count;i++) for(int j=0;j<c.Count;j++){ long d=Dist(a[i],c[j]); if(d<best){ best=d; bi=i; bj=j; } }
      lines.Add($"{e} {pid>>24} {pid&0xffffff} {BuildingGeometry.Hx(a[bi])} {BuildingGeometry.Hy(a[bi])} -> {BuildingGeometry.Hx(c[bj])} {BuildingGeometry.Hy(c[bj])}"); a.RemoveAt(bi); c.RemoveAt(bj); } } }
   if(lines.Count>0){ File.AppendAllLines(FileOf(name),lines); total+=lines.Count; }
   File.Copy(f,b,true);   // this state is now known: the same moves are not read twice
   Console.WriteLine(name+": "+lines.Count+" deplacement(s)"+(other>0?", "+other+" ajout(s) ou retrait(s) non repris":"")); }
  Console.WriteLine(total+" retouche(s) ajoutee(s) dans "+Dir); }
}
