from decimal import Decimal
from uuid import UUID

from domain.models import Order, OrderItem
from domain.repository_interface import OrderRepository


class CreateOrderUseCase:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(
        self,
        customer_id: UUID,
        items: list[dict],
    ) -> Order:

        order_items = []

        for item in items:
            order_item = OrderItem(
                product_id=item["product_id"],
                quantity=item["quantity"],
                price=Decimal(str(item["price"])),
            )

            order_items.append(order_item)

        order = Order(
            customer_id=customer_id,
            items=order_items,
        )

        return self.repository.save(order)
