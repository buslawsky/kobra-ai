import java.time.*;
public class DatePlanner { public static long days(LocalDate a,LocalDate b){if(a==null||b==null)throw new IllegalArgumentException("dates required");return java.time.temporal.ChronoUnit.DAYS.between(a,b);} }

class ExtraReport3 {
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
