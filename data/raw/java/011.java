import java.util.*;
public class EvenNumbers { public static List<Integer> select(int[] a){List<Integer> r=new ArrayList<>();for(int n:a)if(n%2==0)r.add(n);return r;} }

class ExtraReport1 {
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
