using System; using System.Linq; using System.Text; using System.Collections.Generic; using OFFalloutEditor;
/// The game has no picture of a ghoul woman: both of its ghouls are men. This one is the lady in the evening dress of New Reno, every animation of it, with the
/// skin colors of the game's own ghoul and what is left of her hair. Made at every build from the player's files, never kept in git. Preview: tools/goule.py.
static class Ghoul{
 public const string Name="nfgoul", From="nfnice";
 static readonly int[] Flesh={195,194,193,192,191,190}, Green={75,74,73,72,71,70}, Hair={204,78,77,203,76};
 static int[] red=new int[256],green=new int[256],blue=new int[256];
 static int Kind(int c){ int r=red[c],g=green[c],b=blue[c]; if(c>=229||r<36||r-b<14) return 0; return r-g<=Math.Max(12,r*0.24)&&b<g*0.62?2:1; }
 static double Noise(int x,int y,int s){ double V(int a,int b){ uint n=unchecked((uint)(a*374761393L+b*668265263L+s*69069L)); n=unchecked((n^(n>>13))*1274126177u); return ((n^(n>>16))&1023)/1023.0; }
  int p=x/2,q=y/2; double fx=x%2/2.0,fy=y%2/2.0; return (V(p,q)*(1-fx)+V(p+1,q)*fx)*(1-fy)+(V(p,q+1)*(1-fx)+V(p+1,q+1)*fx)*fy; }
 static int Pick(int[] ramp,double v)=>ramp[Math.Min(ramp.Length-1,Math.Max(0,(int)v))];
 static byte[] Turn(byte[] frm){ var d=(byte[])frm.Clone(); int U16(int p)=>d[p]<<8|d[p+1]; int end=Math.Min(d.Length,62+(d[58]<<24|d[59]<<16|d[60]<<8|d[61]));
  for(int p=62;p+12<=end;){ int w=U16(p),h=U16(p+2),at=p+12; if(w*h==0||at+w*h>d.Length) break;
   for(int y=0;y<h;y++) for(int x=0;x<w;x++){ int i=at+y*w+x,c=d[i]; if(c==0) continue; int k=Kind(c); if(k==0) continue; double l=(red[c]*3+green[c]*5+blue[c])/9.0; int X=x-w/2+400,Y=h-y;
    if(k==2&&Noise(X,Y,7)<0.5){ d[i]=(byte)Pick(Hair,l/34); continue; }
    d[i]=(byte)Pick(Noise(X,Y,1)>0.6?Green:Flesh,(l-28)/22); }
   p=at+w*h; } return d; }
 public static int Files;
 /// Writes the pictures and adds the name at the end of the list: nothing before it moves.
 public static void Draw(){ var pal=T.Vfs.ReadFile("color.pal"); for(int i=0;i<256;i++){ red[i]=Math.Min(255,pal[i*3]*4); green[i]=Math.Min(255,pal[i*3+1]*4); blue[i]=Math.Min(255,pal[i*3+2]*4); }
  const string list="art/critters/critters.lst"; string text=Encoding.Latin1.GetString(T.Vfs.ReadFile(list)); var names=ProtoDatabase.SplitLines(T.Vfs.ReadFile(list)); if(names.Any(n=>n.StartsWith(Name,StringComparison.OrdinalIgnoreCase))) return;
  foreach(char a in "abcdefghijklmr") for(char b='a';b<='z';b++){ var d=T.Vfs.ReadFile("art/critters/"+From+a+b+".frm"); if(d==null) continue; GameList.Write(T.Vfs,"art/critters/"+Name+a+b+".frm",Turn(d),false,true); Files++; }
  if(Files<20) throw new Exception("ghoul : "+Files+" pictures");
  GameList.Write(T.Vfs,list,Encoding.Latin1.GetBytes(text.TrimEnd('\r','\n')+"\r\n"+Name+",11,1\r\n"),false,true); }
}
