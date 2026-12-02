import java.util.*;
class ConfigDefaults {static String valueOr(Map<String,String> m,String k,String d){String v=m.get(k);return v==null||v.isBlank()?d:v.trim();}}
