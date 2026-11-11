#!/usr/bin/env python3
import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    file_path = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_path}'")

    try:
        file: typing.IO[str] = open(file_path, "r")
    except Exception as error:
        print(f"Error opening file '{file_path}': {error}")
        return

    print("---\n")
    content: str = file.read()
    print(f"{content}")
    print("\n---")
    file.close()
    print(f"File '{file_path}' closed.")


if __name__ == "__main__":
    main()
