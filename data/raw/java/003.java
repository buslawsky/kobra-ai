import java.time.*;
public class DatePlanner { public static long days(LocalDate a,LocalDate b){if(a==null||b==null)throw new IllegalArgumentException("dates required");return java.time.temporal.ChronoUnit.DAYS.between(a,b);} }
