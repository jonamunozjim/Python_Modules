# FROM aded inside the funcion to avoid error.

def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    valid_ingredients = light_spell_allowed_ingredients()
    decision = "INVALID"
    for item in valid_ingredients:
        if item.lower() in ingredients.lower():
            decision = "VALID"
    return f"{ingredients.capitalize()} - {decision}"
