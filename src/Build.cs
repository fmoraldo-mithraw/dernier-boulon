using System; using System.IO; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
public static class Grid {
 // tiny 3x5 digits
 static readonly string[] D={"111101101101111","010110010010111","111001111100111","111001111001111","101101111001001","111100111001111","111100111101111","111001001001001","111101111101111","111101111001111"};
 static void Dig(uint[] b,int w,int h,int x,int y,int n,uint c){ foreach(char ch in n.ToString()){ var g=D[ch-'0']; for(int j=0;j<5;j++)for(int i=0;i<3;i++) if(g[j*3+i]=='1') for(int q=0;q<4;q++){ int X=x+i*2+q%2,Y=y+j*2+q/2; if(X>=0&&Y>=0&&X<w&&Y<h) b[Y*w+X]=c; } x+=8; } }
 public static void Shot(FalloutMap m,int e,string path,int w,int h,int tile,float zoom,bool roofs,int step){ MapScenePainter.HexCenter(tile,out float cx,out float cy); var buf=new uint[w*h]; float vx=w/2f-(cx-MapScenePainter.WorldCenterX)*zoom, vy=h/2f-(cy-MapScenePainter.WorldCenterY)*zoom; MapScenePainter.Render(buf,w,h,m,e,T.Art,zoom,vx,vy,out _,out _,roofs);
  for(int hy=0;hy<200;hy+=step)for(int hx=0;hx<200;hx+=step){ MapScenePainter.HexCenter(BuildingGeometry.Tile(hx,hy),out float x,out float y); int sx=(int)(vx+(x-MapScenePainter.WorldCenterX)*zoom),sy=(int)(vy+(y-MapScenePainter.WorldCenterY)*zoom); if(sx<0||sy<0||sx>=w-2||sy>=h-2) continue; for(int q=0;q<9;q++) buf[Math.Min(h-1,sy+q/3)*w+Math.Min(w-1,sx+q%3)]=0xffffff00; Dig(buf,w,h,sx+4,sy-10,hx,0xff00ffff); Dig(buf,w,h,sx+4,sy+2,hy,0xffff80ff); }
  T.Png(path,buf,w,h); }
}
