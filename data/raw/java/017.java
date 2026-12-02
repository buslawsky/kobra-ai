import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
record Task(int id,String title,int priority,boolean done){}
class TaskPlanner{
 private final List<Task> tasks=new ArrayList<>(); private int nextId=1;
 public Task add(String title,int priority){String clean=title.strip();if(clean.isEmpty())throw new IllegalArgumentException("title required");if(priority<1||priority>3)throw new IllegalArgumentException("priority 1..3");Task task=new Task(nextId++,clean,priority,false);tasks.add(task);return task;}
 public boolean complete(int id){for(int i=0;i<tasks.size();i++){Task t=tasks.get(i);if(t.id()==id){tasks.set(i,new Task(id,t.title(),t.priority(),true));return true;}}return false;}
 public List<Task> openTasks(){return tasks.stream().filter(t->!t.done()).sorted(Comparator.comparingInt(Task::priority).reversed().thenComparing(Task::title)).toList();}
 public static void main(String[] args){TaskPlanner board=new TaskPlanner();board.add("Prepare workshop",3);board.add("Print handouts",1);board.openTasks().forEach(System.out::println);}
}
