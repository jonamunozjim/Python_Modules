#!/usr/bin/env python3
class Plant():
    def __init__(self, name: str, height: float = 0.0, days: int = 0) -> None:
        self._name = name
        self._height = height
        self._days = days

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self) -> None:
        self._height += 2.1

    def set_age(self, days: int = 0) -> None:
        if days < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days

    def age(self) -> None:
        self._days = self._days + 1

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
        is_bloom: bool = False,
    ) -> None:
        super().__init__(name, height, days)
        self.is_bloom = False
        self.color = color

    def bloom(self) -> None:
        if not self.is_bloom:
            print("[asking the rose to bloom]")
            self.is_bloom = True
            print(f"{self._name} is blooming beautifully!\n")

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_bloom:
            print(f" {self._name} is blooming beautifully!\n")
        else:
            print(f" {self._name} has not bloomed yet")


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

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree {self._name} now produces a shade of ", end="")
        print(f"{self._height:.1f}cm long and", end="")
        print(f"{self.trunk_diameter:.1f}cm wide.\n")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        harvest_season: str,
        height: float = 0.0,
        days: int = 0,
        nutritional_value: int = 0
    ) -> None:
        super().__init__(name, height, days)
        self.nutritional_value = nutritional_value
        self.harvest_season = harvest_season

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def grow(self) -> None:
        super().grow()

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    plant1 = Flower("Rose", "Red", 15, 10, False)
    plant2 = Tree("Oak", 200, 365, 5)
    plant3 = Vegetable("Tomato", "April", 5, 10, 0)
    print("=== Garden Plant Types ===")
    print("=== Flower")
    plant1.show()
    plant1.bloom()
    plant1.show()
    print("=== Tree")
    plant2.show()
    plant2.produce_shade()
    print("=== Vegetable")
    plant3.show()
    print(f"[make {plant3._name.casefold()} grow and age for 20 days]")
    for i in range(20):
        plant3.age()
        plant3.grow()
    plant3.show()
