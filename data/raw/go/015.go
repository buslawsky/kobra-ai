package main
import("encoding/json";"os")
func LoadSettings(path string,target any)error{f,e:=os.Open(path);if e!=nil{return e};defer f.Close();return json.NewDecoder(f).Decode(target)}

type ExtraRow5 struct { Title string; Quantity int }
func ExtraValid5(rows []ExtraRow5) []ExtraRow5 {
    accepted := make([]ExtraRow5, 0, len(rows))
    for _, row := range rows {
        if row.Title != "" && row.Quantity >= 0 {
            accepted = append(accepted, row)
        }
    }
    return accepted
}
