from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, NormalStrategy
from ex4 import AggressiveStrategy, StrategyError


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            print("* Battle *")
            factory_i, strategy_i = opponents[i]
            factory_j, strategy_j = opponents[j]
            creature_i = factory_i.create_base()
            creature_j = factory_j.create_base()
            print(f"{creature_i.describe()}\nvs.\n{creature_j.describe()}\n"
                  "now fight!")
            try:
                print(f"{strategy_i.act(creature_i)}")
                print(f"{strategy_j.act(creature_j)}")
            except StrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


if __name__ == "__main__":
    # TOURNAMENT_0
    print("Tournament 0 (basic)\n"
          "[ (Flameling+Normal), (Shiftling+Aggressive) ]\n"
          "*** Tournament ***\n"
          "2 opponents involved\n")
    battle([(FlameFactory(), NormalStrategy()),
            (TransformCreatureFactory(), AggressiveStrategy())])

    # TOURNAMENT_1
    print("Tournament 1 (error)\n"
          "[ (Shiftling+Aggressive), (Flameling+Aggressive) ]\n"
          "*** Tournament ***\n"
          "2 opponents involved\n")
    battle([(TransformCreatureFactory(), AggressiveStrategy()),
            (FlameFactory(), AggressiveStrategy())])
