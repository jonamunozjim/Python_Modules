from ..elements import create_air
import elements
import alchemy.potions


def lead_to_gold() -> str:
    return (f"Recipe transmuting Lead to Gold: brew "
            f"'{create_air()}' and '{alchemy.potions.strength_potion()}' "
            f"mixed with '{elements.create_fire()}'")
