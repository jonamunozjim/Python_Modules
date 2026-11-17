import alchemy.grimoire


if __name__ == "__main__":
    spell = "Fantasy"
    ingredients = "Earth, wind and fire"
    print("=== Kaboom 0 ===\nUsing grimoire module directly|n"
          "Testing record light spell: "
          f"{alchemy.grimoire.light_spell_record({spell},{ingredients})}")
