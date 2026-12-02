pub fn running_total(values: &[i64]) -> Vec<i64> {
    let mut sum = 0;
    values.iter().map(|value| { sum += value; sum }).collect()
}
