package main
func CountEven(v []int)int{n:=0;for _,x:=range v{if x%2==0{n++}};return n}

type ExtraRow1 struct { Title string; Quantity int }
func ExtraValid1(rows []ExtraRow1) []ExtraRow1 {
    accepted := make([]ExtraRow1, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
