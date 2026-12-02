using System.Linq;
using System;using System.Globalization;
public static class DateInput{public static bool TryDay(string s,out DateOnly d)=>DateOnly.TryParseExact(s,"yyyy-MM-dd",CultureInfo.InvariantCulture,DateTimeStyles.None,out d);}

public record ExtraRow3(string Title, int Quantity);
public static class ExtraReport3 {
    public static System.Collections.Generic.List<ExtraRow3> Valid(
        System.Collections.Generic.IEnumerable<ExtraRow3> rows) =>
        rows.Where(row => !string.IsNullOrWhiteSpace(row.Title) && row.Quantity >= 0).ToList();
}
