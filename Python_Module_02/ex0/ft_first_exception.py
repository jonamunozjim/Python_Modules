#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    try:
        input_data = 25
        print(f"Input data is '{input_data}'")
        print(f"Temperature is now {input_temperature(input_data)}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    try:
        input_data = "abc"
        print(f"Input data is '{input_data}'")
        print(f"Temperature is now {input_temperature(input_data)}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    finally:
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
