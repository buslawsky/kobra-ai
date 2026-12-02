using System;
using System.Collections.Generic;
using System.Linq;
public record TaskItem(int Id,string Title,int Priority,bool Done);
public sealed class TaskPlanner{
 private readonly List<TaskItem> tasks=new();private int nextId=1;
 public TaskItem Add(string title,int priority){var clean=title.Trim();if(clean.Length==0)throw new ArgumentException("title required");if(priority is <1 or >3)throw new ArgumentOutOfRangeException(nameof(priority));var item=new TaskItem(nextId++,clean,priority,false);tasks.Add(item);return item;}
 public bool Complete(int id){var index=tasks.FindIndex(t=>t.Id==id);if(index<0)return false;tasks[index]=tasks[index] with{Done=true};return true;}
 public IEnumerable<TaskItem> Open()=>tasks.Where(t=>!t.Done).OrderByDescending(t=>t.Priority).ThenBy(t=>t.Title);
 public static void Main(){var board=new TaskPlanner();board.Add("Prepare workshop",3);board.Add("Print handouts",1);foreach(var task in board.Open())Console.WriteLine(task.Title);}
}
