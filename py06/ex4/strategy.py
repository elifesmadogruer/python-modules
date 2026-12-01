from abc import ABC, abstractmethod

from ex3.creature import Creature


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):
    name: str = "Strategy"

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        pass