using System.IO;
public static class LocalText{public static string ReadRequired(string p){if(!File.Exists(p))throw new FileNotFoundException("Missing input",p);return File.ReadAllText(p);}}
