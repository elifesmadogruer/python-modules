import random

ACHIEVEMENTS: list[str] = [
    "First Steps", "Boss Slayer", "Speed Runner", "Survivor",
    "Master Explorer", "Treasure Hunter", "Collector Supreme",
    "Untouchable", "Unstoppable", "Strategist", "Sharp Mind",
    "Crafting Genius", "World Savior", "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players: list[tuple[str, set[str]]] = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements()),
    ]
    for name, ach in players:
        print(f"Player {name}: {ach}")

    all_ach: set[str] = set()

    for name, ach in players:
        all_ach = all_ach.union(ach)
    print(f"\nAll distinct achievements: {all_ach}")

    common = players[0][1]
    for name, ach in players:
        common = common.intersection(ach)
    print(f"\nCommon achievements: {common}\n")

    for name, ach in players:
        others: set[str] = set()
        for other_name, other_ach in players:
            if other_name != name:
                others = others.union(other_ach)
        print(f"Only {name} has: {ach.difference(others)}")
    print()

    for name, ach in players:
        print(f"{name} is missing: {set(ACHIEVEMENTS).difference(ach)}")


if __name__ == "__main__":
    main()
