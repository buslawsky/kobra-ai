using System.Collections.Generic;
public static class Defaults{public static string Get(Dictionary<string,string> m,string k,string d)=>m.TryGetValue(k,out var v)&&!string.IsNullOrWhiteSpace(v)?v.Trim():d;}
