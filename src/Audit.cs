using System; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// ./build.sh audit CARTE... : what nobody should find on a finished map, on every level: people in a wall, on a door or on the same hex, doors that open on something,
/// containers nobody can reach, rooms with no way in.
public static class Audit {
 static string S(int t)=>BuildingGeometry.Hx(t)+","+BuildingGeometry.Hy(t);
 public static void Run(string[] maps){ foreach(string n in maps){ var m=T.Map(n+".MAP"); for(int e=0;e<3;e++){ var all=m.Objects[e].Where(o=>o.Tile>=0).ToList(); if(all.Count<5) continue; void Say(string s)=>Console.WriteLine(n+" "+e+" "+s);
   var walls=CaveCheck.Blocked(m,e,T.Db); var doors=all.Where(o=>BuildingTemplate.IsDoor(T.Db,o.Pid)).ToList(); var b=new HashSet<int>(walls); foreach(var d in doors) b.Remove(d.Tile);
   // the ground one walks on: from the arrival, or the largest piece of an underground level
   var seen=new HashSet<int>(); var parts=new List<HashSet<int>>(); var people=all.Where(o=>o.ObjectType==ObjectType.Critter).ToList(); foreach(int t in people.Select(o=>o.Tile).Concat(doors.Select(o=>o.Tile)).Concat(all.Where(o=>o.Pid>>24==0).SelectMany(o=>HexLattice.Ring1(o.Tile))).Append(e==0?m.EnteringTile:-1)) if(t>=0&&!seen.Contains(t)&&!b.Contains(t)){ var w=CaveCheck.Walk(t,b); seen.UnionWith(w); parts.Add(w); }
   var main=e==0?parts.First(p=>p.Contains(m.EnteringTile)):parts.OrderByDescending(p=>p.Count).First(); foreach(var p in parts.Where(p=>p!=main)) Say($"piece fermee : {p.Count} cases vers {S(p.OrderBy(x=>x).ElementAt(p.Count/2))}");
   var solid=new HashSet<int>(all.Where(o=>o.ObjectType==ObjectType.Wall||(o.ObjectType==ObjectType.Scenery&&(o.Flags&0x10)==0&&!BuildingTemplate.IsDoor(T.Db,o.Pid))).Select(o=>o.Tile));
   foreach(var o in people){ if(solid.Contains(o.Tile)) Say("dans un mur ou un meuble : "+Town.Art(o)+" "+S(o.Tile)+" sur "+string.Join("+",all.Where(z=>z.Tile==o.Tile&&z!=o).Select(Town.Art))); if(doors.Any(d=>d.Tile==o.Tile)) Say("sur une porte : "+Town.Art(o)+" "+S(o.Tile)); }
   foreach(var g in people.GroupBy(o=>o.Tile).Where(g=>g.Count()>1)) Say("meme case : "+string.Join("+",g.Select(Town.Art))+" "+S(g.Key));
   foreach(var d in doors){ var free=HexLattice.Ring1(d.Tile).Where(t=>main.Contains(t)&&!doors.Any(z=>z.Tile==t)).ToList(); bool two=free.Any(x=>free.Any(y=>y!=x&&!HexLattice.Ring1(x).Contains(y))); if(!two) Say("porte bouchee : "+Town.Art(d)+" "+S(d.Tile)+" cases libres autour "+free.Count); }
   foreach(var c in all.Where(o=>o.Pid>>24==0&&T.Db.TryGet(o.Pid,out var p)&&p.SubtypeName=="Container")) if(!HexLattice.Ring1(c.Tile).Append(c.Tile).Any(main.Contains)) Say("conteneur hors d'atteinte : "+Town.Art(c)+" "+S(c.Tile));
   Say($"{people.Count} personnes, {doors.Count} portes, {main.Count} cases"); } } }
}
