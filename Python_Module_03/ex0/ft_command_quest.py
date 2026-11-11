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
        i = 1
        while i < ac:
            print(f"Argument {i}: ", end="")
            print(f"{sys.argv[i]}")
            i += 1

    print(f"Total arguments: {ac}")
