using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
public static partial class Prog { public static void Main(string[] a){ System.Text.Encoding.RegisterProvider(System.Text.CodePagesEncodingProvider.Instance); if(a[0]=="ssl"){ Make.Scripts0(); return; } T.Open(); switch(a[0]){
 case "info": { Console.WriteLine(T.Vfs.ArchiveSummary+" | "+T.Vfs.ModSummary); Console.WriteLine(T.Db.LoadedFileCount+" protos, missing "+T.Db.MissingFileCount+", scripts "+T.Db.ScriptNames.Length);
   var w=WorldLocations.Load(T.Vfs); foreach(var l in w.Locations) Console.WriteLine($"{l.AreaNumber} {l.Name} {l.X},{l.Y} {l.Size} start={l.StartOn} art={l.TownmapArt}/{l.TownmapLabelArt} {string.Join(" ; ",l.Entrances.Select(e=>e.Map+"/"+e.Tile))}"); Console.WriteLine("maps "+w.Maps.Count+" last "+w.Maps.Last().Index+" "+w.Maps.Last().LookupName); break; }
 case "whole": { var m=T.Map(a[1]); T.Whole(m,int.Parse(a[2]),a[3],1600,1000); break; }
 case "cat": { Directory.CreateDirectory(a[1]); foreach(var f in a.Skip(2)){ var d=T.Vfs.ReadFile(f); if(d==null){Console.WriteLine("none "+f);continue;} File.WriteAllBytes(Path.Combine(a[1],Path.GetFileName(f)),d); Console.WriteLine(f+" "+d.Length);} break; }
 case "protos": { foreach(var p in T.Db.Catalog.Where(p=>p.TypeName==a[1]&&(a.Length<3||System.Text.RegularExpressions.Regex.IsMatch(p.Name+" "+p.FileName+" "+T.Art.ResolveObjectArt(p.Fid),a[2],System.Text.RegularExpressions.RegexOptions.IgnoreCase)))) Console.WriteLine($"{p.Pid:X8} {p.Pid&0xffffff} {p.Name} | {p.SubtypeName} | {T.Art.ResolveObjectArt(p.Fid)} | cost {p.Cost} w {p.Weight} hp {p.MaxHp} team {p.Team} ai {p.AiPacket} | {p.Description}"); break; }
 default: Run(a); break; } }
 static partial void Run(string[] a); }
