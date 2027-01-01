// Installateur du mod « Dernier Boulon » (C# 5, compilateur livre avec Windows : voir fabrique.ps1).
// Il pose le mod par-dessus un Fallout 2 qui a deja le Restoration Project (RPU), et propose d'aller chercher celui-ci s'il manque.
// Il ne supprime rien : l'ancienne version du mod part dans « _anciens_mods », et chaque fichier de reglages modifie y laisse une copie.
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Diagnostics;
using System.Drawing;
using System.Globalization;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Net;
using System.Reflection;
using System.Security.Cryptography;
using System.Security.Principal;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;

[assembly: AssemblyTitle("Dernier Boulon - installateur")]
[assembly: AssemblyProduct("Dernier Boulon (Last Bolt)")]
[assembly: AssemblyDescription("Mod pour Fallout 2 + Restoration Project")]
[assembly: AssemblyInformationalVersion("alpha 4")]
[assembly: AssemblyVersion("0.1.0.4")]
[assembly: AssemblyFileVersion("0.1.0.4")]

class Refus : Exception { public Refus(string m) : base(m) { } }

static class T {
  // Les textes sont dans langues.txt ; l'anglais y sert de cle, et de repli.
  public static readonly string[,] Langues = { { "fr", "Français" }, { "en", "English" }, { "de", "Deutsch" }, { "es", "Español" }, { "it", "Italiano" }, { "pl", "Polski" }, { "pt", "Português" }, { "ru", "Русский" }, { "cs", "Čeština" }, { "hu", "Magyar" } };
  static readonly Dictionary<string, Dictionary<string, string>> table = Charger();
  public static string Langue = Connue(CultureInfo.CurrentUICulture.TwoLetterISOLanguageName);
  public static string Connue(string l) { for (int i = 0; i < Langues.GetLength(0); i++) if (Langues[i, 0] == l) return l; return "en"; }
  static Dictionary<string, Dictionary<string, string>> Charger() {
    var t = new Dictionary<string, Dictionary<string, string>>(); Dictionary<string, string> un = null;
    using (var r = new StreamReader(Assembly.GetExecutingAssembly().GetManifestResourceStream("langues.txt"), Encoding.UTF8)) for (string l; (l = r.ReadLine()) != null; ) { if (l.StartsWith("#") || l.Length < 3) continue; if (l.StartsWith("= ")) t[l.Substring(2)] = un = new Dictionary<string, string>(); else un[l.Substring(0, 2)] = l.Substring(3); }
    return t;
  }
  public static string S(string en, params object[] v) { Dictionary<string, string> un; string x; if (!table.TryGetValue(en, out un) || !un.TryGetValue(Langue, out x)) x = en; x = x.Replace("\\n", "\r\n"); return v.Length == 0 ? x : string.Format(x, v); }
  public static IEnumerable<string> Cles() { return table.Keys; }
}

static class Moteur {
  public const string Version = "alpha 4", Mod = "dernier_boulon", Anciens = "_anciens_mods";
  // Le Restoration Project avec lequel le mod est fabrique et essaye.
  public const string RpuNom = "rpu_v2.4.34.exe", RpuSha = "226b2252840a9230bb4ced1550becb2bd69d3580c15ee5c2148d5dc0a750f898",
    RpuUrl = "https://github.com/BGforgeNet/Fallout2_Restoration_Project/releases/download/v2.4.34/rpu_v2.4.34.exe",
    RpuPage = "https://github.com/BGforgeNet/Fallout2_Restoration_Project/releases/tag/v2.4.34";
  static readonly Encoding L1 = Encoding.GetEncoding(28591);
  public static Action<string> Dire = delegate { };
  public static Action<int> Avance = delegate { };

  static Stream Ressource(string nom) { return Assembly.GetExecutingAssembly().GetManifestResourceStream(nom); }

