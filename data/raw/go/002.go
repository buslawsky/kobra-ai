package main
import "strings"
func Slug(s string)string{return strings.Join(strings.Fields(strings.ToLower(strings.TrimSpace(s))),"-")}
