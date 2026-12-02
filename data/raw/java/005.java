import java.util.*;
record Book(String title,int year) {}
class BookSearch { static List<Book> newer(List<Book> xs,int y){return xs.stream().filter(b->b.year()>y).toList();} }
