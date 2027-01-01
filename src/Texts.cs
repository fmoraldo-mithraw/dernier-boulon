using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Text; using System.Text.RegularExpressions; using OFFalloutEditor;
/// French and English: how a text is read, translated and written in the lists of the game.
public static partial class Make {
 public static readonly SortedSet<string> Untold=new SortedSet<string>(StringComparer.Ordinal); static Dictionary<string,string> tr;
 static Dictionary<string,string> Table(){ if(tr!=null) return tr; tr=new Dictionary<string,string>(); if(File.Exists("content/tr.txt")) foreach(string l in File.ReadAllLines("content/tr.txt")) if(l.Trim().Length>0){ string[] p=Dsl.Both(l).Split('¦'); tr[p[0]]=p[1]; } return tr; }
 /// French and English of a text: "fr¦en", or a French one that the table translates.
 public static readonly Regex Sexes=new Regex(@"<([^<>^]*)\^([^<>^]*)>"); static bool woman;
 /// (le client^la cliente) between angle brackets says how a text speaks to a man and to a woman.
 public static (string fr,string en) Two(string s){ s=(s??"").Trim(); if(tr==null) Table(); if(s.IndexOf('^')>=0) s=Sexes.Replace(s,m=>m.Groups[woman?2:1].Value); int i=s.IndexOf('¦'); string fr=i<0?s:s.Substring(0,i).Trim(), en=i<0?"":s.Substring(i+1).Trim(); if(i<0){ if(fr.Length==0||fr=="..."||!fr.Any(char.IsLetter)) en=fr; else if(!Table().TryGetValue(fr,out en)){ Untold.Add(fr); en=fr; } }
  foreach(string t in new[]{fr,en}) if(t.Any(c=>c>255||c==0xC9||c==0xC0||c==0xCA||c==0xC8||c=='¦'||c=='|'||c=='{'||c=='}'||c=='^'||c=='<'||c=='>')) throw new Exception("bad letter: "+t); return (fr,en); }
 static byte[] Side(DialogueDocument d,string name,bool en){ var o=DialogueDocument.CreateNew(name+".MSG"); o.Entries.Clear(); foreach(var e in d.Entries){ var t=Two(e.Text); o.Entries.Add(new DialogueEntry{Id=e.Id,Sound=e.Sound,Text=en?t.en:t.fr}); } return o.WriteBytes(); }
 /// Reads and writes the texts of one language, as the Language list of SHELTER does.
 static void In(string language,Action what){ Fs.UseLanguage(language); try{ what(); } finally{ Fs.UseLanguage("french"); } }
 static void Both(Action<bool> what){ foreach(bool en in new[]{false,true}) In(en?"english":"french",()=>what(en)); }
 static void Text(string name,DialogueDocument doc){ Fame.Words(name,doc); if(Dry){ foreach(bool en in new[]{false,true}) Side(doc,name,en); return; }
  Both(en=>GameList.Write(Fs,"text/english/dialog/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false));
  // sfall reads this file instead for a heroine (FemaleDialogMsgs in ddraw.ini).
  if(doc.Entries.Any(e=>Sexes.IsMatch(e.Text??""))){ woman=true; try { Both(en=>GameList.Write(Fs,"text/english/dialog_female/"+name.ToLowerInvariant()+".msg",Side(doc,name,en),false,false)); } finally { woman=false; } } }
 /// Texts of the game's own lists, in both languages.
 public static void Rename(string file,int id,string name)=>Lists(file,new Dictionary<int,string>{{id,name}});
 public static void Name(string file,int id,string name,string about)=>Lists(file,new Dictionary<int,string>{{id,name},{id+1,about}});
 static void Lists(string file,IDictionary<int,string> texts){ Both(en=>GameList.SetTexts(Fs,"text/english/game/"+file+".msg",texts.ToDictionary(t=>t.Key,t=>{var w=Two(t.Value); return en?w.en:w.fr;}))); }
 public static void Fresh()=>T.Db=ProtoDatabase.Load(GameFileSystem.Open(T.Root));

}
