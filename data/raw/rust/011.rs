pub fn count_even(v: &[i32]) -> usize { v.iter().filter(|n| **n % 2 == 0).count() }
#[cfg(test)]
mod tests { use super::*; #[test] fn counts() { assert_eq!(count_even(&[1,2,4]), 2); } }

#[derive(Clone)]
pub struct ExtraRow1 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_1(rows: &[ExtraRow1]) -> Vec<ExtraRow1> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
