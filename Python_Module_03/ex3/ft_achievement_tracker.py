#!/usr/bin/env python3
import random


def gen_player_achievement() -> None:
    print("=== Achievement Tracker System ===\n")
    achievements_set = ("Crafting Genius", "Strategist", "World Savior",
                        "Speed Runner", "Survivor", "Master Explorer",
                        "Treasure Hunter", "Unstoppable", "First Steps",
                        "Collector Supreme", "Untouchable", "Sharp Mind",
                        "Boss Slayer")

    alice_set = set(random.sample(achievements_set, 6))
    bob_set = set(random.sample(achievements_set, 7))
    charlie_set = set(random.sample(achievements_set, 9))
    dylan_set = set(random.sample(achievements_set, 5))

    print(f"Player Alice: {alice_set}")
    print(f"Player Bob: {bob_set}")
    print(f"Player Charlie: {charlie_set}")
    print(f"Player Dylan: {dylan_set}")
    print("\nAll distinct achievements: ", end="")
    print(f"{set.union(alice_set, bob_set, charlie_set, dylan_set)}")

    print("\nCommon achievements: ", end="")
    print(f"{set.intersection(alice_set, bob_set, charlie_set, dylan_set)}\n")
    print("Only Alice has: ", end="")
    print(f"{alice_set.difference(bob_set, charlie_set, dylan_set)}")
    print("Only Bob has: ", end="")
    print(f"{bob_set.difference(alice_set, charlie_set, dylan_set)}")
    print("Only Charlie has: ", end="")
    print(f"{charlie_set.difference(alice_set, bob_set, dylan_set)}")
    print("Only Dylan has: ", end="")
    print(f"{dylan_set.difference(alice_set, bob_set, charlie_set)}\n")

    print("Alice is missing: ", end="")
    print(f"{set(achievements_set).difference(alice_set)}")
    print("Bob is missing: ", end="")
    print(f"{set(achievements_set).difference(bob_set)}")
    print("Charlie is missing: ", end="")
    print(f"{set(achievements_set).difference(charlie_set)}")
    print("Dylan is missing: ", end="")
    print(f"{set(achievements_set).difference(dylan_set)}")


if __name__ == "__main__":
    gen_player_achievement()
