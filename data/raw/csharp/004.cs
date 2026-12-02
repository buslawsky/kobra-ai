using System.Collections.Generic;
public static class NameGroups{public static Dictionary<char,List<string>> Group(IEnumerable<string> xs){var m=new Dictionary<char,List<string>>();foreach(var n in xs){var s=n.Trim();if(s.Length==0)continue;char k=char.ToUpperInvariant(s[0]);if(!m.ContainsKey(k))m[k]=new();m[k].Add(s);}return m;}}
