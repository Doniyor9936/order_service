from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from infrastructure.database import SessionLocal
from infrastructure.sql_repository import SQLOrderRepository
from use_cases.create_order import CreateOrderUseCase


router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


class OrderItemRequest(BaseModel):
    product_id: UUID
    quantity: int = Field(gt=0)
    price: float = Field(ge=0)


class CreateOrderRequest(BaseModel):
    customer_id: UUID
    items: list[OrderItemRequest]


@router.post("/")
def create_order(
    request: CreateOrderRequest,
    db: Session = Depends(get_db),
):
    repository = SQLOrderRepository(db)

    use_case = CreateOrderUseCase(
        repository=repository,
    )

    order = use_case.execute(
        customer_id=request.customer_id,
        items=[
            {
                "product_id": item.product_id,
                "quantity": item.quantity,
                "price": item.price,
            }
            for item in request.items
        ],
    )

    return {
        "id": str(order.id),
        "customer_id": str(order.customer_id),
        "total_price": str(order.total_price),
    }
