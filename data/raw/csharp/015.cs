using System.Linq;
using System.IO;
public static class LocalText{public static string ReadRequired(string p){if(!File.Exists(p))throw new FileNotFoundException("Missing input",p);return File.ReadAllText(p);}}

public record ExtraRow5(string Title, int Quantity);
public static class ExtraReport5 {
    public static System.Collections.Generic.List<ExtraRow5> Valid(
        System.Collections.Generic.IEnumerable<ExtraRow5> rows) =>
        rows.Where(row => !string.IsNullOrWhiteSpace(row.Title) && row.Quantity >= 0).ToList();
}
