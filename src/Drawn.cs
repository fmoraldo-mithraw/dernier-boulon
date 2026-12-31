using System; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
/// Pictures of scenery made from the game's own when the mod is built, so that none of them is kept in the repository. Each takes a place of the scenery list that no prototype and no map
/// uses (town dessinslibres), and the objects wear it through their own Fid: the list itself is never touched.
static partial class Drawn{
 static readonly double[] r=new double[256],g=new double[256],b=new double[256]; static readonly Dictionary<int,byte> known=new();
 static byte Near(double R,double G,double B){ R=Math.Max(0,Math.Min(255,R)); G=Math.Max(0,Math.Min(255,G)); B=Math.Max(0,Math.Min(255,B)); int key=((int)R>>1)<<16|((int)G>>1)<<8|(int)B>>1; if(known.TryGetValue(key,out byte have)) return have; int best=1; double least=1e9; for(int i=1;i<229;i++){ double d=3*(r[i]-R)*(r[i]-R)+5*(g[i]-G)*(g[i]-G)+2*(b[i]-B)*(b[i]-B); if(d<least){ least=d; best=i; } } return known[key]=(byte)best; }
 static double Lum(int c)=>.3*r[c]+.5*g[c]+.2*b[c]; static int U16(byte[] d,int p)=>d[p]<<8|d[p+1]; static int S16(byte[] d,int p)=>(short)U16(d,p); static int I32(byte[] d,int p)=>d[p]<<24|d[p+1]<<16|d[p+2]<<8|d[p+3];
 static void Slot(int slot,string name,byte[] frm){ if(name.Length>8) throw new Exception("dessin "+slot+" : \""+name+"\" a plus de huit lettres, le moteur ne le trouvera pas"); string l=ProtoDatabase.SplitLines(T.Vfs.ReadFile("art/scenery/scenery.lst"))[slot].Split(',',' ',';','\t')[0].Trim(); if(!l.Equals(name+".frm",StringComparison.OrdinalIgnoreCase)) throw new Exception("scenery.lst "+slot+" : "+l+", not "+name); GameList.Write(T.Vfs,"art/scenery/"+name+".frm",frm,false,true); }

 // ---- the number on the great door
 public const int Door=455, Door48=457; // vats6, vats8
 /// Where the wheel stands and how far it has rolled, picture by picture: measured on the door of Vault 13, by laying its number over itself.
 static readonly (int x,int y,int turn)[] Roll={(-4,-3,0),(0,0,0),(4,3,0),(8,6,0),(12,9,0),(16,12,0),(20,15,0),(20,15,0),(20,15,0),(37,10,18),(55,5,36),(73,0,54),(91,-5,72),(109,-10,90),(127,-15,108)};
 const double Cx=61.5,Cy=90,R0=36,Slope=.33;
 static readonly (double x,double y)[] Four={(14,0),(23,0),(23,24),(27,24),(27,31),(23,31),(23,40),(14,40),(14,31),(0,31),(0,24)}, Eye={(14,13),(14,24),(7.5,24)}, Seven={(0,0),(26,0),(26,7),(13,40),(3,40),(15.5,8),(0,8)};
 static bool In((double x,double y)[] p,double x,double y){ bool c=false; for(int i=0,j=p.Length-1;i<p.Length;j=i++) if((p[i].y>y)!=(p[j].y>y)&&x<(p[j].x-p[i].x)*(y-p[i].y)/(p[j].y-p[i].y)+p[i].x) c=!c; return c; }
 static readonly (double x,double y)[] Eight={(4,0),(22,0),(26,4),(26,16),(23,20),(26,24),(26,36),(22,40),(4,40),(0,36),(0,24),(3,20),(0,16),(0,4)}, Up={(8,7),(18,7),(18,16),(8,16)}, Down={(8,24),(18,24),(18,33),(8,33)};
 static bool eight; static double Cut(double u,double v)=>(In(Four,u+28,v+20)&&!In(Eye,u+28,v+20))||(eight?In(Eight,u-3,v+20)&&!In(Up,u-3,v+20)&&!In(Down,u-3,v+20):In(Seven,u-3,v+20))?1:0;
 static void Number(bool of48=false){ eight=of48; var src=T.Vfs.ReadFile("art/scenery/v13secd1.frm"); if(src==null) throw new Exception("v13secd1.frm"); var d=(byte[])src.Clone(); int n=U16(d,8),p=62; if(n!=Roll.Length) throw new Exception("door : "+n+" pictures");
  for(int f=0;f<n;f++){ int w=U16(d,p),h=U16(d,p+2),at=p+12; var (mx,my,turn)=Roll[f]; double a=turn*Math.PI/180,co=Math.Cos(a),si=Math.Sin(a); var H=new double[(w+2)*(h+2)]; var face=new bool[w*h];
   for(int y=-1;y<=h;y++) for(int x=-1;x<=w;x++){ double sum=0; for(int q=0;q<9;q++){ double X=x+(q%3-1)/3.0-Cx-mx,Y=y+(q/3-1)/3.0-Cy-my,u=X,v=Y+Slope*X; if(u*u+v*v<R0*R0) sum+=Cut(co*u+si*v,-si*u+co*v); if(q==4&&x>=0&&y>=0&&x<w&&y<h) face[y*w+x]=u*u+v*v<R0*R0&&x<185; } H[(y+1)*(w+2)+x+1]=sum/9; }
   double Z(int x,int y)=>H[(y+1)*(w+2)+x+1];
   for(int y=0;y<h;y++) for(int x=0;x<w;x++){ int c=src[at+y*w+x]; if(c==0||!face[y*w+x]) continue; // sunk into the steel: the far lip catches the light, the near one is in its own shadow
    double lit=Math.Max(0,Z(x,y)-Z(x+1,y+1)),dark=Math.Max(0,Z(x,y)-Z(x-1,y-1)),k=lit*82-dark*46-Z(x,y)*7; if(Math.Abs(k)<4) continue; d[at+y*w+x]=Near(r[c]+k,g[c]+k,b[c]+k*.92); }
   p=at+w*h; }
  if(of48){ Slot(Door48,"vats8",d); Unearthed=Dug(d); } else Slot(Door,"vats6",d); }

