using System.Linq;
using System;
public sealed class Basket{public decimal Total{get;private set;}public void Add(decimal price,int count){if(price<0||count<=0)throw new ArgumentOutOfRangeException();Total+=price*count;}}

public record ExtraRow2(string Title, int Quantity);
public static class ExtraReport2 {
    public static System.Collections.Generic.List<ExtraRow2> Valid(
        System.Collections.Generic.IEnumerable<ExtraRow2> rows) =>
        rows.Where(row => !string.IsNullOrWhiteSpace(row.Title) && row.Quantity >= 0).ToList();
}
