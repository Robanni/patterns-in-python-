from abc import ABC, abstractmethod


class HotBeverage(ABC):
    @abstractmethod
    def prepare(self): ...


class ColdBeverage(ABC):
    @abstractmethod
    def prepare(self): ...


class Espresso(HotBeverage):
    def prepare(self):
        return "Preparing Espresso"


class Cappuccino(ColdBeverage):
    def prepare(self):
        return "Preparing Cappuccino"


class Tea(HotBeverage):
    def prepare(self):
        return "Preparing Tea"


class MilkTea(ColdBeverage):
    def prepare(self):
        return "Preparing Milk Tea"


class CoffeeShopFactory(ABC):
    @abstractmethod
    def create_hot_beverage(self) -> HotBeverage: ...
    @abstractmethod
    def create_cold_beverage(self) -> ColdBeverage: ...


class ItalianCoffeeShopFactory(CoffeeShopFactory):
    def create_cold_beverage(self) -> ColdBeverage:
        return Cappuccino()

    def create_hot_beverage(self) -> HotBeverage:
        return Espresso()


class EnglishCoffeeShopFactory(CoffeeShopFactory):
    def create_cold_beverage(self) -> ColdBeverage:
        return MilkTea()

    def create_hot_beverage(self) -> HotBeverage:
        return Tea()
