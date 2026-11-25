from ex3 import CreatureFactory
from ex4 import BattleStrategy

def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    for i in opponents:
        for j in range(i + 1, len(opponents)):
            facto