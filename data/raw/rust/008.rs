pub fn median(values: &mut [i32]) -> Option<f64> {
    if values.is_empty() { return None; }
    values.sort_unstable();
    let mid = values.len() / 2;
    Some(if values.len() % 2 == 0 { (values[mid-1] as f64 + values[mid] as f64) / 2.0 } else { values[mid] as f64 })
}
