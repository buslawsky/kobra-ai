package main
import "strings"
func Slug(s string)string{return strings.Join(strings.Fields(strings.ToLower(strings.TrimSpace(s))),"-")}

type ExtraRow2 struct { Title string; Quantity int }
func ExtraValid2(rows []ExtraRow2) []ExtraRow2 {
    accepted := make([]ExtraRow2, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
