package main
import "sort"
type Task struct{Title string;Priority int}
func ByPriority(v []Task)[]Task{r:=append([]Task(nil),v...);sort.SliceStable(r,func(i,j int)bool{return r[i].Priority>r[j].Priority});return r}

type ExtraRow4 struct { Title string; Quantity int }
func ExtraValid4(rows []ExtraRow4) []ExtraRow4 {
    accepted := make([]ExtraRow4, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
