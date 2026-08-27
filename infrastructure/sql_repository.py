from decimal import Decimal
from uuid import UUID

from sqlalchemy.orm import Session

from domain.models import Order, OrderItem
from domain.repository_interface import OrderRepository

from .db_models import OrderDB, OrderItemDB


class SQLOrderRepository(OrderRepository):

    def __init__(self, session: Session):
        self.session = session

    def save(self, order: Order) -> Order:

        db_order = OrderDB(
            id=str(order.id),
            customer_id=str(order.customer_id),
        )

        for item in order.items:
            db_item = OrderItemDB(
                product_id=str(item.product_id),
                quantity=item.quantity,
                price=float(item.price),
            )

            db_order.items.append(db_item)

        self.session.add(db_order)
        self.session.commit()

        return order

    def get_by_id(self, order_id: UUID) -> Order | None:

        db_order = (
            self.session.query(OrderDB)
            .filter(OrderDB.id == str(order_id))
            .first()
        )

        if not db_order:
            return None

        items = [
            OrderItem(
                product_id=UUID(item.product_id),
                quantity=item.quantity,
                price=Decimal(str(item.price)),
            )
            for item in db_order.items
        ]

        return Order(
            id=UUID(db_order.id),
            customer_id=UUID(db_order.customer_id),
            items=items,
        )
