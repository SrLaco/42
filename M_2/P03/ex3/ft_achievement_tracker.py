#!/usr/bin/env python3
import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    qt = random.randint(5, 10)
    achievements_set: set[str] = set(random.sample(achievements, qt))
    return achievements_set


def main() -> None:
    achievements: list[str] = [
        'Crafting Genius', 'World Savior', 'Master Explorer',
        'Collector Supreme', 'Untouchable', 'Boss Slayer',
        'Strategist', 'Speed Runner', 'Survivor', 'Treasure Hunter',
        'Unstoppable', 'Hidden Path Finder', 'First Steps', 'Sharp Mind'
    ]
    players: list[tuple[str, set[str]]] = [
        ('Alice', gen_player_achievements(achievements)),
        ('Bob', gen_player_achievements(achievements)),
        ('Charlie', gen_player_achievements(achievements)),
        ('Dylan', gen_player_achievements(achievements))
    ]
    print("=== Achievement Tracker System ===")
    print()
    for name, achieved in players:
        print(f"Player {name}: {achieved}")
    print()
    distinct: set[str] = set.union(*[a for _, a in players])
    print(f"All distinct achievements: {distinct}")
    print()
    common: set[str] = set.intersection(*[a for _, a in players])
    print(f"Common achievements: {common}")
    print()
    for name, achieved in players:
        others: set[str] = set.union(
            *[a for p, a in players if p != name]
        )
        print(f"Only {name} has: {achieved - others}")
    print()
    for name, achieved in players:
        print(f"{name} is missing: {set(achievements) - achieved}")


if __name__ == "__main__":
    main()
