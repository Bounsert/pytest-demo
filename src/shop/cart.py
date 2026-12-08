class Cart:
    def __init__(self):
        self.items = {}

    def add_item(self, name: str, price: float, quantity: int = 1):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        if quantity <= 0:
            raise ValueError("Кількість має бути додатною")
        if name in self.items:
            old_price, old_qty = self.items[name]
            self.items[name] = (old_price, old_qty + quantity)
        else:
            self.items[name] = (price, quantity)

    def remove_item(self, name: str):
        if name not in self.items:
            raise KeyError(f"Товару '{name}' немає в кошику")
        del self.items[name]

    def total(self) -> float:
        return round(sum(p * q for p, q in self.items.values()), 2)

    def apply_discount(self, percent: float) -> float:
        if not 0 <= percent <= 100:
            raise ValueError("Знижка має бути від 0 до 100")
        return round(self.total() * (1 - percent / 100), 2)

    def count(self) -> int:
        return sum(q for _, q in self.items.values())
