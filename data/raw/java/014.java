import java.util.*;
public class SafeParser { public static Optional<Integer> positive(String s){try{int n=Integer.parseInt(s.trim());return n>0?Optional.of(n):Optional.empty();}catch(NumberFormatException e){return Optional.empty();}} }

class ExtraReport4 {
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
