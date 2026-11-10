#!/usr/bin/env python3
import sys


if __name__ == "__main__":
    ac = len(sys.argv)
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if ac == 1:
        print("No arguments provided!")

    else:
        print(f"Arguments received: {ac - 1}")
        for i in range(1, ac):
            print(f"Argument {i}: ", end="")
            print(f"{sys.argv[i]}")

    print(f"Total arguments: {ac}")
