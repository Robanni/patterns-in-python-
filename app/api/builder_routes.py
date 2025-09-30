from fastapi import APIRouter
from pydantic import BaseModel

from app.core.storage import add_order, get_orders

from app.core.beverage.builder_beverages import (
    Beverage,
    CoffeeBuilder,
    TeaBuilder,
)

router = APIRouter(prefix="/api/builder")


class CoffeeOrderRequest(BaseModel):
    name: str = "Coffee"
    shots: int = 1
    milk: str = "regular"
    syrups: list[str] = []
    foam: bool = False


class TeaOrderRequest(BaseModel):
    name: str = "Tea"
    tea_type: str = "black"
    lemon: bool = False
    sugar: bool = False


@router.post("/order/{drink_type}")
def create_custom_order(drink_type: str, order: dict):
    if drink_type == "coffee":
        req = CoffeeOrderRequest(**order)
        builder = (
            CoffeeBuilder().set_shots(req.shots).set_milk(req.milk).set_foam(req.foam)
        )
        for s in req.syrups:
            builder.add_syrup(s)
        beverage: Beverage = builder.build()

    elif drink_type == "tea":
        req = TeaOrderRequest(**order)
        builder = (
            TeaBuilder()
            .set_type(req.tea_type)
            .add_lemon(req.lemon)
            .add_sugar(req.sugar)
        )
        beverage: Beverage = builder.build()

    else:
        return {"error": f"Unknown drink type: {drink_type}"}

    result = beverage.prepare()
    add_order(result)
    return {"status": "ok", "message": result}


@router.get("/orders")
def list_orders():
    return {"orders": get_orders()}
