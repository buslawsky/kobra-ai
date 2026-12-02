#[derive(Debug)]
pub struct Book { pub title: String, pub year: u16 }
pub fn newer(books: &[Book], year: u16) -> Vec<&Book> { books.iter().filter(|b| b.year > year).collect() }

#[derive(Clone)]
pub struct ExtraRow2 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_2(rows: &[ExtraRow2]) -> Vec<ExtraRow2> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
