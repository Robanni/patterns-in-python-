from fastapi import APIRouter, HTTPException

from app.core.beverage.af_beverages import (
    CoffeeShopFactory,
    EnglishCoffeeShopFactory,
    ItalianCoffeeShopFactory,
)
from app.schemas.af_schemas import BeverageResponse, MenuResponse


router = APIRouter(prefix="/api")


factories = {
    "italian": ItalianCoffeeShopFactory(),
    "english": EnglishCoffeeShopFactory(),
}


@router.get("/menu/{shop_type}")
def get_menu(shop_type: str):
    if shop_type not in factories:
        return HTTPException(status_code=400, detail="Unknown coffee shop type")

    factory: CoffeeShopFactory = factories[shop_type]

    hot = factory.create_hot_beverage()
    cold = factory.create_cold_beverage()

    beverages = [
        BeverageResponse(
            name=hot.__class__.__name__, type="hot", message=hot.prepare()
        ),
        BeverageResponse(
            name=cold.__class__.__name__, type="cold", message=cold.prepare()
        ),
    ]

    return MenuResponse(beverages=beverages)
