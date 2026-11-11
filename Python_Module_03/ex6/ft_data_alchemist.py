#!/usr/bin/env python3
import random


if __name__ == "__main__":
    players_init = ["Alice", "bob", "Charlie", "dylan", "Emma",
                    "Gregory", "john", "kevin", "Liam"]
    new_players = [name.capitalize() for name in players_init]
    capitalized_init = [name for name in players_init
                        if name == name.capitalize()]
    score_dict = {name: random.randint(0, 1000) for name in new_players}
    score_avg = sum(score_dict.values())/len(score_dict)
    high_dict = {key: value for key, value in score_dict.items()
                 if value > score_avg}

    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players_init}")
    print(f"New list with all names capitalized: {new_players}")
    print(f"New list of capitalized names only: {capitalized_init}\n")
    print(f"Score dict: {score_dict}")
    print(f"Score average is {round(score_avg, 2)}")
    print(f"High scores: {high_dict}")
