using System;
public static class Percentage{public static decimal Of(decimal p,decimal w){if(w==0)throw new DivideByZeroException();return p/w*100m;}}
