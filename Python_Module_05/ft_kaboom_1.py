if __name__ == "__main__":
    spell = "Fantasy"
    ingredients = "Earth, wind and fire"
    print("=== Kaboom 1 ===\nAccess to alchemy/grimoire/"
          "dark_spellbook.py directly\nTest import now - "
          "THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    print(dark_spell_record(spell, ingredients))
