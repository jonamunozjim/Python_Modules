#!/usr/bin/env python3
class Plant():
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self) -> None:
        self.height = self.height + 0.8

    def age(self) -> None:
        self.days = self.days + 1


if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    initial_height = plant1.height
    print("=== Garden Plant Growth ===")
    plant1.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant1.grow()
        plant1.age()
        plant1.show()
    print(f"Growth this week: {round(plant1.height - initial_height, 1)}cm")
