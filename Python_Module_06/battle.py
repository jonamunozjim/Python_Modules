from ex3 import FlameFactory, TransformCreatureFactory


if __name__ == "__main__":
    flame_base = FlameFactory().create_base()
    flame_evol = FlameFactory().create_evolved()
    transform_base = TransformCreatureFactory().create_base()
    transform_evol = TransformCreatureFactory().create_evolved()

    # TESTING FLAMELING
    print("Testing factory")
    print(f"{flame_base.describe()}\n"
          f"{flame_base.attack()}\n"
          f"{flame_evol.describe()}\n"
          f"{flame_evol.attack()}\n")

    # TESTING SHIFTLING
    print("Testing factory")
    print(f"{transform_base.describe()}\n"
          f"{transform_base.attack()}\n"
          f"{transform_evol.describe()}\n"
          f"{transform_evol.attack()}\n")

    # TESTING BATTLE
    print("Testing battle\n"
          f"{flame_base.describe()}\nvs\n{transform_base.describe()}\n"
          "fight!\n"
          f"{flame_base.attack()}\n"
          f"{transform_base.attack()}")