 /// The great door of Vault 48 seen from the ravine, once the powder has brought the rock down in front of it: a yard open, in a ragged hole in the cliff. Made from the painted door, so never in git.
 public static byte[] Unearthed; static byte[] Dug(byte[] d){ int p=62; for(int f=0;f<9;f++) p+=12+I32(d,p+4); int w=150,h=U16(d,p+2),full=U16(d,p),at=p+12; var px=new byte[w*h]; const double cx=74,cy=88;
  for(int y=0;y<h;y++) for(int x=0;x<w;x++){ double u=(x-cx)/70,v=(y-cy+.25*(x-cx))/62,q=Math.Sqrt(u*u+v*v)+.20*(Noise(x+300,y+90,17)-.5)+.12*(Noise(x,y+500,6)-.5); if(q>1) continue; int c=d[at+y*full+x]; double near=Math.Min(1,(1-q)/.13); if(c==0) c=Near(9+Noise(x,y,3)*7,10+Noise(x,y,3)*7,8); double k=.30+.70*near; double dust=near<1?0:Math.Max(0,Noise(x+77,y,9)-.62)*1.1*(v>0?1:.4); px[y*w+x]=Near(Math.Max(6,r[c]*k*(1-dust)+118*dust),Math.Max(6,g[c]*k*(1-dust)+94*dust),Math.Max(5,b[c]*k*(1-dust)+74*dust)); }
  var o=new byte[74+w*h]; void P16(int q,int v){ o[q]=(byte)(v>>8); o[q+1]=(byte)v; } void P32(int q,int v){ P16(q,v>>16); P16(q+2,v); } P32(0,4); P16(4,10); P16(8,1); for(int i=0;i<6;i++){ P16(10+i*2,76-(int)cx+w/2); P16(22+i*2,-96-(int)cy+h); } P32(58,12+w*h); P16(62,w); P16(64,h); P32(66,w*h); Array.Copy(px,0,o,74,w*h); return o; }

 // ---- signs of our own that no "unused" prototype is left for: art/signs/f + the place in the list
 static void Signs(){ var l=ProtoDatabase.SplitLines(T.Vfs.ReadFile("art/scenery/scenery.lst")); foreach(string f in System.IO.Directory.GetFiles(Paths.Full("art/signs"),"f*.frm")){ int n=int.Parse(System.IO.Path.GetFileNameWithoutExtension(f).Substring(1)); if(n>=Scenes.First) continue; /* a place of ours, written by Scenes.Draw */ Slot(n,l[n].Split(',',' ',';','\t','.')[0].Trim(),System.IO.File.ReadAllBytes(f)); } }

