#!/usr/bin/env python3
import math


def distance_to_center(
    pos1: tuple[float, float, float],
    pos2: tuple[float, float, float] = (0.0, 0.0, 0.0)
) -> float:
    return math.sqrt((pos2[0]-pos1[0]) ** 2 + (pos2[1]-pos1[1]) ** 2 +
                     (pos2[2]-pos1[2]) ** 2)


def get_player_pos() -> tuple[float, float, float]:
    valid_data = False
    while not valid_data:
        try:
            print("Enter new coordinates as floats ", end="")
            print("in format 'x,y,z': ", end="")
            pos = input().split(",")
            if len(pos) != 3:
                raise TypeError("Invalid Syntax")
            float_pos = [0.0, 0.0, 0.0]
            for i in range(0, 3):
                float_pos[i] = float(pos[i])
            valid_data = True
        except TypeError as error:
            print(f"{error}")
        except ValueError as error:
            print(f"Error on parameter '{pos[i]}': {error}")
    return (float_pos[0], float_pos[1], float_pos[2])


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    first_set = get_player_pos()
    print(f"Got a first tuple: {first_set}")
    print(f"It includes: X={first_set[0]}, Y={first_set[1]}, Z={first_set[2]}")
    print(f"Distance to center: {distance_to_center(first_set):.4f}\n")
    print("Get a second set of coordinates")
    second_set = get_player_pos()
    print("Distance between the 2 sets of coordinates: ", end="")
    print(f"{distance_to_center(first_set, second_set):.4f}")
