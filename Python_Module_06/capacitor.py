from ex3 import TransformCreatureFactory
from ex3.capability import TransformCapability

if __name__ == "__main__":
    transform_base = TransformCreatureFactory().create_base()
    transform_evol = TransformCreatureFactory().create_evolved()

    # CREATE AMD TEST TRANSFORM
    if isinstance(transform_base, TransformCapability):
        print("Testing Creature with transform capability\n"
              "base:\n"
              f"{transform_base.describe()}\n"
              f"{transform_base.attack()}\n"
              f"{transform_base.transform()}\n"
              f"{transform_base.attack()}\n"
              f"{transform_base.revert()}")

    if isinstance(transform_evol, TransformCapability):
        print("evolved:\n"
              f"{transform_evol.describe()}\n"
              f"{transform_evol.attack()}\n"
              f"{transform_evol.transform()}\n"
              f"{transform_evol.attack()}\n"
              f"{transform_evol.revert()}\n")
