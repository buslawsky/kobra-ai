package main
import("errors";"strconv";"strings")
func ParsePositive(s string)(int,error){n,e:=strconv.Atoi(strings.TrimSpace(s));if e!=nil{return 0,e};if n<=0{return 0,errors.New("must be positive")};return n,nil}
