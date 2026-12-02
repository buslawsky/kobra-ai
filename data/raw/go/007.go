package main
import "time"
func DaysUntil(a,b time.Time)int{return int(b.Sub(a).Hours()/24)}
