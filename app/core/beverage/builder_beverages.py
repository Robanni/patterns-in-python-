from abc import ABC, abstractmethod
from typing import List


class Beverage(ABC):
    @abstractmethod
    def prepare(self) -> str: ...


class Coffee(Beverage):
    def __init__(self, shots: int, milk: str, syrups: List[str], foam: bool):
        self.shots = shots
        self.milk = milk
        self.syrups = syrups
        self.foam = foam

    def prepare(self) -> str:
        parts = [f"{self.shots} shots", f"{self.milk} milk"]
        if self.syrups:
            parts.append("syrups: " + ", ".join(self.syrups))
        if self.foam:
            parts.append("with foam")
        return f"☕ Preparing Coffee ({', '.join(parts)})"


class Tea(Beverage):
    def __init__(self, tea_type: str, lemon: bool, sugar: bool):
        self.tea_type = tea_type
        self.lemon = lemon
        self.sugar = sugar

    def prepare(self) -> str:
        parts = [self.tea_type]
        if self.lemon:
            parts.append("with lemon")
        if self.sugar:
            parts.append("with sugar")
        return f"🍵 Preparing Tea ({', '.join(parts)})"


class CoffeeBuilder:
    def __init__(self):
        self.shots = 1
        self.milk = "regular"
        self.syrups = []
        self.foam = False

    def set_shots(self, shots: int):
        self.shots = shots
        return self

    def set_milk(self, milk: str):
        self.milk = milk
        return self

    def add_syrup(self, syrup: str):
        self.syrups.append(syrup)
        return self

    def set_foam(self, foam: bool = True):
        self.foam = foam
        return self

    def build(self) -> Beverage:
        return Coffee(self.shots, self.milk, self.syrups, self.foam)


class TeaBuilder:
    def __init__(self):
        self.tea_type = "black"
        self.lemon = False
        self.sugar = False

    def set_type(self, tea_type: str):
        self.tea_type = tea_type
        return self

    def add_lemon(self, lemon: bool = True):
        self.lemon = lemon
        return self

    def add_sugar(self, sugar: bool = True):
        self.sugar = sugar
        return self

    def build(self) -> Beverage:
        return Tea(self.tea_type, self.lemon, self.sugar)
