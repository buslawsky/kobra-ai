import java.util.*;
public class InventoryCounter { public static Map<String,Integer> count(String[] xs){Map<String,Integer> m=new HashMap<>();for(String x:xs)m.merge(x,1,Integer::sum);return m;} }

class ExtraReport2 {
    static int validCount(java.util.List<java.util.Map<String, Object>> rows) {
        int accepted = 0;
        for (var row : rows) {
            Object title = row.get("title"), quantity = row.get("quantity");
            if (title instanceof String text && !text.isBlank()
                    && quantity instanceof Integer count && count >= 0) accepted++;
        }
        return accepted;
    }
}
