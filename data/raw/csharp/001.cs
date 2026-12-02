using System.Collections.Generic;
public static class NumberFilters{public static List<int> Positive(IEnumerable<int> xs){var r=new List<int>();foreach(var x in xs)if(x>0)r.Add(x);return r;}}
