use std::{env,fs,process};
fn count_words(text:&str)->usize{text.split_whitespace().count()}
fn nonempty_lines(text:&str)->usize{text.lines().filter(|line|!line.trim().is_empty()).count()}
fn run()->Result<(),String>{
 let path=env::args().nth(1).ok_or("usage: text_report <file>")?;
 let content=fs::read_to_string(&path).map_err(|e|format!("cannot read {path}: {e}"))?;
 println!("File: {path}");println!("Lines: {}",content.lines().count());
 println!("Non-empty lines: {}",nonempty_lines(&content));println!("Words: {}",count_words(&content));Ok(())
}
fn main(){if let Err(message)=run(){eprintln!("{message}");process::exit(2);}}
