#!/usr/bin/env python3
import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    players: list[str] = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
                          'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {players}")
    all_capitalized: list[str] = [
        name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalized}")
    capitalized: list[str] = [
        name for name in players if name.istitle()]
    print(f"New list of capitalized names only: {capitalized}")
    scores: dict[str, int] = {
        name: random.randint(54, 907) for name in all_capitalized}
    print(f"Score dict: {scores}")
    avg: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {avg}")
    high: dict[str, int] = {
        name: score for name, score in scores.items() if score > avg}
    print(f"High scores: {high}")


if __name__ == "__main__":
    main()
