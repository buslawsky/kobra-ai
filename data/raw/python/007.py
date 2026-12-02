class Inventory:
    def __init__(self): self.stock={}
    def add(self,sku,quantity=1):
        if not sku.strip() or quantity<=0: raise ValueError("Invalid stock change")
        self.stock[sku]=self.stock.get(sku,0)+quantity
    def available(self,sku): return self.stock.get(sku,0)
