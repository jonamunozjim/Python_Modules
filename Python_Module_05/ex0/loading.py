#!/usr/bin/env python3
import importlib


def main() -> None:
    error = False
    print("\nREAGENT STATUS: Loading reagents...\n"
          "Checking dependencies:\n")

    try:
        print(f"[OK] pandas ({importlib.import_module('pandas').__version__})"
              " - Data manipulation ready")
    except ModuleNotFoundError as error_msg:
        error = True
        print(f"[NO OK] pandas: {error_msg}")

    try:
        print(f"[OK] numpy ({importlib.import_module('numpy').__version__})"
              " - Numerical computation ready")
    except ModuleNotFoundError as error_msg:
        error = True
        print(f"[NO OK] numpy: {error_msg}")

    if error:
        print("\nTo install missing dependencies use:\n"
              "pip install -r ex0/requirements.txt\n"
              "Or you can also install with:\n"
              "poetry run python ex0/loading.py")
    else:
        print("\npip vs Poetry:\n"
              "requirements.txt declares what to install; "
              "pip resolves it at install time.\n"
              "pyproject.toml declares the same constraints, "
              "and Poetry pins the resolved\n"
              "versions in poetry.lock so every install is identical.\n\n"
              "All reagents present and accounted for.")


if __name__ == "__main__":
    main()
