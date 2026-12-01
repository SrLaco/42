#!usr/bin/env python3
import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    qt = random.randint(0, 7)
    achievements_set: set[str] = set(random.sample(achievements, qt))
    return achievements_set


def main() -> None:
    achievements: list[str] = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
        'Boss Slayer'
    ]
    players: dict[str, set[str]] = {
        'Alice': gen_player_achievements(achievements),
        'Bob': gen_player_achievements(achievements),
        'Charlie': gen_player_achievements(achievements),
        'Dylan': gen_player_achievements(achievements)
    }
    print("=== Achievement Tracker System ===")
    print()
    for name, achievements_set in players.items():
        print(f"Player {name}: {achievements_set}")
    print()
    print(f"All distinct achievements: {set(achievements)}")
    print()
    print(f"Common achievements:{set.intersection(*players.values())}")
    print()
    for name, achievements_set in players.items():
        print(f"Only {name} has: {achievements_set.difference(set.intersection(*players.values()))}")
    print()
    for name, achievements_set in players.items():
        print(f"{name} is missing: {set(achievements).difference(achievements_set)}")


if __name__ == "__main__":
    main()
