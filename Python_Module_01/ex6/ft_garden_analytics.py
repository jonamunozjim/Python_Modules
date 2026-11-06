#!/usr/bin/env python3
class Plant():
    def __init__(
        self,
        name: str = "Unknown",
        height: float = 0.0,
        days: int = 0
    ) -> None:
        self._name = name
        self._height = height
        self._days = days
        self._stats = self.Stats()

    class Stats():
        def __init__(self) -> None:
            self._grow_stats = 0
            self._age_stats = 0
            self._show_stats = 0
            self._produce_shade_stats = 0
            self._is_tree = False

    def show_stats(self) -> None:
        print(f"Stats: {self._stats._grow_stats} grow, ", end="")
        print(f"{self._stats._age_stats} age, ", end="")
        print(f"{self._stats._show_stats} show")
        if self._stats._is_tree:
            print(f" {self._stats._produce_shade_stats} shade")

    @staticmethod
    def is_older_than_a_year(days: int = 0) -> bool:
        return days > 365

    @classmethod
    def create_anonymous_plant(cls) -> "Plant":
        return cls("Unknown plant")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._days} days old")
        self._stats._show_stats += 1

    def grow(self, height_increase: float = 0.0) -> None:
        self._height += height_increase
        self._stats._grow_stats += 1

    def set_age(self, days: int = 0) -> None:
        if days < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days

    def age(self, days_increase: int = 0) -> None:
        self._days = self._days + days_increase
        self._stats._age_stats += 1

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
        name: str = "Unknown",
        color: str = "Unknown",
        height: float = 0.0,
        days: int = 0,
        is_bloom: bool = False,
    ) -> None:
        super().__init__(name, height, days)
        self.is_bloom = False
        self.color = color

    def bloom(self) -> None:
        self.is_bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_bloom:
            print(f" {self._name} is blooming beautifully!")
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
        self._stats._is_tree = True
        self._stats._produce_shade_stats = 0

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of ", end="")
        print(f"{self._height:.1f}cm long and", end="")
        print(f"{self.trunk_diameter:.1f}cm wide.")
        self._stats._produce_shade_stats += 1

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

    def age(self, days_increase: int = 0) -> None:
        super().age(days_increase)
        self.nutritional_value += 1

    def grow(self, height_increase: float = 0.0) -> None:
        super().grow(height_increase)

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(
        self,
        name: str = "Unknown",
        color: str = "Unknown",
        height: float = 0.0,
        days: int = 0,
        is_bloom: bool = False,
        seeds_n: int = 0
    ) -> None:
        super().__init__(name, color, height, days, is_bloom)
        self._seeds_n = seeds_n

    def show(self) -> None:
        super().show()
        if self.is_bloom:
            print(f"Seeds: {self._seeds_n}")
        else:
            print("Seeds: 0")

    def bloom(self) -> None:
        super().bloom()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}")
    print("Is 400 days more than a year? -> ", end="")
    print(f"{Plant.is_older_than_a_year(400)}")
    print("\n=== Flower")
    plant1 = Flower("Rose", "red", 15.0, 10)
    plant1.show()
    print(f"[statistics for {plant1._name}]")
    plant1.show_stats()
    print(f"[asking the {plant1._name.casefold()} to grow and bloom]")
    plant1.grow(8)
    plant1.bloom()
    plant1.show()
    print(f"[statistics for {plant1._name}]")
    plant1.show_stats()
    print("\n=== Tree")
    plant2 = Tree("Oak", 200.0, 365, 5.0)
    plant2.show()
    print(f"[statistics for {plant2._name}]")
    plant2.show_stats()
    print(f"[asking the {plant2._name.casefold()} to produce shade]")
    plant2.produce_shade()
    print(f"[statistics for {plant2._name}]")
    plant2.show_stats()
    print("\n=== Seed")
    plant3 = Seed("Sunflower", "yellow", 80.0, 45, False, 42)
    plant3.show()
    print("[make sunflower grow, age and bloom]")
    plant3.grow(30)
    plant3.age(20)
    plant3.bloom()
    plant3.show()
    plant3.show_stats()
    print("\n=== Anonymous")
    plant4 = Plant.create_anonymous_plant()
    plant4.show()
    print("[statistics for Unknown plant]")
    plant4.show_stats()
