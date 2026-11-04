#!/usr/bin/env python3
class Plant():
    def __init__(self, name: str, height: float = 0.0, days: int = 0) -> None:
        self._name = name
        self._height = height
        self._days = days

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self) -> None:
        self._height = self._height + 0.8

    def set_age(self, days: int = 0) -> None:
        if days < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days

    def set_height(self, height: float = 0.0) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

class Flower(Plant):
    def __init__(self, name: str, height: float = 0.0, days: int = 0, color: str) -> None:
        super().__init__(name, height, days)
        self.color = color

class Tree(Plant):
    def __init__(self, trunk_diameter: float) -> None:
        self.trunk_diameter = trunk_diameter

class Vegetable(Plant):
    def __init__(self, harvest_season: str, nutritional_value: int)
        self.harvest_season = harvest_season

if __name__ == "__main__":
    plant1 = Plant("Rose", 15, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant1.show()
    print("")
    plant1.set_height(25)
    print(f"Height updated: {plant1.get_height()}cm")
    plant1.set_age(30)
    print(f"Age updated: {plant1.get_age()} days")
    print("")
    plant1.set_height(-5)
    plant1.set_age(-20)
    print("\nCurrent state: ", end="")
    plant1.show()
