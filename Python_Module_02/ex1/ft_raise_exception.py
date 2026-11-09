#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    if int(temp_str) > 40:
        raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
        return
    elif int(temp_str) < 0:
        raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")
        return
    else:
        return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    try:
        print("Input data is '25'")
        print(f"Temperature is now {input_temperature("25")}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    try:
        print("Input data is 'abc'")
        print(f"Temperature is now {input_temperature("abc")}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    try:
        print("Input data is '100'")
        print(f"Temperature is now {input_temperature("100")}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    try:
        print("Input data is '-50'")
        print(f"Temperature is now {input_temperature("-50")}°C\n")

    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    finally:
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
