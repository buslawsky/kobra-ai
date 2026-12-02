#[derive(Debug)]
pub struct Book { pub title: String, pub year: u16 }
pub fn newer(books: &[Book], year: u16) -> Vec<&Book> { books.iter().filter(|b| b.year > year).collect() }
