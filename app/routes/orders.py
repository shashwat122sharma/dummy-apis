from fastapi import APIRouter, HTTPException
from app.models.order import OrderCreate
from app.services.order_service import get_all_orders, create_order
from app.services.user_service import get_user

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/")
def read_orders():
    return get_all_orders()


@router.post("/", status_code=201)
def add_order(order: OrderCreate):
    if get_user(order.user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return create_order(order)