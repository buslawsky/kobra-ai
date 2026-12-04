"""A small inventory ledger with validation and low-stock reporting."""
from dataclasses import dataclass


@dataclass
class Item:
    sku: str
    name: str
    quantity: int
    reorder_at: int


class Inventory:
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add_item(self, item: Item) -> None:
        if not item.sku.strip() or not item.name.strip():
            raise ValueError("SKU and name are required")
        if item.quantity < 0 or item.reorder_at < 0:
            raise ValueError("quantities cannot be negative")
        if item.sku in self._items:
            raise ValueError(f"duplicate SKU: {item.sku}")
        self._items[item.sku] = item

    def receive(self, sku: str, amount: int) -> None:
        if amount <= 0:
            raise ValueError("received amount must be positive")
        self._find(sku).quantity += amount

    def sell(self, sku: str, amount: int) -> None:
        if amount <= 0:
            raise ValueError("sale amount must be positive")
        item = self._find(sku)
        if amount > item.quantity:
            raise ValueError("not enough stock")
        item.quantity -= amount

    def low_stock(self) -> list[Item]:
        return sorted(
            (item for item in self._items.values() if item.quantity <= item.reorder_at),
            key=lambda item: item.quantity,
        )

    def _find(self, sku: str) -> Item:
        try:
            return self._items[sku]
        except KeyError as exc:
            raise ValueError(f"unknown SKU: {sku}") from exc


def main() -> None:
    stock = Inventory()
    stock.add_item(Item("PEN-04", "Blue pen", 12, 5))
    stock.add_item(Item("PAD-02", "Grid notebook", 4, 6))
    stock.sell("PEN-04", 3)
    for item in stock.low_stock():
        print(f"Restock {item.sku}: {item.quantity} left")


if __name__ == "__main__":
    main()
