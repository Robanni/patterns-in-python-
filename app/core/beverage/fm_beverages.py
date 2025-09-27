from abc import ABC, abstractmethod


class Beverage(ABC):
    @abstractmethod
    def prepare(self): ...


class Espresso(Beverage):
    def prepare(self):
        return "Preparing Espresso"


class Cappuccino(Beverage):
    def prepare(self):
        return "Preparing Cappuccino"


class Tea(Beverage):
    def prepare(self):
        return "Preparing Tea"


class BeverageCreator(ABC):
    @abstractmethod
    def create_beverage(self) -> Beverage: ...


class EspressoCreator(BeverageCreator):
    def create_beverage(self) -> Beverage:
        return Espresso()


class CappuccinoCreator(BeverageCreator):
    def create_beverage(self) -> Beverage:
        return Cappuccino()


class TeaCreator(BeverageCreator):
    def create_beverage(self) -> Beverage:
        return Tea()
