using System.Collections.Generic;using System.Linq;
public record Reminder(string Title,bool Done);
public static class Queries{public static IEnumerable<Reminder> Open(IEnumerable<Reminder> xs)=>xs.Where(x=>!x.Done).OrderBy(x=>x.Title);}
