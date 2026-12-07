from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def show_opponents(title: str, opponents: list[Opponent]) -> None:
    labels = [
        f"({factory.create_base().name}+{strategy.name})"
        for factory, strategy in opponents
    ]
    print(title)
    print(" [ " + ", ".join(labels) + " ]")


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            first_factory, first_strategy = opponents[i]
            second_factory, second_strategy = opponents[j]
            first = first_factory.create_base()
            second = second_factory.create_base()
            print("\n* Battle *")
            print(first.describe())
            print(" vs.")
            print(second.describe())
            print(" now fight!")
            try:
                for creature, strategy in (
                    (first, first_strategy),
                    (second, second_strategy),
                ):
                    for line in strategy.act(creature):
                        print(line)
            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    basic: list[Opponent] = [(flame, normal), (transform, aggressive)]
    show_opponents("Tournament 0 (basic)", basic)
    battle(basic)

    print()
    error: list[Opponent] = [(transform, aggressive), (flame, aggressive)]
    show_opponents("Tournament 1 (error)", error)
    battle(error)

    print()
    multiple: list[Opponent] = [
        (flame, normal),
        (transform, aggressive),
        (transform, normal),
    ]
    show_opponents("Tournament 2 (multiple)", multiple)
    battle(multiple)


if __name__ == "__main__":
    main()