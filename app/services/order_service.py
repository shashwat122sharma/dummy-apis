import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "orders.json"


def load_orders():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_orders(orders):
    with open(DATA_FILE, "w") as f:
        json.dump(orders, f, indent=4)


def get_all_orders():
    return load_orders()


def create_order(order):
    orders = load_orders()

    new_order = {
        "id": max((o["id"] for o in orders), default=0) + 1,
        "user_id": order.user_id,
        "product_id": order.product_id
    }

    orders.append(new_order)
    save_orders(orders)

    return new_order