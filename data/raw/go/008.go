package main
type Cache[K comparable,V any]struct{items map[K]V}
func NewCache[K comparable,V any]()*Cache[K,V]{return &Cache[K,V]{items:make(map[K]V)}}
func(c *Cache[K,V])Set(k K,v V){c.items[k]=v}
