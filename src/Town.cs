using System; using System.IO; using System.Linq; using System.Collections.Generic; using UnityEngine; using OFFalloutEditor;
public class Town {
 public FalloutMap M; public int E=0; public ProtoDatabase Db=T.Db; public List<BuildingTemplate> Styles=Prog.Styles; public EncounterKit Kit=Prog.Kit; public HashSet<MapObject> Mine=new HashSet<MapObject>();
 public static int H(int x,int y)=>BuildingGeometry.Tile(x,y);
 public List<string> Log=new List<string>();
 /// Every house stamped, with its level: Snug uses them.
 /// Furniture Snug must leave where it is: seen on the wall row, a panel of that wall is drawn over it (the mayor's bed).
 public HashSet<MapObject> Stay=new HashSet<MapObject>();
 public List<(int e,int x0,int y0,int x1,int y1,string fam)> Rooms=new List<(int,int,int,int,int,string)>();
 /// Furniture meant for the far wall stands on the row of that wall itself. One row in front (y0+1) a strip of floor shows behind it:
 /// Fabien's "a square is always missing". So whatever was put at y0+1 moves back one row, and the foot of a two-part bed follows.
 /// Moves a piece of furniture with the unseen blockers laid for it, as the editor does.
 public void Move(MapObject o,int tile){ var mine=SceneryBlockers.Of(M,o,Db,T.Art,out _); o.Tile=tile; if(mine.Count>0) SceneryBlockers.PutAgain(M,o,Db,T.Art,mine); }
 public int Snug(){ int n=0; foreach(var (e,x0,y0,x1,y1,fam) in Rooms){ if(fam=="adobe") continue;   // an adobe wall is thick: what stands on its row sinks into it (Providence)
   var doors=M.Objects[e].Where(d=>d.Tile>=0&&BuildingTemplate.IsDoor(Db,d.Pid)&&BuildingGeometry.Hy(d.Tile)==y0).Select(d=>BuildingGeometry.Hx(d.Tile)).Where(dx=>dx>x0&&dx<x1).ToList(); if(doors.Count>0||Ways.Any(w=>w.y==y0&&w.x>x0&&w.x<x1&&w.y0==y0&&w.x0==x0)) continue;   // a house entered through its far wall keeps its furniture where it was: moving it shut Josette in
   foreach(var o in M.Objects[e].ToList()){ int type=o.Pid>>24; if((type!=2&&type!=0)||o.Tile<0||Stay.Contains(o)||BuildingTemplate.IsDoor(Db,o.Pid)) continue;
   int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile),id=o.Pid&0xffffff; if(x<=x0||x>=x1) continue;
         // Only what was seen to sit right on the wall row: beds, mattresses, stoves, lockers and chests. Shelves and bookcases are deeper: on that row they sink into the wall.
   bool flat=type==2?(id==680||id==681||id==682||id==683||id==206):(id==188||id==128); if(!flat) continue;
   if(y==y0+1||(y==y0+3&&type==2&&(id==680||id==681))){ Move(o,H(x,y-1)); n++; } } }
  Log.Add("snug "+n); return n; }
 public BuildingEdit House(string fam,int x0,int y0,int x1,int y1){ Rooms.Add((E,x0,y0,x1,y1,fam)); var s=Styles.First(z=>z.Family==fam); var r=s.Stamp(M,E,Db,x0,y0,x1,y1); Log.Add($"{fam} at {r.X0},{r.Y0} {r.W}x{r.H}: {r.Message}"); return r; }
 /// Paved lanes as in Vault City, three squares wide, with their kerbs and corners. The tiles are those of VCTYDWTN.MAP (./build.sh tiles VCTYDWTN.MAP 0): lane 2274, kerbs 2263 to 2265 and 2268, outer corners 2262, 2266, 2267, 2269, inner corners 2270 to 2273.
 public void Paths(params (int x0,int y0,int x1,int y1)[] lanes){ var p=new HashSet<(int,int)>(); foreach(var l in lanes) for(int sy=l.y0/2;sy<=l.y1/2;sy++) for(int sx=l.x0/2;sx<=l.x1/2;sx++) if(sx>=0&&sx<100&&sy>=0&&sy<100) p.Add((sx,sy));
  uint black=M.Tiles[E][BuildingGeometry.SquareOf(20,40)]&0xFFFF;   // beyond the painted ground of the map: nothing is paved there
  void Set(int sx,int sy,int tile){ if(sx<0||sx>=100||sy<0||sy>=100) return; int q=sy*100+(99-sx); if((M.Tiles[E][q]&0xFFFF)==black) return; M.Tiles[E][q]=(M.Tiles[E][q]&0xFFFF0000u)|(uint)tile; }
  bool P(int sx,int sy)=>p.Contains((sx,sy));
  foreach(var (sx,sy) in p) Set(sx,sy,2274);
  var rim=new HashSet<(int,int)>(); foreach(var (sx,sy) in p) for(int dy=-1;dy<=1;dy++) for(int dx=-1;dx<=1;dx++) if(!P(sx+dx,sy+dy)) rim.Add((sx+dx,sy+dy));
  foreach(var (sx,sy) in rim){ bool n=P(sx,sy-1),s=P(sx,sy+1),w=P(sx-1,sy),e=P(sx+1,sy); Set(sx,sy,s&&e?2269:s&&w?2262:n&&e?2266:n&&w?2267:s?2268:n?2265:e?2264:w?2263:P(sx+1,sy-1)?2272:P(sx-1,sy-1)?2271:P(sx+1,sy+1)?2273:2270); } }
 /// Doors moved to the road side: what the room had put behind them is taken away, so that a door never opens on a bed.
 public List<(int x,int y,int x0,int y0,int x1,int y1)> Ways=new List<(int,int,int,int,int,int)>();
 public void OpenWays(){ foreach(var w in Ways) for(int e=0;e<1;e++){ var gone=M.Objects[e].Where(o=>((o.Pid>>24)==2||(o.Pid>>24)==0)&&!Mine.Contains(o)&&In(o,w)).ToList(); foreach(var o in gone) M.RemoveObject(o); Log.Add($"way {w.x},{w.y}: {gone.Count} moved out"); } }
 static bool In(MapObject o,(int x,int y,int x0,int y0,int x1,int y1) w){ int x=BuildingGeometry.Hx(o.Tile), y=BuildingGeometry.Hy(o.Tile); return x>w.x0&&x<w.x1&&y>w.y0&&y<w.y1&&Math.Abs(x-w.x)<=2&&Math.Abs(y-w.y)<=3; }
 /// The same door as on the front wall, set on the wall across: brick and adobe have no door drawn for their back wall, and a house by the road opens on the road.
 public void DoorAcross(int x,int yFront,int yBack){ var list=M.Objects[E]; var before=list.ToList(); Door(x,yFront); var added=list.Except(before).ToList(); var cut=before.Except(list).ToList(); if(added.Count==0) return; int dy=yBack-yFront; int Over(MapObject o)=>H(BuildingGeometry.Hx(o.Tile),BuildingGeometry.Hy(o.Tile)+dy);
  var gone=cut.Select(Over).ToHashSet(); foreach(var o in list.Where(o=>(o.Pid>>24)==3&&gone.Contains(o.Tile)).ToList()) M.RemoveObject(o); foreach(var o in cut) list.Add(o); foreach(var o in added) o.Tile=Over(o); Log.Add($"door across {x},{yBack}: {added.Count} pieces for {cut.Count} of wall"); }
 public void Door(int x,int y,bool door=true){ var r=BuildingTemplates.AddOpening(M,E,Db,Styles,H(x,y),door); Log.Add($"{(door?"door":"window")} {x},{y}: {r.Done} {r.Message}"); }
 public MapObject Put(int type,int id,int x,int y,int rot=0,bool block=true){ if(!Db.TryGet(type<<24|id,out var p)) throw new Exception("no proto "+type+":"+id); var o=MapObjectFactory.CreateFromProto(M,p,H(x,y),E,rot,false); M.Objects[E].Add(o); if(block&&(type==2||type==3)) SceneryBlockers.AddFor(M,o,Db,T.Art); return o; }
 public MapObject S(int id,int x,int y,int rot=0,bool block=true)=>Put(2,id,x,y,rot,block);
 /// Copies objects of a box of another map (as Select area + copy + paste do): keep decides which.
 public int CopyBox(string map,int level,int x0,int y0,int x1,int y1,int toX,int toY,Func<MapObject,bool> keep,bool floor=false){ var src=T.Map(map); int n=0; int dx=toX-x0,dy=toY-y0; if((dx&1)!=0) throw new Exception("odd shift"); foreach(var o in src.Objects[level].OrderBy(o=>o.Id).ToList()){ if(o.Tile<0) continue; int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile); if(x<x0||x>x1||y<y0||y>y1||!keep(o)) continue; var c=o.Clone(); c.Tile=H(x+dx,y+dy); c.Elevation=E; c.Id=M.AllocateObjectId(); c.Sid=-1; c.ScriptIndex=-1; c.Inventory.Clear(); M.Objects[E].Add(c); n++; }
  if(floor){ if((dy&1)!=0) throw new Exception("odd floor shift"); for(int y=y0&~1;y<=y1;y+=2)for(int x=x0&~1;x<=x1;x+=2){ uint t=src.Tiles[level][BuildingGeometry.SquareOf(x,y)]&0xFFFF; int q=BuildingGeometry.SquareOf(x+dx,y+dy); M.Tiles[E][q]=(M.Tiles[E][q]&0xFFFF0000u)|t; } } Log.Add($"copied {n} objects from {map} ({x0},{y0})-({x1},{y1})"); return n; }
 public void Clear(int x0,int y0,int x1,int y1){ foreach(var o in M.Objects[E].Where(o=>{int x=BuildingGeometry.Hx(o.Tile),y=BuildingGeometry.Hy(o.Tile);return x>=x0&&x<=x1&&y>=y0&&y<=y1&&!PidUtil.IsExitGrid(o.Pid)&&o.Pid!=0x0500000C;}).ToList()) M.RemoveObject(o); }
 public static string Art(MapObject o)=>Path.GetFileNameWithoutExtension(T.Art.ResolveObjectArt(o.Fid)??"").ToLowerInvariant();
 public MapObject Item(MapObject owner,int id,int n,int equip=0){ Db.TryGet(id,out var p); MapObjectFactory.AddInventoryItem(M,owner,p,n,equip); return owner; }
}
