using System; using OFFalloutEditor;
/// The fountain of Dépôtville: a round stone basin, laid flat on the ground around the statue of the Vault Dweller. The game has no picture of one, so it is drawn when the mod is built.
/// Three pictures, because what comes out of the pipes must be seen at once (Fabien): clear, brown, or nothing.
static partial class Drawn{
  // a name of more than eight letters is cut short by the engine, and the picture is never found
 public const int Clear=1901,Brown=1902,Dry=1903,Darkwaters=1904,Welcome=1905, Spring=1883,Sealed=1884,Opened=1867,Carrion=1868,Driver=1869,Model=1870,Shopsign=1871; static readonly string[] basins={"slide1se","slide1sw","slide2sw"};
 const double Rx=112,Ry=48,Lip=14,Deep=8,High=13;
 static (double r,double g,double b,bool on) Basin(double x,double y,int kind){ int X=(int)x+400,Y=(int)y+400; double rough=Noise(X,Y,2)*10+Noise(X,Y,7)*16-13; double k=(Rx-Lip)/Rx, a=Math.Atan2(y/Ry,x/Rx), joint=(a+Math.PI)/(2*Math.PI)*26, near=Math.Abs(joint-Math.Round(joint));
  bool In(double px,double py,double s)=>px*px/(Rx*Rx*s*s)+py*py/(Ry*Ry*s*s)<=1;
  if(In(x,y,1)&&!In(x,y,k)){ double e=Math.Sqrt(x*x/(Rx*Rx)+y*y/(Ry*Ry)), rim=(e-k)/(1-k), l=150+rough+18*Math.Cos(a+.9)-(rim<.12||rim>.9?22:0)-(near<.022?52:0); return (l,l*.93,l*.80,true); }   // the top of the kerb, twenty-six stones
  if(!In(x,y,1)){ if(y>0&&In(x,y-High,1)){ double down=0; while(down<High&&!In(x,y-down,1)) down++; double l=98+rough+26*Math.Cos(a-1.9)-down*1.5-(near<.02||Math.Abs(down-High*.55)<.8?26:0); return (l,l*.91,l*.76,true); } return (0,0,0,false); }   // its outer face
  if(!In(x,y-Deep,k)){ double l=66+rough*.8+18*Math.Cos(a+.9); if(kind==1) return (l*1.02,l*.80,l*.55,true); return kind==0?(l*.86,l*.92,l*.86,true):(l,l*.92,l*.78,true); }   // the inner face, on the far side
  double wave=Noise((int)(x*.5)+500,(int)(y*2.2)+500,9), glint=Math.Sin(x*.045+y*.21+wave*5)*.5+.5, e2=Math.Sqrt(x*x/(Rx*Rx*k*k)+(y-Deep)*(y-Deep)/(Ry*Ry*k*k)), edge=e2>.93?(e2-.93)*260:0;
  if(kind==0){ double s=wave*16+(glint>.90?46:glint>.80?18:0)-edge; return (52+s*.8,98+s,108+s,true); }
  if(kind==1){ double s=wave*14+(glint>.93?20:0)-edge, scum=Noise((int)x+900,(int)(y*2)+900,13); if(scum>.74) s+=16; return (94+s,66+s*.8,32+s*.5,true); }
  { double s=rough*1.2-edge*.7, crack=Math.Abs(Noise(X,(int)(y*2)+400,16)-.5)<.018?-34:0, wet=Noise((int)x+700,(int)(y*2)+700,30)>.66?-26:0; double l=112+s+crack+wet; return (l,l*.90,l*.72,true); } }
 /// The middle of the picture is the middle of the hex: the game hangs a picture by the middle of its lowest row, so it is moved down by half its height.
 static void Fountain(){ int w=2*(int)Rx+5,h=2*(int)Ry+(int)High+5; for(int kind=0;kind<3;kind++){ var o=new byte[74+w*h]; void P16(int q,int v){ o[q]=(byte)(v>>8); o[q+1]=(byte)v; } void P32(int q,int v){ P16(q,v>>16); P16(q+2,v); }
   P32(0,4); P16(4,10); P16(8,1); for(int i=0;i<6;i++){ P16(10+i*2,0); P16(22+i*2,h/2+(int)High/2-1); } P32(58,12+w*h); P16(62,w); P16(64,h); P32(66,w*h);
   for(int y=0;y<h;y++) for(int x=0;x<w;x++){ double R=0,G=0,B=0; int n=0; for(int q=0;q<9;q++){ var c=Basin(x-w/2.0+(q%3)/3.0,y-Ry-2+(q/3)/3.0,kind); if(!c.on) continue; R+=c.r; G+=c.g; B+=c.b; n++; } o[74+y*w+x]=n<5?(byte)0:Near(R/n,G/n,B/n); }
   Slot(Clear+kind,basins[kind],o); } Own(); Waters(); }
 // ---- the campaign: a pool in the open, two wells of the Tully farm, a dead brahmin, the driver who died of thirst
 static void Flat(int slot,string name,int rx,int ry,int below,Func<double,double,(double r,double g,double b,bool on)> at){ int w=2*rx+5,h=2*ry+below+5; var o=new byte[74+w*h]; void P16(int q,int v){ o[q]=(byte)(v>>8); o[q+1]=(byte)v; } void P32(int q,int v){ P16(q,v>>16); P16(q+2,v); }
  P32(0,4); P16(4,10); P16(8,1); for(int i=0;i<6;i++){ P16(10+i*2,0); P16(22+i*2,h/2+below/2-1); } P32(58,12+w*h); P16(62,w); P16(64,h); P32(66,w*h);
  for(int y=0;y<h;y++) for(int x=0;x<w;x++){ double R=0,G=0,B=0; int n=0; for(int q=0;q<9;q++){ var c=at(x-w/2.0+(q%3)/3.0,y-ry-2+(q/3)/3.0); if(!c.on) continue; R+=c.r; G+=c.g; B+=c.b; n++; } o[74+y*w+x]=n<5?(byte)0:Near(R/n,G/n,B/n); } Slot(slot,name,o); }
 /// Water nobody has built anything around: an uneven edge, wet sand, stones, and a sky in it.
 static (double r,double g,double b,bool on) Pool(double x,double y){ const double rx=150,ry=66; double a=Math.Atan2(y/ry,x/rx), e=Math.Sqrt(x*x/(rx*rx)+y*y/(ry*ry)); double wob=.80+.07*Math.Sin(a*3+1)+.05*Math.Sin(a*5+2.2)+.04*Math.Sin(a*9), d=e/wob; int X=(int)x+600,Y=(int)(y*2)+600; double rough=Noise(X,Y,3)*18+Noise(X,Y,11)*20-19;
  if(d>1.16+Noise(X,Y,7)*.10) return (0,0,0,false);
  bool stone=d>.96&&d<1.15&&Noise(X,Y,9)>.60; if(stone){ double l=118+rough+26*(Noise(X-3,Y-4,9)-Noise(X+3,Y+4,9))*3; return (l,l*.95,l*.84,true); }
  if(d>1){ double l=84+rough*.8-(1.16-d)*110; return (l*1.02,l*.84,l*.60,true); }   // wet sand
  double wave=Noise((int)(x*.5)+500,(int)(y*2.2)+500,9), glint=Math.Sin(x*.04+y*.2+wave*5)*.5+.5, deep=Math.Min(1,(1-d)*2.4), s=wave*14+(glint>.92?44:glint>.83?16:0); return (74-34*deep+s*.8,104-14*deep+s,92+14*deep+s,true); }
 /// The kerb of a well, and what is in the middle: cement, or black water a long way down.
 static (double r,double g,double b,bool on) Kerb(double x,double y,bool open){ const double rx=44,ry=20,lip=10,high=15; int X=(int)x+300,Y=(int)y+300; double rough=Noise(X,Y,2)*12+Noise(X,Y,6)*18-15,k=(rx-lip)/rx,a=Math.Atan2(y/ry,x/rx),joint=(a+Math.PI)/(2*Math.PI)*14,near=Math.Abs(joint-Math.Round(joint)); bool In(double px,double py,double s)=>px*px/(rx*rx*s*s)+py*py/(ry*ry*s*s)<=1;
  if(In(x,y,1)&&!In(x,y,k)){ double l=138+rough+18*Math.Cos(a+.9)-(near<.035?48:0); return (l,l*.93,l*.80,true); }
  if(!In(x,y,1)){ if(y>0&&In(x,y-high,1)){ double down=0; while(down<high&&!In(x,y-down,1)) down++; double l=92+rough+24*Math.Cos(a-1.9)-down*1.5-(near<.03||Math.Abs(down-high*.5)<.8?24:0); return (l,l*.91,l*.76,true); } return (0,0,0,false); }
  if(open){ double l=!In(x,y-7,k)?52+rough*.6:12+rough*.25; bool glint=In(x+5,y-9,.30)&&Noise(X,Y*2,4)>.45; return glint?(58,82,96,true):(l,l*.95,l*.86,true); }
  double c=132+rough*.45+Noise(X,Y,14)*14-7; if(Math.Abs(y+2)<1.0&&Math.Abs(x)<14&&Noise(X,Y,1)>.25) c-=46; return (c,c*.99,c*.95,true); }   // the date, scratched with a nail
 /// Junktown on a table: green baize, little blocks for the houses, the wall of wrecks, and in the middle the fountain itself, seen from very far.
 static (double r,double g,double b,bool on) Table(double x,double y){ double u=(x/2+y)/1.0,v=(y-x/2); const double S=40; double rough=Noise((int)x+300,(int)y+300,2)*8-4; (double,double,double,bool) C(double r,double g,double b)=>(r+rough,g+rough,b+rough,true);
  // the blocks, from the front to the back: (centre u, centre v, half width, half depth, height, colour)
  foreach(var (cu,cv,hu,hv,z,r,g,b) in new[]{(16.0,18.0,7.0,5.0,11.0,150.0,78.0,58.0),(22.0,-14.0,6.0,6.0,8.0,120.0,112.0,104.0),(-6.0,24.0,8.0,4.0,8.0,196.0,176.0,150.0),(-20.0,10.0,5.0,7.0,9.0,120.0,112.0,104.0),(-16.0,-20.0,8.0,5.0,12.0,196.0,176.0,150.0),(6.0,-26.0,5.0,4.0,7.0,118.0,96.0,78.0),(-30.0,-30.0,3.0,3.0,6.0,70.0,92.0,132.0)}){ double tu=u+z,tv=v+z; if(Math.Abs(tu-cu)<hu&&Math.Abs(tv-cv)<hv) return C(r*1.12,g*1.12,b*1.12); double k=Math.Min(cu+hu-u,cv+hv-v); if(k>=0&&k<z&&Math.Abs(u+k-cu)<=hu+.01&&Math.Abs(v+k-cv)<=hv+.01) return u+k>=cu+hu-.6?C(r*.62,g*.62,b*.62):C(r*.8,g*.8,b*.8); }
  double fx=x*.62*8,fy=(y+2)*.62*8; if(Math.Abs(x)<26&&Math.Abs(y+2)<13){ var f=Basin(fx,fy,0); if(f.on) return f; }
  if(Math.Abs(u)<S&&Math.Abs(v)<S){ bool wall=Math.Abs(u)>S-3||Math.Abs(v)>S-3; return wall?C(104,74,56):C(142,120,88); }
  double d=0; while(d<26&&!(Math.Abs(u-d)<S&&Math.Abs(v-d)<S)) d++; if(d<26){ bool side=u-d>S-3||v-d>S-3; double w=d<5?70:0; if(d<5) return C(w+18,w-8,w-28); bool leg=Math.Abs(x)>66||Math.Abs(x)<5; return leg&&side?C(52,40,30):(0,0,0,false); } return (0,0,0,false); }
 static void Waters(){ Works(); Motel(); Watch(); Flat(Model,"wa4",82,42,26,Table); Flat(Spring,"bike4",150,66,0,Pool); Flat(Sealed,"bike5",44,20,15,(x,y)=>Kerb(x,y,false)); Flat(Opened,"wa1",44,20,15,(x,y)=>Kerb(x,y,true));
  foreach(var (slot,name,file,dir) in new[]{(Carrion,"wa2","mabromra",2),(Driver,"wa3","nmbrlpra",3)}){ var d=T.Vfs.ReadFile("art/critters/"+file+".frm"); if(d==null) throw new Exception(file); Slot(slot,name,One(d,dir,(c,x,y)=>slot==Carrion?Near(r[c]*.72+14,g[c]*.72+10,b[c]*.66+6):(byte)c)); } }
 /// The sign of Killian's store. Our own mod wears the place of that picture (582) for the infirmary of the Vault: the real one is read again from the game's archive and gets a place of its own.
 static byte[] killian; static void Own(){ byte[] d=killian; if(System.IO.File.Exists("work/tmp/dwsign.frm")) d=System.IO.File.ReadAllBytes("work/tmp/dwsign.frm"); if(d==null) throw new Exception("dwsign.frm : l'enseigne de Killian"); Slot(Darkwaters,"slide2se",d); Greeting(); }
 /// The board at the gate of Dépôtville: the Republic's own billboard, frame and legs, under a coat of paint of ours (tools/bienvenue.py) that welcomes people to Junktown and to the Republic at once.
 static void Greeting(){ Paint("bienvenue",Welcome,"slide3se"); Paint("vitrine",Shopsign,"wa5"); }
 static void Paint(string file,int slot,string name){ var d=(byte[])T.Vfs.ReadFile("art/scenery/ncrbill.frm").Clone(); var paint=System.IO.File.ReadAllBytes(Paths.Full("art/depot/"+file+".frm")); if(d.Length!=paint.Length||U16(d,62)!=U16(paint,62)) throw new Exception("bienvenue.frm : pas la taille de ncrbill.frm"); for(int i=74;i<d.Length;i++) if(paint[i]!=0) d[i]=paint[i]; Slot(slot,name,d); }
}
