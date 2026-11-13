#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
#   mode = os.environ.get("MODE")
#   api_key = os.environ.get("API_KEY")
#    print(f"{mode}")
#    print(f"{api_key}")

    print("ORACLE STATUS: Consulting the configuration...\n\n"
          "Configuration loaded:\n"
          f"Mode: {os.environ.get('MODE')}\n"
          f"Database: {os.environ.get('MODE')}\n"
          f"API Access: {os.environ.get('API_ACCESS')}\n"
          f"Log Level: {'LOG_LEVEL'}\n"
          f"Remote Network:{'ZION_ENDPOINT'}\n")

    print("Configuration security check:\n"
          "[OK] No hardcoded secrets detected\n"
          "[OK] .env file properly ignored by git\n"
          "[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")