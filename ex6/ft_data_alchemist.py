import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    names: list[str] = ["Alice", "bob", "Charlie", "dylan",
                        "Emma", "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {names}")

    all_capitalized: list[str] = []
    for name in names:
        all_capitalized.append(name.capitalize())
    print(f"New list with all names capitalized: {all_capitalized}")

    only_capitalized: list[str] = []
    for name in names:
        if name == name.capitalize():
            only_capitalized.append(name)
    print(f"New list of capitalized names only: {only_capitalized}")

    scores: dict[str, int] = {}
    for name in all_capitalized:
        scores[name] = random.randint(0, 1000)
    print(f"Score dict: {scores}")

    average: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {average}")

    high_scores: dict[str, int] = {}
    for name in scores:
        if scores[name] > average:
            high_scores[name] = scores[name]
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
