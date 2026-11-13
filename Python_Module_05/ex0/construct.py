#!/usr/bin/env python3
import sys
import os
import site


# print(f"sys.prefix: '{sys.prefix}'")
# print(f"sys.base_prefix: '{sys.base_prefix}'")
# print(f"sys.executable: '{os.path.realpath(sys.executable)}'")
# print(f"os.path.basename(sys.prefix): {os.path.basename(sys.prefix)}")
# site.getsitepackages()[0] gives the Reagent path


if __name__ == "__main__":
    if sys.base_prefix == sys.prefix:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print("Current Python Environment: "
              f"{os.path.realpath(sys.executable)}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")

    else:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment path: {(sys.prefix)}\n")
        print("SUCCESS: You are working in an isolated environment!\n"
              "Safe to install reagents without affecting\nthe global system.")
        print(f"\nReagent installation path: {site.getsitepackages()[0]}")
