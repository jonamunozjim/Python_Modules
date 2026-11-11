#!/usr/bin/env python3
import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players_list = ["bob", "alice", "charlie", "dylan"]
    actions_list = ["move", "run", "eat", "sleep", "grab",
                    "climb", "swim", "release"]
    yield (random.choice(players_list), random.choice(actions_list))


def consume_events(gen_lst: list) -> typing.Generator[tuple, None, None]:
    while len(gen_lst) > 0:
        rnd_item = random.choice(gen_lst)
        gen_lst.remove(rnd_item)
        yield rnd_item


if __name__ == "__main__":
    gen_lst: list = []
    print("=== Game Data Stream Processor ===")
    for i in range(0, 1000):
        data = next(gen_event())
        print(f"Event {i}: Player {data[0]} did action {data[1]}")

    print(f"Built list of 10 events: {gen_lst}")
    for i in range(0, 10):
        gen_lst.append(next(gen_event()))

    for rnd_item in consume_events(gen_lst):
        print(f"Go event from list: {rnd_item}")
        print(f"Remains in list: {gen_lst}")
