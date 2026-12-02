pub fn count_even(v: &[i32]) -> usize { v.iter().filter(|n| **n % 2 == 0).count() }
#[cfg(test)]
mod tests { use super::*; #[test] fn counts() { assert_eq!(count_even(&[1,2,4]), 2); } }
