using System;using System.Globalization;
public static class DateInput{public static bool TryDay(string s,out DateOnly d)=>DateOnly.TryParseExact(s,"yyyy-MM-dd",CultureInfo.InvariantCulture,DateTimeStyles.None,out d);}
