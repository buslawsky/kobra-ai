import java.util.*;
class RecentItems<T>{private final int limit;private final Deque<T> items=new ArrayDeque<>();RecentItems(int n){if(n<1)throw new IllegalArgumentException();limit=n;}void add(T x){items.remove(x);items.addFirst(x);while(items.size()>limit)items.removeLast();}}

class ExtraReport6 {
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
