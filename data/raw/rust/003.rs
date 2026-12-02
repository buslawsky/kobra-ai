use std::collections::HashMap;
pub fn frequencies(words: &[&str]) -> HashMap<String, usize> {
    let mut counts = HashMap::new();
    for word in words { *counts.entry(word.to_lowercase()).or_insert(0) += 1; }
    counts
}
