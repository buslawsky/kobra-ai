import java.util.*;
record Task(String title,int priority) {}
class TaskOrder { static List<Task> sorted(List<Task> xs){return xs.stream().sorted(Comparator.comparingInt(Task::priority).reversed()).toList();} }
