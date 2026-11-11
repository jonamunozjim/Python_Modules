#!/usr/bin/env python3
import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players_list = ["bob", "alice", "charlie", "dylan"]
    actions_list = ["move", "run", "eat", "sleep", "grab",
                    "climb", "swim", "release"]
    yield (random.choice(players_list), random.choice(actions_list))


def consume_events(gen_lst: list) -> typing.Generator[list, None, None]:
    random.choice(gen_lst)


if __name__ == "__main__":
    gen_lst = []
    print("=== Game Data Stream Processor ===")

    for i in range(0, 1000):
        data = next(gen_event())
        print(f"Event {i}: Player {data[0]} did action {data[1]}")

    for i in range(0, 10):
        gen_lst.append(next(gen_event()))

    print(f"Built list of 10 events: {gen_lst}")
