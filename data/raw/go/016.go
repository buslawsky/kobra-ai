package main
func Unique(v []string)[]string{seen:=map[string]bool{};r:=[]string{};for _,x:=range v{if !seen[x]{seen[x]=true;r=append(r,x)}};return r}

type ExtraRow6 struct { Title string; Quantity int }
func ExtraValid6(rows []ExtraRow6) []ExtraRow6 {
    accepted := make([]ExtraRow6, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
