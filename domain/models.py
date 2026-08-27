from dataclasses import dataclass, field
from decimal import Decimal
from uuid import UUID, uuid4


@dataclass
class OrderItem:
    product_id: UUID
    quantity: int
    price: Decimal

    def __post_init__(self):
        if self.quantity <= 0:
            raise ValueError("Quantity 0 dan katta bo'lishi kerak")

        if self.price < 0:
            raise ValueError("Price manfiy bo'lishi mumkin emas")

    @property
    def total_price(self) -> Decimal:
        return self.price * self.quantity


@dataclass
class Order:
    customer_id: UUID
    items: list[OrderItem]
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self):
        if not self.items:
            raise ValueError("Order kamida bitta itemga ega bo'lishi kerak")

    @property
    def total_price(self) -> Decimal:
        return sum(
            (item.total_price for item in self.items),
            Decimal("0")
        )