  // ---- trouver le jeu
  public static bool EstLeJeu(string d) {
    try { return !string.IsNullOrEmpty(d) && File.Exists(Path.Combine(d, "master.dat")) && File.Exists(Path.Combine(d, "critter.dat")) && (File.Exists(Path.Combine(d, "fallout2.exe")) || File.Exists(Path.Combine(d, "fallout2HR.exe"))); }
    catch (ArgumentException) { return false; }
  }
  static string Lire(RegistryKey racine, string cle, string val) { try { using (var k = racine.OpenSubKey(cle)) return k == null ? null : k.GetValue(val) as string; } catch { return null; } }
  public static string Chercher() {
    var ou = new List<string>(); string ici = Path.GetDirectoryName(Application.ExecutablePath); ou.Add(ici); ou.Add(Path.GetDirectoryName(ici));
    foreach (string steam in new[] { Lire(Registry.CurrentUser, @"Software\Valve\Steam", "SteamPath"), Lire(Registry.LocalMachine, @"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath"), @"C:\Program Files (x86)\Steam" }) {
      if (string.IsNullOrEmpty(steam)) continue; var bib = new List<string> { steam.Replace('/', '\\') };
      try { string v = Path.Combine(steam, @"steamapps\libraryfolders.vdf"); if (File.Exists(v)) foreach (Match m in Regex.Matches(File.ReadAllText(v), "\"path\"\\s+\"([^\"]+)\"")) bib.Add(m.Groups[1].Value.Replace(@"\\", @"\")); } catch { }
      foreach (string b in bib) ou.Add(Path.Combine(b, @"steamapps\common\Fallout 2"));
    }
    foreach (string r in new[] { @"SOFTWARE\WOW6432Node\GOG.com\Games", @"SOFTWARE\GOG.com\Games" }) try { using (var k = Registry.LocalMachine.OpenSubKey(r)) if (k != null) foreach (string n in k.GetSubKeyNames()) ou.Add(Lire(Registry.LocalMachine, r + "\\" + n, "path")); } catch { }
    ou.AddRange(new[] { @"C:\GOG Games\Fallout 2", @"C:\Program Files (x86)\GOG Galaxy\Games\Fallout 2", @"C:\Games\Fallout 2", @"C:\Program Files (x86)\BlackIsle\Fallout2" });
    return ou.FirstOrDefault(EstLeJeu) ?? "";
  }

  // ---- ce qu'on sait du jeu
  public static bool RpuPresent(string jeu) { return File.Exists(Path.Combine(jeu, @"mods\rpu.dat")); }
  public static bool ModPresent(string jeu) { return Directory.Exists(Path.Combine(jeu, "mods", Mod)); }
  public static bool JeuLance() { return Process.GetProcesses().Any(p => { try { string n = p.ProcessName.ToLowerInvariant(); return n == "fallout2" || n == "fallout2hr"; } catch { return false; } }); }
  public static bool Inscriptible(string jeu) { try { string f = Path.Combine(jeu, "mods", ".essai_boulon"); File.WriteAllText(f, ""); File.Delete(f); return true; } catch (UnauthorizedAccessException) { return false; } catch (IOException) { return false; } }

  /// Un fichier d'une archive .dat de Fallout 2 (l'arbre est a la fin du fichier), ou null.
  public static byte[] DuDat(string dat, string nom) {
    using (var f = new BinaryReader(File.OpenRead(dat))) {
      f.BaseStream.Seek(-8, SeekOrigin.End); uint arbre = f.ReadUInt32(), taille = f.ReadUInt32(); f.BaseStream.Seek((long)taille - arbre - 8, SeekOrigin.Begin); uint n = f.ReadUInt32();
      for (uint i = 0; i < n; i++) { string e = L1.GetString(f.ReadBytes((int)f.ReadUInt32())); bool serre = f.ReadByte() != 0; uint vraie = f.ReadUInt32(), stockee = f.ReadUInt32(), a = f.ReadUInt32();
        if (!e.TrimStart('\\').Equals(nom, StringComparison.OrdinalIgnoreCase)) continue; f.BaseStream.Seek(a, SeekOrigin.Begin); byte[] b = f.ReadBytes((int)stockee); if (!serre) return b;
        using (var z = new DeflateStream(new MemoryStream(b, 2, b.Length - 2), CompressionMode.Decompress)) { var o = new MemoryStream(); z.CopyTo(o); return o.ToArray(); } }
    } return null;
  }
  static List<string> Lignes(byte[] b) { var l = L1.GetString(b).Replace("\r", "").Split('\n').Select(z => z.Split('#', ';')[0].Trim().ToLowerInvariant()).ToList(); while (l.Count > 0 && l[l.Count - 1] == "") l.RemoveAt(l.Count - 1); return l; }
  static byte[] DuMod(string nom) { using (var z = new ZipArchive(Ressource("mod.zip"))) { var e = z.GetEntry(nom); if (e == null) return null; using (var s = e.Open()) { var o = new MemoryStream(); s.CopyTo(o); return o.ToArray(); } } }
  /// Le mod prolonge la liste des scripts du RPU : si celle du jeu a change, les numeros ne tombent plus juste et le jeu lancerait les mauvais scripts.
  public static bool ListesAccordees(string jeu, out string pourquoi) {
    pourquoi = ""; byte[] a = DuDat(Path.Combine(jeu, @"mods\rpu.dat"), @"scripts\scripts.lst"), b = DuMod("scripts/scripts.lst"); if (a == null || b == null) { pourquoi = "scripts.lst"; return false; }
    var rpu = Lignes(a); var mod = Lignes(b); if (rpu.Count > mod.Count) { pourquoi = rpu.Count + " > " + mod.Count; return false; }
    for (int i = 0; i < rpu.Count; i++) if (rpu[i] != mod[i]) { pourquoi = "ligne " + (i + 1) + " : " + rpu[i] + " / " + mod[i]; return false; } return true;
  }

  // ---- installer
  static string Jour() { return DateTime.Now.ToString("yyyyMMdd_HHmmss"); }
  static void Garder(string jeu, string f) { if (!File.Exists(f)) return; string d = Path.Combine(jeu, Anciens); Directory.CreateDirectory(d); File.Copy(f, Path.Combine(d, Path.GetFileNameWithoutExtension(f) + "_" + Jour() + Path.GetExtension(f)), true); }
  static void Ecrire(string f, string t) { if (File.Exists(f)) File.SetAttributes(f, FileAttributes.Normal); File.WriteAllText(f, t, L1); }
  public static string Ordonner(string t, bool poser) { var l = t.Replace("\r", "").Split('\n').Where(z => !z.Trim().Equals(Mod, StringComparison.OrdinalIgnoreCase)).ToList(); while (l.Count > 0 && l[l.Count - 1].Trim() == "") l.RemoveAt(l.Count - 1); if (poser) l.Add(Mod); return string.Join("\r\n", l) + "\r\n"; }
  public static string Section(string t, string section, bool poser) {
    string titre = section.Substring(0, section.IndexOf(']') + 1); t = Regex.Replace(t, "(?ms)^" + Regex.Escape(titre) + @".*?(?=^\[|\Z)", "").TrimEnd(); string s = poser ? Regex.Replace(section.Trim(), "\r?\n", "\r\n") : "";
    return (t == "" ? s : s == "" ? t : t + "\r\n\r\n" + s) + "\r\n"; }
  // la rubrique Karma de la fiche du personnage : CityRepsList de ddraw.ini, comme tools/reputations.py
  const string VillesDuJeu = "0:47,2:48,1:49,4:50,5:51,3:52,8:53,6:54,7:55,13:56,10:57,11:59,14:61,17:63,19:64,18:65,25:66,9:294,20:308";
  static string Reputations() { using (var r = new StreamReader(Ressource("cityreps.txt"), L1)) return r.ReadToEnd().Trim(); }
  public static string Villes(string s, string nous, bool poser) {
    string nl = s.Contains("\r\n") ? "\r\n" : "\n"; var m = Regex.Match(s, @"(?m)^[ \t]*CityRepsList[ \t]*=[ \t]*([^\r\n;]*)"); var g = new HashSet<string>(nous.Split(',').Select(x => x.Split(':')[1]));
    var avant = (m.Success ? m.Groups[1].Value : VillesDuJeu).Split(',').Select(x => x.Trim()).Where(x => x.Contains(":") && !g.Contains(x.Split(':')[1].Trim())).ToList(); if (avant.Count == 0) avant = VillesDuJeu.Split(',').ToList();
    string ligne = poser ? string.Join(",", avant.Concat(nous.Split(','))) : string.Join(",", avant); if (!poser && ligne == VillesDuJeu) ligne = null;
    if (m.Success) return ligne == null ? s.Substring(0, m.Index) + new Regex(@"^[^\r\n]*\r?\n?").Replace(s.Substring(m.Index), "", 1) : s.Substring(0, m.Groups[1].Index) + ligne + s.Substring(m.Groups[1].Index + m.Groups[1].Length);
    if (ligne == null) return s; var k = Regex.Match(s, @"(?m)^;[ \t]*CityRepsList[^\r\n]*\r?\n"); if (!k.Success) k = Regex.Match(s, @"(?mi)^\[Misc\][^\r\n]*\r?\n");
    return k.Success ? s.Insert(k.Index + k.Length, "CityRepsList=" + ligne + nl) : s.TrimEnd() + nl + nl + "[Misc]" + nl + "CityRepsList=" + ligne + nl; }
  static void PoserVilles(string jeu, bool poser) { string f = Path.Combine(jeu, "ddraw.ini"); if (!File.Exists(f)) return; string s = File.ReadAllText(f, L1), t = Villes(s, Reputations(), poser); if (t != s) { Garder(jeu, f); Ecrire(f, t); } }
  static string Panneau() { using (var r = new StreamReader(Ressource("elevators.ini"), L1)) return r.ReadToEnd(); }
  static string Sha(Stream s) { using (var h = SHA256.Create()) return BitConverter.ToString(h.ComputeHash(s)).Replace("-", "").ToLowerInvariant(); }

  public static void Verifier(string jeu) {
    if (!EstLeJeu(jeu)) throw new Refus(T.S("This is not a Fallout 2 folder: master.dat, critter.dat or fallout2.exe is missing."));
    if (JeuLance()) throw new Refus(T.S("Fallout 2 is running. Close it, then try again."));
  }
  /// hd : poser ou enlever l'eclairage HD-2D ; null le laisse comme il est, a jour s'il est pose.
  public static void Installer(string jeu, bool force, bool? hd) {
    Verifier(jeu); string mods = Path.Combine(jeu, "mods"), ordre = Path.Combine(mods, "mods_order.txt"), but = Path.Combine(mods, Mod), neuf = but + ".nouveau"; string pq;
    if (!RpuPresent(jeu)) throw new Refus(T.S("The Restoration Project (RPU) is missing: the mod cannot work without it."));
    if (!File.Exists(ordre)) throw new Refus(T.S("mods\\mods_order.txt is missing. Start Fallout 2 once, close it, then try again."));
    if (!ListesAccordees(jeu, out pq)) { Dire("RPU scripts.lst : " + pq); if (!force) throw new Refus(T.S("This version of the Restoration Project is not the one the mod was made for (RPU 2.4.34): its script lists differ, and the game would run the wrong ones.")); }
    // le dossier data du jeu passe devant les mods : une liste de personnages trop courte y ferait planter le jeu
    string lst = Path.Combine(jeu, @"data\proto\critters\critters.lst"); if (File.Exists(lst)) { int a = Lignes(File.ReadAllBytes(lst)).Count, b = Lignes(DuMod("proto/critters/critters.lst")).Count; if (a < b) throw new Refus(T.S("Another tool left a character list that is too short in {0} ({1} lines, {2} needed). Move that file elsewhere, then try again.", @"data\proto\critters\critters.lst", a, b)); }
    // une copie de la liste des dessins, laissee par SHELTER : nos numeros (200 a 299) y sont inscrits aussi (tools/liste_dessins.py)
    string des = Path.Combine(jeu, @"data\art\critters\critters.lst"); if (File.Exists(des)) {
      var u = Lignes(File.ReadAllBytes(des)); var m = Lignes(DuMod("art/critters/critters.lst")); Func<string, string> nom = x => x.Split(',')[0].Trim().ToLowerInvariant(); var nous = new HashSet<string>(m.Skip(200).Take(100).Select(nom)); nous.Add("reserv");
      if (u.Skip(200).Take(100).Any(x => !nous.Contains(nom(x)))) throw new Refus(T.S("Another tool already uses the picture numbers 200 to 299 in {0}. Move that file elsewhere, then try again.", @"data\art\critters\critters.lst"));
      var y = u.Take(200).Concat(Enumerable.Repeat("reserv,11,1", Math.Max(0, 200 - u.Count))).Concat(m.Skip(200).Take(100)).Concat(u.Skip(300)); Garder(jeu, des); Ecrire(des, string.Join("\r\n", y) + "\r\n"); }
    if (Directory.Exists(neuf)) Directory.Delete(neuf, true);   // le reste d'une installation interrompue : ce dossier n'est jamais qu'a nous
    Dire(T.S("Copying the mod files...")); int n = 0; var somme = new Dictionary<string, string>();
    try {
      using (var z = new ZipArchive(Ressource("mod.zip"))) {
        foreach (string l in Encoding.UTF8.GetString(DuMod("sommes.txt")).Split('\n')) if (l.Length > 66) somme[l.Substring(66).TrimEnd('\r')] = l.Substring(0, 64);
        var tout = z.Entries.Where(e => e.Name != "" && e.FullName != "sommes.txt").ToList(); string racine = Path.GetFullPath(neuf) + "\\";
        foreach (var e in tout) { string f = Path.GetFullPath(Path.Combine(neuf, e.FullName.Replace('/', '\\'))); if (!f.StartsWith(racine)) throw new Refus(e.FullName); Directory.CreateDirectory(Path.GetDirectoryName(f)); using (var s = e.Open()) using (var o = File.Create(f)) s.CopyTo(o); if (++n % 20 == 0) Avance(n * 70 / tout.Count); }
        if (n != somme.Count) throw new IOException(n + " / " + somme.Count);
      }
      Dire(T.S("Checking the {0} files...", n)); int v = 0; foreach (var k in somme) { using (var s = File.OpenRead(Path.Combine(neuf, k.Key.Replace('/', '\\')))) if (Sha(s) != k.Value) throw new IOException(T.S("Damaged file: {0}", k.Key)); if (++v % 40 == 0) Avance(70 + v * 20 / somme.Count); }
    } catch { try { if (Directory.Exists(neuf)) Directory.Delete(neuf, true); } catch { } throw; }
    string vieux = null;
    if (Directory.Exists(but)) { Directory.CreateDirectory(Path.Combine(jeu, Anciens)); vieux = Path.Combine(jeu, Anciens, Mod + "_" + Jour()); Directory.Move(but, vieux); Dire(T.S("Previous version kept in {0}", vieux)); }
    try { Directory.Move(neuf, but); } catch { if (vieux != null) Directory.Move(vieux, but); throw; }
    Garder(jeu, ordre); Ecrire(ordre, Ordonner(File.ReadAllText(ordre, L1), true)); Dire(T.S("mods_order.txt: the mod is on the last line."));
    string asc = Path.Combine(mods, "elevators.ini"); Garder(jeu, asc); Ecrire(asc, Section(File.Exists(asc) ? File.ReadAllText(asc, L1) : "", Panneau(), true)); Dire(T.S("elevators.ini: panel of the bunker lift added."));
    PoserVilles(jeu, true);
    foreach (string c in Caches(jeu, somme.Keys)) Dire(T.S("Warning, this file takes precedence over the mod's: {0}", c));
    string eclairage = Path.Combine(but, "hd2d"); Hd.Souci = ""; bool veut = hd ?? Hd.Pose(jeu);
    if (veut && Directory.Exists(eclairage)) { Hd.Poser(jeu, eclairage); if (Hd.Souci != "") Dire(Hd.Souci); } else if (!veut) Hd.Enlever(jeu);
    Avance(100); Dire(T.S("Last Bolt {0} is installed.", Version));
  }
  static IEnumerable<string> Caches(string jeu, IEnumerable<string> noms) { foreach (string n in noms) if (!n.StartsWith("maps/") && File.Exists(Path.Combine(jeu, "data", n.Replace('/', '\\')))) yield return "data\\" + n.Replace('/', '\\'); }
  public static void Enlever(string jeu) {
    Verifier(jeu); string mods = Path.Combine(jeu, "mods"), but = Path.Combine(mods, Mod), ordre = Path.Combine(mods, "mods_order.txt"), asc = Path.Combine(mods, "elevators.ini"); if (!Directory.Exists(but)) throw new Refus(T.S("The mod is not installed here."));
    Directory.CreateDirectory(Path.Combine(jeu, Anciens)); string la = Path.Combine(jeu, Anciens, Mod + "_" + Jour()); Directory.Move(but, la);
    if (File.Exists(ordre)) { Garder(jeu, ordre); Ecrire(ordre, Ordonner(File.ReadAllText(ordre, L1), false)); } if (File.Exists(asc)) { Garder(jeu, asc); Ecrire(asc, Section(File.ReadAllText(asc, L1), Panneau(), false)); }
    PoserVilles(jeu, false); Hd.Enlever(jeu);
    Avance(100); Dire(T.S("Mod removed. It is kept in {0}", la));
  }

  // ---- le Restoration Project
  public static string TelechargerRpu(string url, string sha, Func<bool> arret) {
    string d = Path.Combine(Path.GetTempPath(), "dernier_boulon"), f = Path.Combine(d, RpuNom), part = f + ".part"; Directory.CreateDirectory(d);
    if (File.Exists(f)) { Dire(T.S("Checking the file already downloaded...")); string h; using (var s = File.OpenRead(f)) h = Sha(s); if (h == sha) return f; }
    ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072; var q = (HttpWebRequest)WebRequest.Create(url); q.UserAgent = "installateur-fallout2"; q.Timeout = 30000; q.ReadWriteTimeout = 60000; Dire(T.S("Downloading {0}", url));
    using (var r = q.GetResponse()) { long total = r.ContentLength, fait = 0; var disque = new DriveInfo(Path.GetPathRoot(d)); if (total > 0 && disque.AvailableFreeSpace < total + (200L << 20)) throw new Refus(T.S("Not enough room on drive {0}", disque.Name));
      using (var s = r.GetResponseStream()) using (var o = File.Create(part)) { var b = new byte[1 << 17]; int n; while ((n = s.Read(b, 0, b.Length)) > 0) { if (arret()) throw new OperationCanceledException(); o.Write(b, 0, n); fait += n; if (total > 0) Avance((int)(fait * 100 / total)); } } }
    Dire(T.S("Checking the download...")); string g; using (var s = File.OpenRead(part)) g = Sha(s); if (g != sha) { File.Delete(part); throw new Refus(T.S("The downloaded file is not the one that was expected. It was not started.")); }
    if (File.Exists(f)) File.Delete(f); File.Move(part, f); return f;
  }
  public static void LancerRpu(string exe, string jeu) { Dire(T.S("The Restoration Project installer is opening. Keep the folder it suggests, and pick your language.")); using (var p = Process.Start(new ProcessStartInfo(exe, "/DIR=\"" + jeu.TrimEnd('\\') + "\"") { UseShellExecute = true })) if (p != null) p.WaitForExit(); }
}

/// L'eclairage HD-2D : un sfall 4.4.8 modifie, pose a la demande. La meme chose que hd2d/installe.py : une regle changee dans l'un se change dans l'autre.
static class Hd {
  const string Sfall = "4.4.8", Avant = "hd2d_avant.txt", Garde = "ddraw_avant_hd2d.dll", Refuse = "hd2d_enleve.txt"; static readonly Encoding L1 = Encoding.GetEncoding(28591);
  /// Pourquoi il n'a pas ete pose, apres une installation. Vide : tout va bien.
  public static string Souci = "";
  static bool Notre(byte[] b) { return L1.GetString(b).IndexOf("HD2D: premiere carte", StringComparison.Ordinal) >= 0; }
  public static bool Pose(string jeu) { try { string f = Path.Combine(jeu, "ddraw.dll"); return File.Exists(f) && Notre(File.ReadAllBytes(f)); } catch { return false; } }
  static string Valeur(string s, string k) { var m = Regex.Match(s, @"(?m)^[ \t]*" + k + @"[ \t]*=([^\r\n;]*)"); return m.Success ? m.Groups[1].Value.Trim() : ""; }
  static string Changer(string s, string k, string v) { return new Regex(@"(?m)^([ \t]*" + k + @"[ \t]*=)[^\r\n]*").Replace(s, m => m.Groups[1].Value + v, 1); }
  static void Ecrire(string f, string s) { if (File.Exists(f)) File.SetAttributes(f, FileAttributes.Normal); File.WriteAllText(f, s, L1); }
  static int Nombre(string s, int d) { int n; return int.TryParse(s, out n) && n > 0 ? n : d; }
  /// Mode de sfall, taille a l'ecran, taille de la vue. La vue du joueur est gardee, sauf si elle n'a pas la forme de l'ecran (elle serait etiree).
  public static int[] Affichage(int l, int h, bool doublee, bool fenetre, Size ecran) {
    int vl = doublee ? l / 2 : l, vh = doublee ? h / 2 : h; if (fenetre && (l < ecran.Width || h < ecran.Height)) return new[] { 5, l, h, vl, vh };
    if (Math.Abs((long)vl * ecran.Height - (long)vh * ecran.Width) * 100 > (long)vh * ecran.Width) { int k = Enumerable.Range(1, 6).Where(x => ecran.Width % x == 0 && ecran.Height % x == 0 && ecran.Height / x >= 480).OrderBy(x => Math.Abs(ecran.Height / x - 720)).DefaultIfEmpty(1).First(); vl = ecran.Width / k; vh = ecran.Height / k; }
    return new[] { 6, ecran.Width, ecran.Height, vl, vh }; }
  public static void Poser(string jeu, string source) {
    Souci = ""; string dll = Path.Combine(jeu, "ddraw.dll"), dd = Path.Combine(jeu, "ddraw.ini"), hr = Path.Combine(jeu, "f2_res.ini"), vieux = Path.Combine(jeu, Moteur.Anciens), neuf = Path.Combine(source, "ddraw.dll"), ini = Path.Combine(jeu, "hd2d.ini");
    byte[] b = File.Exists(dll) ? File.ReadAllBytes(dll) : new byte[0]; bool notre = Notre(b);
    if (!File.Exists(dd) || !File.Exists(hr) || !notre && (FileVersionInfo.GetVersionInfo(dll).FileVersion ?? "").Trim() != Sfall) { Souci = T.S("The mod is installed, but not the HD-2D lighting: it needs sfall 4.4.8, the version that comes with the Restoration Project 2.4.34."); return; }
    if (!File.Exists(Path.Combine(jeu, "d3dx9_43.dll")) && !File.Exists(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.SystemX86), "d3dx9_43.dll"))) { Souci = T.S("The mod is installed, but not the HD-2D lighting: d3dx9_43.dll is missing. Install Microsoft's DirectX End-User Runtimes (June 2010), then run this setup again."); return; }
    Directory.CreateDirectory(vieux); if (!notre) File.Copy(dll, Path.Combine(vieux, Garde), true);
    File.SetAttributes(dll, FileAttributes.Normal); File.WriteAllBytes(dll, File.ReadAllBytes(neuf));
    if (!notre) {      // premiere fois : l'affichage passe du patch haute resolution a sfall
      string s = File.ReadAllText(dd, L1), t = File.ReadAllText(hr, L1); int[] a = Affichage(Nombre(Valeur(t, "SCR_WIDTH"), 1280), Nombre(Valeur(t, "SCR_HEIGHT"), 720), Valeur(t, "SCALE_2X") == "1", Valeur(t, "WINDOWED") == "1" && Valeur(t, "WINDOWED_FULLSCREEN") != "1", Screen.PrimaryScreen.Bounds.Size); var g = new StringBuilder();
      Action<string, int> sf = (k, v) => { g.Append("ddraw.ini|" + k + "|" + Valeur(s, k) + "\n"); s = Changer(s, k, v.ToString()); }, re = (k, v) => { g.Append("f2_res.ini|" + k + "|" + Valeur(t, k) + "\n"); t = Changer(t, k, v.ToString()); };
      sf("Mode", a[0]); sf("GraphicsWidth", a[1]); sf("GraphicsHeight", a[2]); re("GRAPHICS_MODE", 0); re("SCALE_2X", 0); re("SCR_WIDTH", a[3]); re("SCR_HEIGHT", a[4]);
      Ecrire(Path.Combine(vieux, Avant), g.ToString()); Ecrire(dd, s); Ecrire(hr, t); }
    if (!File.Exists(ini)) File.Copy(Path.Combine(source, "hd2d.ini"), ini);
    if (File.Exists(Path.Combine(vieux, Refuse))) File.Delete(Path.Combine(vieux, Refuse));
    Moteur.Dire(T.S("HD-2D lighting is in place. Your previous display settings are kept, and come back if you remove it."));
  }
  /// Remet le sfall d'avant et la valeur de chaque reglage touche ; ceux qui ont change depuis restent comme ils sont.
  public static void Enlever(string jeu) {
    string vieux = Path.Combine(jeu, Moteur.Anciens), garde = Path.Combine(vieux, Garde), avant = Path.Combine(vieux, Avant), dll = Path.Combine(jeu, "ddraw.dll"); if (!Pose(jeu) || !File.Exists(garde)) return;
    File.SetAttributes(dll, FileAttributes.Normal); File.WriteAllBytes(dll, File.ReadAllBytes(garde));
    if (File.Exists(avant)) foreach (string x in File.ReadAllLines(avant, L1)) { string[] p = x.Split('|'); if (p.Length != 3) continue; string f = Path.Combine(jeu, p[0]); if (File.Exists(f)) Ecrire(f, Changer(File.ReadAllText(f, L1), p[1], p[2])); }
    File.WriteAllText(Path.Combine(vieux, Refuse), "HD-2D : enleve / removed\r\n"); Moteur.Dire(T.S("HD-2D lighting removed: sfall and your display settings are back as they were."));
  }
}

class Fenetre : Form {
  readonly TextBox dossier = new TextBox(), journal = new TextBox(); readonly Label etat = new Label(); readonly ProgressBar barre = new ProgressBar();
  readonly Button autre = new Button(), poser = new Button(), rpu = new Button(), oter = new Button(), fermer = new Button(); volatile bool stop; bool occupe;
  static readonly Color Bleu = Color.FromArgb(22, 44, 92), Jaune = Color.FromArgb(246, 206, 64);

