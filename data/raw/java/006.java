import java.util.*;
class RecentItems<T>{private final int limit;private final Deque<T> items=new ArrayDeque<>();RecentItems(int n){if(n<1)throw new IllegalArgumentException();limit=n;}void add(T x){items.remove(x);items.addFirst(x);while(items.size()>limit)items.removeLast();}}
