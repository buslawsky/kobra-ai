import java.util.*;
public class InventoryCounter { public static Map<String,Integer> count(String[] xs){Map<String,Integer> m=new HashMap<>();for(String x:xs)m.merge(x,1,Integer::sum);return m;} }
