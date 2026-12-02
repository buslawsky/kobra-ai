pub fn parse_port(input: &str) -> Result<u16, String> {
    let port = input.trim().parse::<u16>().map_err(|_| "port must be a number".to_string())?;
    if port == 0 { return Err("port must be positive".into()); }
    Ok(port)
}
