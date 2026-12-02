package main
import("encoding/json";"log";"net/http";"strconv";"strings")
type Product struct{ID int;Name string;Category string;Price float64}
var catalog=[]Product{{ID:101,Name:"Grid notebook",Category:"stationery",Price:6.5},{ID:102,Name:"Desk lamp",Category:"home",Price:34}}
func products(w http.ResponseWriter,r *http.Request){term:=strings.ToLower(strings.TrimSpace(r.URL.Query().Get("q")));max:=1000.0
 if raw:=r.URL.Query().Get("max_price");raw!=""{value,err:=strconv.ParseFloat(raw,64);if err!=nil||value<0{http.Error(w,"invalid max_price",400);return};max=value}
 matches:=make([]Product,0);for _,item:=range catalog{if strings.Contains(strings.ToLower(item.Name),term)&&item.Price<=max{matches=append(matches,item)}}
 w.Header().Set("Content-Type","application/json");if err:=json.NewEncoder(w).Encode(map[string]any{"items":matches});err!=nil{log.Printf("encode response: %v",err)}
}
func main(){http.HandleFunc("/api/products",products);log.Fatal(http.ListenAndServe("127.0.0.1:8080",nil))}
