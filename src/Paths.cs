using System.IO;
/// Everything is found from the folder of the project: run the tool from there.
public static class Paths { public static string Full(string path)=>Path.GetFullPath(path); }
