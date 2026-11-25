from abc import abstractmethod, ABC
from ex3.creature import Creature
from ex3.capability import TransformCapability


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> str:
        pass


class StrategyError(Exception):
    pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> str:
        return creature.attack()


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> str:
        if self.is_valid(creature):
            if isinstance(creature, TransformCapability):
                out = "\n".join([creature.transform(),
                                creature.attack(),
                                creature.revert()]
                                )
        else:
            raise StrategyError(
                            f"Invalid Creature '{creature._name}' "
                            "for this aggressive strategy"
                               )
        return out
