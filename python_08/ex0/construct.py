#!/usr/bin/env python3

import os
import sys
import site


def print_package_paths(label: str, paths: list[str]) -> None:
    print(f"\n{label}:")
    for path in paths:
        print(path)


def main() -> None:
    is_venv: bool = sys.prefix != sys.base_prefix
    
    if is_venv:
        env_name: str = os.path.basename(os.path.normpath(sys.prefix))

        print("\nMATRIX STATUS: Welcome to the construct")
        print(f"\nCurrent Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")

        venv_packages: list[str] = site.getsitepackages()
        global_packages: list[str] = site.getsitepackages([sys.base_prefix])
        print_package_paths("Package installation path", venv_packages)
        print_package_paths("Global package location", global_packages)

    else:
        global_packages: list[str] = site.getsitepackages()
        print("\nMATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print_package_paths("Package installation path", global_packages)
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")


if __name__ == "__main__":
    main()
