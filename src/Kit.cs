using System; using System.IO; using System.IO.Compression; using System.Linq; using System.Collections.Generic; using OFFalloutEditor;
public static class T {
  public static string Root=Paths.Full("work/game"); public static GameFileSystem Vfs; public static ProtoDatabase Db; public static GameArt Art;
  public static void Open(){ Vfs=GameFileSystem.Open(Root); Db=ProtoDatabase.Load(Vfs); Art=new GameArt(Vfs); }
  public static FalloutMap Map(string n){ return FalloutMapIO.ReadBytes(Vfs.ReadMapForEdit(n),Db.SubtypeOf); }
  static uint Crc(byte[] a,byte[] b){ uint c=0xffffffff; foreach(var arr in new[]{a,b}) foreach(byte x in arr){ c^=x; for(int k=0;k<8;k++) c=(c&1)!=0?0xEDB88320^(c>>1):c>>1; } return ~c; }
  public static void Png(string path,uint[] buf,int w,int h){ using var f=File.Create(path); f.Write(new byte[]{137,80,78,71,13,10,26,10}); void Chunk(string t,byte[] d){ var tb=System.Text.Encoding.ASCII.GetBytes(t); var l=BitConverter.GetBytes(d.Length); Array.Reverse(l); f.Write(l); f.Write(tb); f.Write(d); var c=BitConverter.GetBytes(Crc(tb,d)); Array.Reverse(c); f.Write(c);} 
    var hd=new byte[13]; void BE(int v,int o){hd[o]=(byte)(v>>24);hd[o+1]=(byte)(v>>16);hd[o+2]=(byte)(v>>8);hd[o+3]=(byte)v;} BE(w,0);BE(h,4);hd[8]=8;hd[9]=2; Chunk("IHDR",hd); using var ms=new MemoryStream(); using(var z=new ZLibStream(ms,CompressionLevel.Fastest,true)){ var row=new byte[1+w*3]; for(int y=0;y<h;y++){ for(int x=0;x<w;x++){ uint v=buf[y*w+x]; row[1+x*3]=(byte)(v>>16);row[2+x*3]=(byte)(v>>8);row[3+x*3]=(byte)v;} z.Write(row);} } Chunk("IDAT",ms.ToArray()); Chunk("IEND",new byte[0]); }
  /// centre on hex, zoom
  public static void Shot(FalloutMap m,int e,string path,int w,int h,int tile,float zoom,bool roofs=true,bool walls=true){ MapScenePainter.HexCenter(tile,out float cx,out float cy); var buf=new uint[w*h]; for(int i=0;i<buf.Length;i++)buf[i]=0xff000000; MapScenePainter.Render(buf,w,h,m,e,Art,zoom,w/2f-(cx-MapScenePainter.WorldCenterX)*zoom,h/2f-(cy-MapScenePainter.WorldCenterY)*zoom,out _,out _,roofs,walls); Png(path,buf,w,h); }
  public static void Whole(FalloutMap m,int e,string path,int w,int h){ int save=m.EnteringElevation; m.EnteringElevation=e; var t=MapPreview.Render(m,Art,w,h); m.EnteringElevation=save; var b=new uint[w*h]; for(int y=0;y<h;y++)for(int x=0;x<w;x++){var c=t.px[(h-1-y)*w+x]; b[y*w+x]=(uint)(c.r<<16|c.g<<8|c.b);} Png(path,b,w,h); }
}
