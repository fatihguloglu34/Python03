import random


ACHIEVEMENT: list[str] = [
    "Crafting Genius", "World Savior", "Master Explorer",
    "Collector Supreme", "Untouchable", "Boss Slayer",
    "Strategist", "Unstoppable", "Speed Runner", "Survivor",
    "Treasure Hunter", "First Steps", "Sharp Mind",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENT, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    all_ach: set[str] = alice.union(bob, charlie, dylan)
    print(f"\nAll distinct achievements: {all_ach}")

    common: set[str] = alice.intersection(bob, charlie, dylan)
    print(f"\nCommon achievements: {common}")


if __name__ == "__main__":
    main()
