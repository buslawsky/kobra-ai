import java.util.*;
record Book(String title,int year) {}
class BookSearch { static List<Book> newer(List<Book> xs,int y){return xs.stream().filter(b->b.year()>y).toList();} }

class ExtraReport5 {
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
