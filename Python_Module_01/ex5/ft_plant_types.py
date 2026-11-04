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
    def __init__(
        self, 
        name: str, 
        color: str, 
        height: float = 0.0, 
        days: int = 0,
        bloom: bool = 0,
        ) -> None:
        super().__init__(name, height, days)
        self.color = color

    def bloom(self):
        print("Rose is blooming beautifully!\n")
    
    def show(self):
        print("=== Flower")
        super().show(self)
        print(f"Color: {self.color}")
    
class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        days: int = 0,
        trunk_diameter: float = 0.0,
        ) -> None:
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter

    def shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of", end="")
        print(f"{self.height}cm long and {self.trunk_diameter}cm wide\n")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

class Vegetable(Plant):
    def __init__(
        self, 
        name: str, 
        harvest_season: str, 
        height: float = 0.0, 
        days: int = 0,
        nutritional_value: int = 0
        ) -> None:
        super().__init(name, height, days)
        self.nutritional_value = nutritional_value
        self.harvest_season = harvest_season
        def show(self) -> None:
            super().show()
            nutritional_value += 1


    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

if __name__ == "__main__":
    plant1 = Plant("Rose", 15, 10)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant1.show()