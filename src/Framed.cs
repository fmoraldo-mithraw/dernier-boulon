using System; using System.Collections.Generic; using System.Linq; using System.Text; using OFFalloutEditor;
/// The frame of the view on the three maps of Junktown (Fabien: "les contours des maps de depotville ne sont pas clean"). Their ground was painted for the small screen of Fallout 1: on a large one it ends in steps over the void,
/// and the wall of wrecks stops in the middle of nowhere. The .edg file, read again each time a map is loaded and so in a game already begun too, holds the screen inside the largest rectangle that is ground everywhere,
/// that holds the people and the ways out, and that no end of the wall is in.
static class Framed{
 static double Sx(int x,int y)=>24.0*x+16.0*y; static double Sy(int x,int y)=>-6.0*x+12.0*y; static int X(int h)=>BuildingGeometry.Hx(h); static int Y(int h)=>BuildingGeometry.Hy(h);
 const int Px=64,Py=36;
 public static int[] Rect(FalloutMap m,int k){
  bool Black(double sx,double sy){ int x=(int)Math.Round((12*sx-16*sy)/384),y=(int)Math.Round((6*sx+24*sy)/384); return x<2||y<2||x>197||y>197||(m.Tiles[0][BuildingGeometry.SquareOf(x,y)]&0xFFFF)<=1; }
  int x0=0,y0=-1200/Py-1,w=8000/Px,h=3600/Py+2; var sum=new int[w+1,h+1];
  for(int i=0;i<w;i++) for(int j=0;j<h;j++){ double sx=(x0+i)*Px,sy=(y0+j)*Py; bool b=false; foreach(var (dx,dy) in new[]{(0,0),(Px,0),(0,Py),(Px,Py),(Px/2,Py/2)}) b|=Black(sx+dx,sy+dy); sum[i+1,j+1]=sum[i,j+1]+sum[i+1,j]-sum[i,j]+(b?1:0); }
  var walls=m.Objects[0].Where(o=>o.Pid>>24==3&&o.Tile>=0&&(o.Flags&8)==0).ToList(); (double x,double y) At(MapObject o)=>(Sx(X(o.Tile),Y(o.Tile)),Sy(X(o.Tile),Y(o.Tile)));
  var ends=k==0?new[]{walls.OrderBy(o=>At(o).x).First(),walls.OrderBy(o=>At(o).x).Last()}:k==1?new[]{walls.OrderBy(o=>At(o).x).First(),walls.OrderBy(o=>At(o).y).Last()}:new MapObject[0];
  var must=m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24==1||PidUtil.IsExitGrid(o.Pid))).Select(At).ToList(); double best=-1; (int a,int b,int c,int d) r=default;
  for(int a=0;a<w;a++) for(int c=a+20;c<=w;c++) for(int b=0;b<h;b++) for(int d=b+22;d<=h;d++){ if(sum[c,d]-sum[a,d]-sum[c,b]+sum[a,b]>0) break; double L=(x0+a)*Px,R=(x0+c)*Px,U=(y0+b)*Py,D=(y0+d)*Py;
    if(ends.Any(o=>{ var p=At(o); return p.x>L-40&&p.x<R+40&&p.y>U&&p.y-90<D; })) continue; double area=(c-a)*(d-b); if(area+must.Count*20000.0<=best) continue; int inside=must.Count(p=>p.x>=L+20&&p.x<=R-20&&p.y>=U+60&&p.y<=D-10); double score=inside*20000.0+area; if(score>best){ best=score; r=(a,b,c,d); } }
  double l=(x0+r.a)*Px,rr=(x0+r.c)*Px,u=(y0+r.b)*Py,dd=(y0+r.d)*Py; int Near(Func<int,int,double> f,double v,Func<int,int,double> g,double mid){ int hex=0; double o=1e9; for(int y=0;y<200;y++) for(int x=0;x<200;x++){ double q=Math.Abs(f(x,y)-v)*50+Math.Abs(g(x,y)-mid); if(q<o){ o=q; hex=BuildingGeometry.Tile(x,y); } } return hex; }
  if(k==3){ // the Spring (Fabien: "il y a plein de zones non necessaires et pas droites"): no further than what there is to see, the top of the cliff included
l=2640; rr=5100; u=-100; dd=1376; }   // the ground of DESERT3 is one straight rectangle; the cliff laid pieces of floor past it, in steps, and Black does not know that void. Most of the land behind the cliff goes too
  Console.WriteLine($"cadre {(k==3?"source":"depot"+(k+1))} : {rr-l:0} x {dd-u:0} pixels, de {l:0},{u:0} ; {must.Count(p=>p.x>=l&&p.x<=rr&&p.y>=u&&p.y<=dd)} personnes et sorties sur {must.Count} dans la vue"+(must.Count(p=>p.x>=l&&p.x<=rr&&p.y>=u&&p.y<=dd)<must.Count?" !!! hors du cadre : "+string.Join(" ",m.Objects[0].Where(o=>o.Tile>=0&&(o.Pid>>24==1||PidUtil.IsExitGrid(o.Pid))).Where(o=>{ var p=At(o); return !(p.x>=l&&p.x<=rr&&p.y>=u&&p.y<=dd); }).Take(12).Select(o=>X(o.Tile)+","+Y(o.Tile))):""));
  return new[]{Near(Sx,l,Sy,(u+dd)/2),Near(Sy,u,Sx,(l+rr)/2),Near(Sx,rr,Sy,(u+dd)/2),Near(Sy,dd,Sx,(l+rr)/2)}; }
 /// The same file with that rectangle for the first level.
 public static byte[] File(FalloutMap m,int k){ var r=Rect(m,k); var o=new List<byte>(Encoding.ASCII.GetBytes("EDGE")); void I(int v){ foreach(int s in new[]{24,16,8,0}) o.Add((byte)(v>>s)); } I(1); for(int e=0;e<3;e++){ I(e); foreach(int v in e==0?r:new[]{199,0,39800,39999}) I(v); } return o.ToArray(); }
}
