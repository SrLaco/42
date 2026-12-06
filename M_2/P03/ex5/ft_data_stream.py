#!/usr/bin/env python3
import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players: list[str] = ['alice', 'bob', 'charlie', 'dylan']
    actions: list[str] = ['run', 'eat', 'sleep', 'grab',
                          'move', 'climb', 'swim']
    while True:
        player: str = random.choice(players)
        action: str = random.choice(actions)
        yield (player, action)


def consume_event(event_list: list[tuple[str, str]]
                  ) -> typing.Generator[tuple[str, str], None, None]:
    while len(event_list) > 0:
        idx: int = random.randrange(len(event_list))
        event: tuple[str, str] = event_list.pop(idx)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream: typing.Generator[tuple[str, str], None, None] = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")
    ten_events: list[tuple[str, str]] = [next(stream) for _ in range(10)]
    print(f"Built list of 10 events: {ten_events}")
    for event in consume_event(ten_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {ten_events}")


if __name__ == "__main__":
    main()