  readonly Label titre = new Label(), sous = new Label(), quel = new Label(); readonly ComboBox langue = new ComboBox(); readonly CheckBox hd = new CheckBox(); string vu = null;
  public Fenetre(string jeu) {
    SuspendLayout(); Font = new Font("Segoe UI", 9f); AutoScaleDimensions = new SizeF(96f, 96f); AutoScaleMode = AutoScaleMode.Dpi; ClientSize = new Size(640, 558); FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false; StartPosition = FormStartPosition.CenterScreen;
    try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
    var haut = new Panel { BackColor = Bleu, Dock = DockStyle.Top, Height = 74 };
    titre.ForeColor = Jaune; titre.Font = new Font("Segoe UI", 18f, FontStyle.Bold); titre.AutoSize = true; titre.Location = new Point(16, 8); sous.ForeColor = Color.White; sous.AutoSize = true; sous.Location = new Point(19, 45);
    langue.DropDownStyle = ComboBoxStyle.DropDownList; langue.SetBounds(501, 14, 120, 24); for (int k = 0; k < T.Langues.GetLength(0); k++) { langue.Items.Add(T.Langues[k, 1]); if (T.Langues[k, 0] == T.Langue) langue.SelectedIndex = k; } langue.SelectedIndexChanged += delegate { T.Langue = T.Langues[langue.SelectedIndex, 0]; Nommer(); };
    haut.Controls.Add(langue); haut.Controls.Add(titre); haut.Controls.Add(sous); Controls.Add(haut);
    quel.AutoSize = true; quel.Location = new Point(16, 88); Controls.Add(quel);
    dossier.SetBounds(19, 109, 482, 24); dossier.Text = jeu; dossier.TextChanged += delegate { Voir(); }; Controls.Add(dossier);
    autre.SetBounds(510, 107, 111, 27); autre.Click += delegate { using (var f = new FolderBrowserDialog { Description = T.S("Pick the Fallout 2 folder (the one with master.dat)"), SelectedPath = dossier.Text }) if (f.ShowDialog(this) == DialogResult.OK) dossier.Text = f.SelectedPath; }; Controls.Add(autre);
    etat.SetBounds(19, 144, 602, 108); Controls.Add(etat);
    hd.SetBounds(19, 254, 602, 38); hd.CheckAlign = hd.TextAlign = ContentAlignment.TopLeft; Controls.Add(hd);
    poser.SetBounds(19, 300, 190, 34); poser.Font = new Font(Font, FontStyle.Bold); poser.Click += delegate { Poser(); }; Controls.Add(poser);
    rpu.SetBounds(219, 300, 232, 34); rpu.Click += delegate { Rpu(); }; Controls.Add(rpu);
    oter.SetBounds(461, 300, 160, 34); oter.Click += delegate { Oter(); }; Controls.Add(oter);
    barre.SetBounds(19, 346, 602, 14); Controls.Add(barre);
    journal.SetBounds(19, 370, 602, 138); journal.Multiline = true; journal.ReadOnly = true; journal.ScrollBars = ScrollBars.Vertical; journal.BackColor = Color.White; Controls.Add(journal);
    fermer.SetBounds(511, 518, 110, 28); fermer.Click += delegate { if (occupe) stop = true; else Close(); }; Controls.Add(fermer);
    FormClosing += (o, e) => { if (occupe) { stop = true; e.Cancel = true; } };
    Moteur.Dire = m => Ici(() => { journal.AppendText(m + "\r\n"); Programme.Noter(m); }); Moteur.Avance = n => Ici(() => barre.Value = Math.Max(0, Math.Min(100, n)));
    ResumeLayout(false); PerformLayout(); Nommer(); ActiveControl = poser;
  }
  void Nommer() {
    Text = T.S("Last Bolt - setup ({0})", Moteur.Version); titre.Text = T.S("LAST BOLT"); sous.Text = T.S("A mod for Fallout 2 and the Restoration Project, version {0}", Moteur.Version); quel.Text = T.S("Fallout 2 folder:"); autre.Text = T.S("Browse..."); rpu.Text = T.S("Get the Restoration Project..."); oter.Text = T.S("Remove the mod"); hd.Text = T.S("HD-2D lighting (experimental): lamps, shadows and glow over the original graphics. In the game, F11 turns it on or off, and Ctrl+F11 the blur."); fermer.Text = occupe ? T.S("Stop") : T.S("Close"); Voir();
  }
  void Ici(Action a) { if (!IsHandleCreated) { if (!InvokeRequired) a(); return; } if (InvokeRequired) BeginInvoke(a); else a(); }
  void Voir() {
    string j = dossier.Text.Trim(); bool ok = Moteur.EstLeJeu(j), r = ok && Moteur.RpuPresent(j), m = ok && Moteur.ModPresent(j); poser.Text = m ? T.S("Update the mod") : T.S("Install the mod");
    var s = new StringBuilder(); s.AppendLine((ok ? "\u2714  " : "\u2718  ") + (ok ? T.S("Fallout 2 is here.") : T.S("Fallout 2 is not in this folder. Pick the one with master.dat.")));
    if (ok) { s.AppendLine((r ? "\u2714  " : "\u2718  ") + (r ? T.S("The Restoration Project is here (with sfall).") : T.S("The Restoration Project is missing. The mod needs it, and it also brings sfall: use the button below."))); s.AppendLine((m ? "\u2714  " : "\u2022  ") + (m ? T.S("A version of the mod is already installed. It will be kept aside, and your saved games are not touched.") : T.S("The mod is not installed yet."))); }
    if (T.Langue != "fr" && T.Langue != "en") s.AppendLine("\u2022  " + T.S("The mod's own texts are in English and in French only."));
    if (j != vu && !occupe) { vu = j; hd.Checked = ok && Hd.Pose(j); }      // la case dit ce qui est en place, jusqu'a ce qu'on y touche
    hd.Enabled = r && !occupe; etat.Text = s.ToString(); langue.Enabled = !occupe; poser.Enabled = r && !occupe; rpu.Enabled = ok && !r && !occupe; oter.Enabled = m && !occupe; dossier.Enabled = autre.Enabled = !occupe;
  }
  void Faire(Action travail, Action apres) {
    occupe = true; stop = false; barre.Value = 0; fermer.Text = T.S("Stop"); Voir();
    var t = new Thread(() => { Exception x = null; try { travail(); } catch (Exception e) { x = e; } Ici(() => { occupe = false; fermer.Text = T.S("Close"); Voir(); if (x is OperationCanceledException) Moteur.Dire(T.S("Stopped.")); else if (x != null) { Moteur.Dire((x is Refus ? "" : x.GetType().Name + " : ") + x.Message); MessageBox.Show(this, x.Message, Text, MessageBoxButtons.OK, MessageBoxIcon.Warning); } else if (apres != null) apres(); }); }); t.IsBackground = true; t.SetApartmentState(ApartmentState.STA); t.Start();
  }
  bool Droits(string j) { if (Moteur.Inscriptible(j)) return true; if (Programme.Admin()) { MessageBox.Show(this, T.S("Cannot write to this folder."), Text, MessageBoxButtons.OK, MessageBoxIcon.Warning); return false; }
    if (MessageBox.Show(this, T.S("Windows protects this folder. Setup will start again and ask for your permission."), Text, MessageBoxButtons.OKCancel, MessageBoxIcon.Information) == DialogResult.OK) try { Process.Start(new ProcessStartInfo(Application.ExecutablePath, "\"/dossier=" + j.TrimEnd('\\') + "\" /langue=" + T.Langue) { UseShellExecute = true, Verb = "runas" }); Close(); } catch (Win32Exception) { } return false; }
  void Poser() {
    string j = dossier.Text.Trim(), pq; if (!Droits(j)) return; bool force = false;
    try { if (!Moteur.ListesAccordees(j, out pq)) { Moteur.Dire("RPU scripts.lst : " + pq); if (MessageBox.Show(this, T.S("Your Restoration Project is not the expected version (2.4.34), and its script lists differ. The game may misbehave badly.\\n\\nInstall anyway?"), Text, MessageBoxButtons.YesNo, MessageBoxIcon.Warning, MessageBoxDefaultButton.Button2) != DialogResult.Yes) return; force = true; } } catch (IOException e) { MessageBox.Show(this, e.Message, Text); return; }
    bool h = hd.Checked; Faire(() => Moteur.Installer(j, force, h), () => { if (Hd.Souci != "") { hd.Checked = false; MessageBox.Show(this, Hd.Souci, Text, MessageBoxButtons.OK, MessageBoxIcon.Warning); } MessageBox.Show(this, T.S("It's installed.\\n\\nStart Fallout 2 as usual. Last Bolt is on the world map, south of the Den. Games already begun work too.\\n\\nTurn on subtitles in the game preferences: the mod's endings have no voice."), Text, MessageBoxButtons.OK, MessageBoxIcon.Information); });
  }
  void Rpu() {
    string j = dossier.Text.Trim(); if (MessageBox.Show(this, T.S("The Restoration Project (RPU 2.4.34) is made by BGforge. Setup will download 980 MB from its official page:\\n\\n{0}\\n\\nPlease note: it requires a new game. Saved games made without it will no longer work.\\n\\nDownload and start its installer?", Moteur.RpuPage), Text, MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
    Faire(() => { string e = Moteur.TelechargerRpu(Moteur.RpuUrl, Moteur.RpuSha, () => stop); Moteur.LancerRpu(e, j); }, () => { if (Moteur.RpuPresent(j)) Moteur.Dire(T.S("The Restoration Project is installed. You can now install the mod.")); else Moteur.Dire(T.S("The Restoration Project is not in this folder. Its installer was cancelled, or another folder was picked.")); });
  }
  void Oter() {
    string j = dossier.Text.Trim(); if (MessageBox.Show(this, T.S("Remove the mod? It will be kept in _anciens_mods.\\n\\nAfterwards, load a game saved before you entered a town of the mod."), Text, MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes || !Droits(j)) return; Faire(() => Moteur.Enlever(j), () => { vu = null; Voir(); }); }
}

static class Programme {
  static string journal = Path.Combine(Path.GetTempPath(), "dernier_boulon_installation.log");
  public static void Noter(string m) { try { File.AppendAllText(journal, DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss ") + m + "\r\n", Encoding.UTF8); } catch { } }
  public static bool Admin() { return new WindowsPrincipal(WindowsIdentity.GetCurrent()).IsInRole(WindowsBuiltInRole.Administrator); }
  // Sans fenetre : /silencieux "/dossier=C:\...\Fallout 2" [/enlever] [/force] [/hd2d | /sans-hd2d] [/langue=de] [/journal=fichier]. Code de retour : 0 fait, 1 refus, 2 erreur.
  [STAThread] static int Main(string[] a) {
    string jeu = null; bool muet = false, oter = false, force = false; bool? hd = null;
    foreach (string z in a) { if (z.StartsWith("/dossier=")) jeu = z.Substring(9).Trim('"'); else if (z.StartsWith("/journal=")) journal = z.Substring(9).Trim('"'); else if (z.StartsWith("/langue=")) T.Langue = T.Connue(z.Substring(8)); else if (z == "/silencieux") muet = true; else if (z == "/enlever") oter = true; else if (z == "/force") force = true; else if (z == "/hd2d") hd = true; else if (z == "/sans-hd2d") hd = false; }
    if (muet) { Moteur.Dire = Noter; try { if (jeu == null) jeu = Moteur.Chercher(); if (oter) Moteur.Enlever(jeu); else Moteur.Installer(jeu, force, hd); return 0; } catch (Refus r) { Noter(r.Message); return 1; } catch (Exception e) { Noter(e.ToString()); return 2; } }
    Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false); Application.Run(new Fenetre(jeu ?? Moteur.Chercher())); return 0;
  }
}
