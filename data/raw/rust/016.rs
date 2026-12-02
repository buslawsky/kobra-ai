pub fn running_total(values: &[i64]) -> Vec<i64> {
    let mut sum = 0;
    values.iter().map(|value| { sum += value; sum }).collect()
}

#[derive(Clone)]
pub struct ExtraRow6 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_6(rows: &[ExtraRow6]) -> Vec<ExtraRow6> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
