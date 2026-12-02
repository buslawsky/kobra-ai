using System.Linq;
using System.Collections.Generic;using System.Linq;
public record Reminder(string Title,bool Done);
public static class Queries{public static IEnumerable<Reminder> Open(IEnumerable<Reminder> xs)=>xs.Where(x=>!x.Done).OrderBy(x=>x.Title);}

public record ExtraRow6(string Title, int Quantity);
public static class ExtraReport6 {
    public static System.Collections.Generic.List<ExtraRow6> Valid(
        System.Collections.Generic.IEnumerable<ExtraRow6> rows) =>
        rows.Where(row => !string.IsNullOrWhiteSpace(row.Title) && row.Quantity >= 0).ToList();
}
