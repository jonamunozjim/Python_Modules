# FROM outside will create a circular error as requested by the subject.
from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    valid_ingredients = dark_spell_allowed_ingredients()
    decision = "INVALID"
    for item in valid_ingredients:
        if item.lower() in ingredients.lower():
            decision = "VALID"
    return f"{ingredients.capitalize()} - {decision}"
