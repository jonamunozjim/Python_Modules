#!/usr/bin/env python3
import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    file_path = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file_path}'")

    try:
        file: typing.IO[str] = open(file_path, "r")
    except Exception as error:
        print(f"[STDERR] Error opening file "
              f"'{file_path}': {error}", file=sys.stderr)
        return

    content: str = file.read()
    print(f"---\n\n{content}\n\n---")
    file.close()
    print(f"File '{file_path}' closed.\n")

    # START TRANSFORM DATA
    print("Transform data:")
    content = content.replace("\n", "#\n")
    if not content.endswith("#\n"):
        content += "#\n"
    print(f"---\n\n{content}\n\n---")
    # ASK USER TO SAVE FILE
    # new_path = input("Enter new file name (or empty): ")
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    new_path = sys.stdin.readline().strip()
    if len(new_path) == 0:
        print("Not saving data.")
    else:
        print(f"Saving data to '{new_path}'")
        try:
            new_file: typing.IO[str] = open(new_path, "w")
            new_file.write(content)
            new_file.close()
            print(f"Data saved in file '{new_path}'")

        except Exception as error:
            print(f"[STDERR] Error opening file "
                  f"'{new_path}': {error}", file=sys.stderr)
            print("Data not saved.")


if __name__ == "__main__":
    main()