 // ---- the people of Vault 47-B who drank nothing
 public const int First=451; public static readonly string[] Names={"vats2","vats3","vats4","vats5"}; public const int Bones=295, Bones2=296; // vosb001, vosb002
 static double Noise(int x,int y,int cell){ double At(int i,int j){ uint z=(uint)(i*374761393+j*668265263+cell*97); z=(z^(z>>13))*1274126177; return ((z^(z>>16))&1023)/1023.0; } int i0=x/cell,j0=y/cell; double fx=x%cell/(double)cell,fy=y%cell/(double)cell; return (At(i0,j0)*(1-fx)+At(i0+1,j0)*fx)*(1-fy)+(At(i0,j0+1)*(1-fx)+At(i0+1,j0+1)*fx)*fy; }
 /// A hundred and forty years in dry air: the blue has gone, the skin is leather, and the bones come through where the cloth gave way.
 static byte Old(int c,int x,int y){ double l=Lum(c); if(l<20) return (byte)c; bool skin=r[c]>b[c]+34&&g[c]<r[c]-14&&r[c]>90, blue=b[c]>r[c]+10, belt=r[c]>120&&g[c]>100&&b[c]<g[c]-40; double rag=Noise(x+40,y+40,5),dust=Noise(x,y,3);
  if(skin&&!belt) return Near(Math.Min(225,l*1.12+22),Math.Min(205,l*1.02+14),Math.Min(160,l*.78+4));
  if(belt) return Near(l*.62,l*.55,l*.36);
  if(blue&&rag>.70) return (x+y*2)%3==0?Near(44,36,28):Near(176,160,124);
  return Near(10+l*.62+dust*16,14+l*.72+dust*13,20+l*1.02+dust*3); }
 static byte[] One(byte[] d,int dir,Func<int,int,int,byte> paint){ int p=62+I32(d,34+dir*4),w=U16(d,p),h=U16(d,p+2),sx=S16(d,10+dir*2),sy=S16(d,22+dir*2); var o=new byte[74+w*h]; void P16(int q,int v){ o[q]=(byte)(v>>8); o[q+1]=(byte)v; } void P32(int q,int v){ P16(q,v>>16); P16(q+2,v); }
  P32(0,4); P16(4,10); P16(8,1); for(int i=0;i<6;i++){ P16(10+i*2,sx); P16(22+i*2,sy); } P32(58,12+w*h); P16(62,w); P16(64,h); P32(66,w*h);
  for(int y=0;y<h;y++) for(int x=0;x<w;x++){ int c=d[p+12+y*w+x]; o[74+y*w+x]=c==0?(byte)0:paint(c,x,y); } return o; }
 static void Dead(){ int k=0; foreach(var (file,dir) in new[]{("nmvaltra",2),("nfvaltrb",3),("nmvaltrb",1),("nfvaltra",4)}){ var d=T.Vfs.ReadFile("art/critters/"+file+".frm"); if(d==null) throw new Exception(file); Slot(First+k,Names[k],One(d,dir,Old)); k++; }
  var v=T.Vfs.ReadFile("art/scenery/v13bones.frm"); Slot(Bones,"vosb001",One(v,0,(c,x,y)=>r[c]>110&&g[c]>90&&b[c]<g[c]-40?Near(Lum(c)*.45,Lum(c)*.55,Lum(c)*.85):(byte)c));
  var f=(byte[])One(v,0,(c,x,y)=>r[c]>110&&g[c]>90&&b[c]<g[c]-40?Near(Lum(c)*.45,Lum(c)*.55,Lum(c)*.85):(byte)c); int w=U16(f,62),h=U16(f,64); for(int y=0;y<h;y++) Array.Reverse(f,74+y*w,w); Slot(Bones2,"vosb002",f); }  // the yellow 13 becomes cloth again; the second one lies the other way
 public static void Draw(){ var pal=T.Vfs.ReadFile("color.pal"); for(int i=0;i<256;i++){ r[i]=Math.Min(255,pal[i*3]*4); g[i]=Math.Min(255,pal[i*3+1]*4); b[i]=Math.Min(255,pal[i*3+2]*4); } killian=T.Vfs.ReadFile("art/scenery/dwsign.frm"); Number(); Number(true); Dead(); Who(); Signs(); Fountain(); Pit(); Scenes.Draw(); }
}
