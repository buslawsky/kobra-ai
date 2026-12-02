use std::{io, path::Path};
pub fn load_notes(path: &Path) -> io::Result<String> { std::fs::read_to_string(path) }
