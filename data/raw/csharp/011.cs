using System.Linq;
using System.Collections.Generic;
public static class NumberFilters{public static List<int> Positive(IEnumerable<int> xs){var r=new List<int>();foreach(var x in xs)if(x>0)r.Add(x);return r;}}

public record ExtraRow1(string Title, int Quantity);
public static class ExtraReport1 {
    public static System.Collections.Generic.List<ExtraRow1> Valid(
        System.Collections.Generic.IEnumerable<ExtraRow1> rows) =>
        rows.Where(row => !string.IsNullOrWhiteSpace(row.Title) && row.Quantity >= 0).ToList();
}
