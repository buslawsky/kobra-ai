package main
import "strings"
func Missing(fields map[string]string,names ...string)[]string{var r []string;for _,n:=range names{if strings.TrimSpace(fields[n])==""{r=append(r,n)}};return r}
