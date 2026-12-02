use std::collections::HashMap;
pub fn frequencies(words: &[&str]) -> HashMap<String, usize> {
    let mut counts = HashMap::new();
    for word in words { *counts.entry(word.to_lowercase()).or_insert(0) += 1; }
    counts
}

#[derive(Clone)]
pub struct ExtraRow3 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_3(rows: &[ExtraRow3]) -> Vec<ExtraRow3> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
