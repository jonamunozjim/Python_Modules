def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.strip().capitalize()
    if unit == "grams":
        print(f"{seed_type} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{seed_type} seeds: covers {quantity} square meters")
    elif unit == "packets":
        print(f"{seed_type} seeds: {quantity} packets available")
    else:
        print("Unknown unit type")


class Seed():
    def __init__(self, type: str, quantity: int, unit: str) -> None:
        self.type = type
        self.quantity = quantity
        self.unit = unit
