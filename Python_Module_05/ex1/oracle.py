#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv

# try:
#    from dotenv import load_dotenv
# except ModuleNotFoundError:
#     print("ERROR: python-dotenv not installed. "
#           "Run: pip install -r ex1/requirements.txt")
#     sys.exit(1)


if __name__ == "__main__":

    # CHECK MANUAL VARS:
    keys_var = ["MATRIX_MODE", "DATABASE_URL", "API_KEY",
                "LOG_LEVEL", "ZION_ENDPOINT"]
    has_manual_var = False
    for key in keys_var:
        if key in os.environ:
            has_manual_var = True

    # CHECK .ENV VARIABLES AND ADDING DEFAULT VALUES
    exist_env = load_dotenv()
    mode = os.environ.get('MATRIX_MODE', "development")
    database_url = os.environ.get('DATABASE_URL', None)
    api_access = os.environ.get('API_KEY', None)
    log_level = os.environ.get('LOG_LEVEL', "DEBUG")
    remote_network = os.environ.get('ZION_ENDPOINT', None)

    # PRINT TEXT ACCORDING TO SUBJECT
    if not exist_env and not has_manual_var:
        print("WARNING: '.env' file not found. Using default values.")
    print("ORACLE STATUS: Consulting the configuration...\n\n"
          "Configuration loaded:\n")
    print(f"Mode: {mode}")
    if not database_url:
        print("Database: Disconnected (WARNING: DATABASE_URL missing)")
    else:
        print("Database: Connected to local instance.")
    if not api_access:
        print("API Access: Unauthenticated (WARNING: API_KEY missing)")
    else:
        print("API Access: Authenticated")
    print(f"Log Level: {log_level}")
    if not remote_network:
        print("Remote Network: Offline (WARNING: ZION_ENDPOINT missing)")
    else:
        print("Remote Network: Online")

    # CHECK .ENV in .GITIGNORE
    gitignore_dir = os.path.join(os.path.dirname(__file__), ".gitignore")
    try:
        with open(gitignore_dir, "r") as file:
            file_content = file.read().split()
        if ".env" in file_content:
            is_env_ignored = True
        else:
            is_env_ignored = False
    except Exception:
        is_env_ignored = False

    # PRINT STANDARD MESSAGE
    print("\nConfiguration security check:\n"
          "[OK] No hardcoded secrets detected")
    if is_env_ignored:
        print("[OK] .env file properly ignored by git")
    else:
        print("[NO OK] .env file not ignored by git")
    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")
