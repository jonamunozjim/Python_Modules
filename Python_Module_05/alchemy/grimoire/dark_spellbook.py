from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    if "INVALID" not in validate_ingredients(ingredients):
        output = f"Spell recorded: {spell_name} ({ingredients} - VALID)"
    else:
        output = f"Spell rejected: {spell_name} ({ingredients} - INVALID)"
    return output
