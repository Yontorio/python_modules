#!/usr/bin/env python3

import os
import sys
from dotenv import load_dotenv


def load_environment() -> bool:
    dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
    if not load_dotenv(dotenv_path=dotenv_path, override=False):
        print("[WARNING] No .env file found.")
        print("Using system environment variables and defaults.")

    return True


def get_configuration() -> dict[str, str]:
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development").lower(),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),
        "API_KEY": os.getenv("API_KEY", ""),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "DEBUG").upper(),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", ""),
    }


def validate_configuration(configuration: dict[str, str]) -> bool:
    mode = configuration["MATRIX_MODE"]

    if mode not in ("development", "production"):
        print(f"[ERROR] Invalid MATRIX_MODE: {mode}")
        print("Use 'development' or 'production'.")
        return False

    print("\nChecking required configuration:")

    valid = True

    for key in ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT"):
        if configuration[key]:
            print(f"[OK] {key}: configured")
        else:
            print(f"[MISSING] {key}")
            valid = False

    return valid


def display_configuration(configuration: dict[str, str]) -> None:
    mode = configuration["MATRIX_MODE"]

    print("\nConfiguration:")
    print(f"Mode: {mode}")
    print(f"Log Level: {configuration['LOG_LEVEL']}")

    if mode == "development":
        print("\nDevelopment mode: detailed configuration enabled.")
        print("Database URL: "
              f"{configuration['DATABASE_URL'] or 'not configured'}")
        api_key_status = (
            "configured (hidden)" if configuration['API_KEY'] else "missing"
        )
        print(f"API Key: {api_key_status}")
        print("Zion Endpoint: "
              f"{configuration['ZION_ENDPOINT'] or 'not configured'}")
    else:
        print("\nProduction mode: sensitive configuration hidden.")
        print("Database URL: hidden")
        print("API Key: hidden")
        print("Zion Endpoint: hidden")


def main() -> int:
    print("ORACLE STATUS: Reading the Matrix...")

    load_environment()
    configuration = get_configuration()

    if not validate_configuration(configuration):
        print("\nConfiguration failed.")
        return 1

    display_configuration(configuration)

    print("\nConfiguration loaded successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
