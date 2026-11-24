from abc import abstractmethod, ABC
from .creature import Creature

class CreatureFactory(ABC):
    def create_base(self) -> Creature:
        pass


    def create_evolved(self) -> Creature:
        pass


class FlameFactory(CreatureFactory):
    pass


class TransformCreatureFactory(CreatureFactory):
    pass
