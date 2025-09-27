from fastapi import APIRouter

from app.core.beverage.fm_beverages import (
    Beverage,
    BeverageCreator,
    CappuccinoCreator,
    EspressoCreator,
    TeaCreator,
)
from app.core.storage import add_order, get_orders

router = APIRouter(prefix="/api")


creators: dict[str, BeverageCreator] = {
    "espresso": EspressoCreator(),
    "cappuccino": CappuccinoCreator(),
    "tea": TeaCreator(),
}


@router.post("/order/{drink_name}")
def create_order(drink_name: str):
    if drink_name not in creators:
        return {"error": "Unknown drink"}
    beverage: Beverage = creators[drink_name].create_beverage()
    result = beverage.prepare()
    add_order(result)
    return {"status": "ok", "message": result}


@router.get("/orders")
def list_orders():
    return {"orders": get_orders()}


@router.get("/ping")
async def ping():
    return {"message": "Coffee Shop is alive!"}
