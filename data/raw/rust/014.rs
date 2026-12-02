pub fn parse_port(input: &str) -> Result<u16, String> {
    let port = input.trim().parse::<u16>().map_err(|_| "port must be a number".to_string())?;
    if port == 0 { return Err("port must be positive".into()); }
    Ok(port)
}

#[derive(Clone)]
pub struct ExtraRow4 {{ pub title: String, pub quantity: i32 }}
pub fn extra_valid_4(rows: &[ExtraRow4]) -> Vec<ExtraRow4> {{
    rows.iter().filter(|row| !row.title.trim().is_empty() && row.quantity >= 0)
        .cloned().collect()
}}
