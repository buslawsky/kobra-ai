using System.Collections.Generic;
public sealed class RecentQueue<T>{private readonly int limit;private readonly Queue<T> q=new();public RecentQueue(int n){if(n<1)throw new System.ArgumentOutOfRangeException();limit=n;}public void Add(T x){q.Enqueue(x);while(q.Count>limit)q.Dequeue();}}
