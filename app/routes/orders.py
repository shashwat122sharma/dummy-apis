from fastapi import APIRouter

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.get("/")
def get_orders():
    return [
        {
            "id": 1,
            "user_id": 1,
            "product_id": 1
        }
    ]