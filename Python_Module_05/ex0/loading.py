#!/usr/bin/env python3
import pandas
import numpy


def main() -> None:
    try:
        print("REAGENT STATUS: Loading reagents...\n")
        print("Checking dependencies:")
    except ImportError as error:
        print(f"{error}")
        print("To install missing dependencies use:")
        print("pip install -r ex0/requirements.txt")
        print("Or you can also install with:")
        print("poetry run python ex0/loading.py")
    return


if __name__ == "__main__":
    main()
