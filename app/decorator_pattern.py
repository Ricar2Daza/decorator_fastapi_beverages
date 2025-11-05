from abc import ABC, abstractmethod

# === Componente base ===
class Beverage(ABC):
    @abstractmethod
    def get_cost(self) -> int:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass

# === Componente concreto ===
class Coffee(Beverage):
    def get_cost(self) -> int:
        return 2000

    def get_description(self) -> str:
        return "Café"

class Tea(Beverage):
    def get_cost(self) -> int:
        return 1500

    def get_description(self) -> str:
        return "Té"

# === Decorador base ===
class BaseDecorator(Beverage):
    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    def get_cost(self) -> int:
        return self._beverage.get_cost()

    def get_description(self) -> str:
        return self._beverage.get_description()

# === Decoradores concretos ===
class MilkDecorator(BaseDecorator):
    def get_cost(self) -> int:
        return super().get_cost() + 500

    def get_description(self) -> str:
        return super().get_description() + " + leche"

class ChocolateDecorator(BaseDecorator):
    def get_cost(self) -> int:
        return super().get_cost() + 700

    def get_description(self) -> str:
        return super().get_description() + " + chocolate"

class CinnamonDecorator(BaseDecorator):
    def get_cost(self) -> int:
        return super().get_cost() + 300

    def get_description(self) -> str:
        return super().get_description() + " + canela"
