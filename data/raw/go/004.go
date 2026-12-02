package main
import "sort"
type Task struct{Title string;Priority int}
func ByPriority(v []Task)[]Task{r:=append([]Task(nil),v...);sort.SliceStable(r,func(i,j int)bool{return r[i].Priority>r[j].Priority});return r}
