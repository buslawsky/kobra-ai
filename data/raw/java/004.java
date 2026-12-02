import java.util.*;
public class SafeParser { public static Optional<Integer> positive(String s){try{int n=Integer.parseInt(s.trim());return n>0?Optional.of(n):Optional.empty();}catch(NumberFormatException e){return Optional.empty();}} }
