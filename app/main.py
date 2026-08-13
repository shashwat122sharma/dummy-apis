from fastapi import FastAPI
from app.routes import users, products, orders

app = FastAPI(title="Dummy APIs")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)