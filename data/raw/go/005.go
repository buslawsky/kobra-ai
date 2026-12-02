package main
import("encoding/json";"os")
func LoadSettings(path string,target any)error{f,e:=os.Open(path);if e!=nil{return e};defer f.Close();return json.NewDecoder(f).Decode(target)}
