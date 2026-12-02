package main
import("errors";"strconv";"strings")
func ParsePositive(s string)(int,error){n,e:=strconv.Atoi(strings.TrimSpace(s));if e!=nil{return 0,e};if n<=0{return 0,errors.New("must be positive")};return n,nil}

type ExtraRow3 struct { Title string; Quantity int }
func ExtraValid3(rows []ExtraRow3) []ExtraRow3 {
    accepted := make([]ExtraRow3, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
