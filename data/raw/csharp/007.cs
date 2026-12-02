using System;
public static class Slug{public static string FromTitle(string s)=>string.Join("-",s.Trim().ToLowerInvariant().Split(" ",StringSplitOptions.RemoveEmptyEntries));}
