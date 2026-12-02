#[derive(Default)]
pub struct Inventory { stock: std::collections::HashMap<String, u32> }
impl Inventory {
    pub fn add(&mut self, sku: &str, quantity: u32) -> Result<(), &'static str> {
        if sku.trim().is_empty() || quantity == 0 { return Err("SKU and quantity required"); }
        *self.stock.entry(sku.into()).or_default() += quantity;
        Ok(())
    }
}
