using System; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Draws a Vault the way the game does. One gives rooms on the odd hexes; the kit lays every wall piece (corners, junctions, ends of partitions, crossed panels, ribs), the doors, the windows of blue glass, the steel floor with its grating at the foot of the walls, and the rock that shows round the outside.
/// The rules were read off Vault 13 and the vault of Vault City, piece by piece.
public class VaultKit{
 readonly Town t; readonly int e; readonly HashSet<(int x,int y)> across=new(),down=new(); // a link starts at its node and is two hexes long: across goes to x+2, down to y+2
 readonly List<(int x0,int y0,int x1,int y1,char floor)> rooms=new(); readonly Dictionary<(int,int),int> face=new(); readonly HashSet<(int,int)> skip=new(); readonly List<(int x,int y,int wall,int prop,bool door)> cut=new();
 readonly HashSet<(int,int)> inside=new(), hall=new(), housing=new(); bool Housed(int x,int y)=>housing.Contains((x,y));
 public VaultKit(Town t,int e){ this.t=t; this.e=e; t.M.EnsureElevation(e); t.E=e; foreach(var o in t.M.Objects[e].ToList()) t.M.RemoveObject(o); for(int y=0;y<200;y+=2) for(int x=0;x<200;x+=2) Tile(x/2,y/2,y/2%2==0&&x/2%2==1?71:70); }
 void Tile(int sx,int sy,int id){ t.M.Tiles[e][BuildingGeometry.SquareOf(sx*2,sy*2)]=(uint)id|0x10000; }
 static void Odd(params int[] v){ if(v.Any(z=>z%2==0)) throw new Exception("abri : coordonnee paire "+string.Join(",",v)); }
 /// floor: s steel, c brown carpet, l laboratory flagstones, p bare plates, . none (walls only)
 public VaultKit Room(int x0,int y0,int x1,int y1,char floor){ Odd(x0,y0,x1,y1); if(floor!='.') rooms.Add((x0,y0,x1,y1,floor)); Across(x0,x1,y0); Across(x0,x1,y1); Down(x0,y0,y1); Down(x1,y0,y1); return this; }
 public void Across(int x0,int x1,int y){ Odd(x0,x1,y); for(int x=x0;x<x1;x+=2) across.Add((x,y)); } public void Down(int x,int y0,int y1){ Odd(x,y0,y1); for(int y=y0;y<y1;y+=2) down.Add((x,y)); }
 public void OpenAcross(int x0,int x1,int y){ for(int x=x0;x<x1;x+=2) across.Remove((x,y)); } public void OpenDown(int x,int y0,int y1){ for(int y=y0;y<y1;y+=2) down.Remove((x,y)); }
 /// Crossed panels (4), ribs (6) or the slanted plate (8) on a wall that runs across, from x0, for n widths.
 public void Panel(int x0,int y,int n=1,int kind=4){ for(int k=0;k<n;k++) face[(x0+2*k,y)]=kind; }
 /// Crossed panels at both ends of a back wall, ribs elsewhere: what a room of the Vault looks like from the door.
 public void Dress(int x0,int x1,int y){ int n=(x1-x0)/2; for(int k=1;k<n;k++){ int x=x0+2*k; face[(x,y)]=k%5 is 1 or 2?4:k%5==3?6:0; } }
 public void DoorAcross(int x,int y){ Odd(x,y); foreach(var (dx,w) in new[]{(0,39),(1,40),(3,41)}) cut.Add((x+dx,y,w,0,false)); cut.Add((x+2,y,0,18,true)); for(int k=0;k<4;k++) skip.Add((x+k,y)); }
 public void DoorDown(int x,int y){ Odd(x,y); foreach(var (dy,w) in new[]{(0,45),(2,46),(3,47)}) cut.Add((x,y+dy,w,0,false)); cut.Add((x,y+1,0,19,true)); for(int k=0;k<4;k++) skip.Add((x,y+k)); }
 /// A window of blue glass, n double panes wide (0: the narrow one); it takes 4+2n hexes.
 public void Window(int x,int y,int n){ Odd(x,y); int k=0; void P(int wall,int glass){ if(wall>0) cut.Add((x+k,y,wall,0,false)); if(glass>0) cut.Add((x+k,y,0,glass,false)); skip.Add((x+k,y)); } P(50,0); k++; P(51,147); k++; for(int q=0;q<n;q++){ P(52,148); k++; P(53,149); k++; } P(54,150); k++; P(55,0); }
 MapObject W(int id,int x,int y)=>t.Put(3,id,x,y,0,false);
 public void Build(){ bool In(int x,int y)=>inside.Contains((x,y)); foreach(var r in rooms) for(int y=r.y0+1;y<=r.y1;y++) for(int x=r.x0+1;x<=r.x1;x++) inside.Add((x,y));
  // ---- floors
  foreach(var r in rooms) for(int sy=(r.y0+1)/2;sy<=(r.y1-1)/2;sy++) for(int sx=(r.x0+1)/2;sx<=(r.x1-1)/2;sx++){ hall.Remove((sx,sy)); if(r.floor=='s'){ hall.Add((sx,sy)); Tile(sx,sy,new[]{275,276,277,278}[(sx+2*sy)%4]); } else if(r.floor=='l') Tile(sx,sy,sx==(r.x1-1)/2||sy==(r.y1-1)/2?235:233+(sx+sy)%2); else Tile(sx,sy,r.floor=='p'?237:20); }
  bool Wall(int sx,int sy,int dx,int dy){ // is there a wall between this square and its neighbour?
   int x=sx*2,y=sy*2; if(dx==1) return down.Contains((x+1,y-1))||down.Contains((x+1,y+1))&&down.Contains((x+1,y-1)); if(dx==-1) return down.Contains((x-1,y-1)); if(dy==1) return across.Contains((x-1,y+1)); return across.Contains((x-1,y-1)); }
  foreach(var (sx,sy) in hall){ bool n=Wall(sx,sy,0,-1),s=Wall(sx,sy,0,1),w=Wall(sx,sy,-1,0),a=Wall(sx,sy,1,0); int id=n&&w?3315:n&&a?3316:s&&w?3314:s&&a?3313:n?3322:s?3324:w?3323:a?3321:0;
   if(id==0){ bool C(int dx,int dy)=>hall.Contains((sx+dx,sy))&&hall.Contains((sx,sy+dy))&&(Wall(sx+dx,sy,0,dy)||Wall(sx,sy+dy,dx,0)); id=C(-1,1)?3319:C(1,1)?3317:C(-1,-1)?3318:C(1,-1)?3320:0; } if(id!=0) Tile(sx,sy,id); }
  // ---- walls
  var nodes=new HashSet<(int x,int y)>(); foreach(var (x,y) in across){ nodes.Add((x,y)); nodes.Add((x+2,y)); } foreach(var (x,y) in down){ nodes.Add((x,y)); nodes.Add((x,y+2)); }
  foreach(var (x,y) in across) if(!skip.Contains((x+1,y))) W(face.TryGetValue((x,y),out int f)&&f>0&&Plain(x,y)?f+1:3,x+1,y);
  bool Plain(int x,int y)=>across.Contains((x,y))&&across.Contains((x-2,y))&&!down.Contains((x,y))&&!down.Contains((x,y-2));
  foreach(var (x,y) in down){ if(skip.Contains((x,y+1))) continue; bool top=!down.Contains((x,y-2)),junction=across.Contains((x,y))||across.Contains((x-2,y)); if(top&&!junction){ W(38,x,y+1); continue; } if(junction) continue; W(Rib(x,y)-1 is 11 or 15?Rib(x,y)+1:15,x,y+1); }
  int Rib(int x,int y){ // the face one sees is the left one: ribbed where a room lies to its left, by lengths of four hexes
   if(!In(x-1,y)&&!In(x-2,y)) return 18; int k=(y/2+x/2*3)%7; return k<2?16:k==2?18:k<5?12:18; }
  foreach(var (x,y) in nodes){ if(skip.Contains((x,y))) continue; bool r=across.Contains((x,y)),l=across.Contains((x-2,y)),d=down.Contains((x,y)),u=down.Contains((x,y-2)); int id=
    r&&l&&u&&d?34 : u&&d&&r?30 : l&&r&&d?31 : u&&d&&l?32 : l&&r&&u?33 : r&&d?19 : l&&d?20 : l&&u?21 : r&&u?22 : l&&r?(face.TryGetValue((x,y),out int f)&&f>0?f:x/2%2==0?1:2) : u&&d?(Rib(x,y) is 16 or 12?Rib(x,y):18) : l?35 : r?37 : u?36 : 0; if(id>0) W(id,x,y); }
  // a row of hexes across the map lets one slip through between two of them: the game shuts it with an unseen piece one row below, everywhere but in front of a door
  var doors=cut.Where(c=>c.door).Select(c=>(c.x-1,c.y)).ToHashSet(); foreach(var (x,y) in across) if(!doors.Contains((x+1,y))&&!Housed(x+1,y)) W(622,x+1,y+1); foreach(var (x,y) in nodes) if(down.Contains((x,y))&&!Housed(x,y)&&!skip.Contains((x,y+1))) if(across.Contains((x,y))||across.Contains((x-2,y))) W(621,x,y+1);
  foreach(var c in cut){ if(c.wall>0) W(c.wall,c.x,c.y); if(c.prop>0){ var o=t.S(c.prop,c.x,c.y,0,false); if(c.prop is >=147 and <=150) o.Flags=0x20020010; } }
  // ---- the rock, along the walls that turn their back on it to the left and below
  foreach(var x in nodes.Select(n=>n.x).Distinct().OrderBy(x=>x)){ foreach(var (lx,y) in down.Where(q=>q.x==x).OrderBy(q=>q.y).ToList()) if(!In(x-1,y+1)&&!In(x-1,y+2)){ bool under=across.Contains((x-2,y)); if(under){ W(652,x-1,y+2); continue; } for(int k=1;k<=2;k++) W(230+(y+k+1)%4,x-1,y+k); } }
  foreach(var (x,y) in across) if(!In(x+1,y+1)&&!In(x+1,y+2)){ W(new[]{225,227,229}[(x/2)%3],x,y+1); if(!down.Contains((x+2,y))) W(new[]{226,228,224}[(x/2)%3],x+1,y+2); if(!across.Contains((x-2,y))&&!In(x-1,y+1)){ W(233,x-1,y+1); W(653,x-1,y+2); } }
 }
 /// Tilled earth in furrows, as in the gardens of Modoc.
 public void Soil(int x0,int y0,int x1,int y1){ int a=x0/2,b=x1/2; for(int sy=y0/2;sy<=y1/2;sy++) for(int sx=a;sx<=b;sx++) Tile(sx,sy,sx==b?715:new[]{716,717,718,717}[(sx+sy)%2==0?sx%4:(sx+2)%4]); }
 /// The red carpet of the houses of the Republic, one tile for each edge.
 public void Rug(int x0,int y0,int x1,int y1){ int a=(x0+1)/2,b=(x1-1)/2,c=(y0+1)/2,d=(y1-2)/2; for(int sy=c;sy<=d;sy++) for(int sx=a;sx<=b;sx++){ bool n=sy==c,s=sy==d,w=sx==a,r=sx==b; Tile(sx,sy,n&&w?1899:n&&r?1897:s&&w?1898:s&&r?1900:n?1893:s?1894:w?1896:r?1895:1892); } }
 // ---- what every Vault has
 /// The lift in its housing, copied from Vault 13; (x,y) is the corner of the housing, its door opens downward at (x+4,y+6).
 public List<MapObject> Lift(int x,int y){ int n=t.CopyBox("VAULT13.MAP",1,91,105,99,112,x,y,o=>(o.Pid>>24==3||o.Pid>>24==2)&&(o.Pid&0xffffff)!=1293&&(o.Pid&0xffffff)!=49); for(int sy=(y+1)/2;sy<=(y+5)/2;sy++) for(int sx=(x+1)/2;sx<=(x+7)/2;sx++) Tile(sx,sy,237); t.Log.Add("ascenseur "+n); return t.M.Objects[e].Where(o=>o.Pid==(2<<24|421)||o.Pid==(2<<24|55)).ToList(); }
 public void Shaft(int x,int y){ Across(x,x+8,y); Across(x,x+8,y+6); Down(x,y,y+6); Down(x+8,y,y+6); for(int v=y;v<=y+6;v++) for(int u=x;u<=x+8;u++){ skip.Add((u,v)); housing.Add((u,v)); } }
}
