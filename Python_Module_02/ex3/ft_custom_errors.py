#!/usr/bin/env python3

class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")

    try:
        print("Testing PlantError...")
        raise PlantError("The tomato plant is wilting!\n")
    except PlantError as error:
        print(f"Caught PlantError: {error}")

    try:
        print("Testing WaterError...")
        raise WaterError("Not enough water in the tank!\n")
    except WaterError as error:
        print(f"Caught WaterError: {error}")

    try:
        print("Testing catching all garden errors...")
        raise GardenError("The tomato plant is wilting!")
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    try:
        raise GardenError("Not enough water in the tank!\n")
    except GardenError as error:
        print(f"Caught GardenError: {error}")

    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
