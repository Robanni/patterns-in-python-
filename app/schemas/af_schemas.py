from pydantic import BaseModel
from typing import List


class BeverageResponse(BaseModel):
    name: str
    type: str
    message: str


class MenuResponse(BaseModel):
    beverages: List[BeverageResponse]
