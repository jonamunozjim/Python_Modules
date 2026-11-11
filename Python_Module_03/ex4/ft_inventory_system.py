#!/usr/bin/env python3
import sys


def fill_inventory(inventory: dict[str, int], item_str: str) -> None:
    item = item_str.split(":")

    if len(item) != 2:
        print(f"Error - invalid parameter '{item_str}'")
        return

    if item[0] in inventory:
        print(f"Redundant item '{item[0]}' - discarding")
        return

    try:
        inventory.update({item[0]: int(item[1])})
    except ValueError as error:
        print(f"Quantity error for '{item[0]}': {error}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    ac = len(sys.argv)
    i = 1
    while i < ac:
        fill_inventory(inventory, sys.argv[i])
        i += 1
    print(f"Got inventory: {inventory}")
    all_items = inventory.keys()
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory)} items: ", end="")
    print(f"{sum(inventory.values())}")

    if len(inventory) > 0:
        max_key = list(inventory.keys())[0]
        min_key = list(inventory.keys())[0]
        max_value = list(inventory.values())[0]
        min_value = list(inventory.values())[0]

        for key in inventory.keys():
            value = inventory[key]
            print(f"Item {key} represent ", end="")
            print(f"{value * 100 / sum(inventory.values()):.1f}%")

        for key in inventory.keys():
            value = inventory[key]
            if value > max_value:
                max_key = key
                max_value = value

        for key in inventory.keys():
            value = inventory[key]
            if value < min_value:
                min_key = key
                min_value = value

        print(f"Item most abundant: {max_key} ", end="")
        print(f"with quantity {max_value}")
        print(f"Item least abundant: {min_key} ", end="")
        print(f"with quantity {min_value}")
    fill_inventory(inventory, "magic_item:1")
    print(f"Updated inventory: {inventory}")
