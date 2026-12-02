import java.util.*;
class UniqueWords { static Set<String> normalized(String s){Set<String> out=new HashSet<>();for(String w:s.toLowerCase().split("\\W+"))if(!w.isBlank())out.add(w);return out;} }
