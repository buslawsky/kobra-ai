import java.nio.file.*;import java.io.*;
class LineReader { static List<String> read(Path p)throws IOException{return Files.readAllLines(p);} }
