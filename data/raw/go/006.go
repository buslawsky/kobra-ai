package main
func Unique(v []string)[]string{seen:=map[string]bool{};r:=[]string{};for _,x:=range v{if !seen[x]{seen[x]=true;r=append(r,x)}};return r}
