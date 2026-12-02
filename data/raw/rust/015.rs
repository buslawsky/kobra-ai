use std::{io, path::Path};
pub fn load_notes(path: &Path) -> io::Result<String> { std::fs::read_to_string(path) }

#[derive(Clone)]
pub struct ExtraRow5 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_5(rows: &[ExtraRow5]) -> Vec<ExtraRow5> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
