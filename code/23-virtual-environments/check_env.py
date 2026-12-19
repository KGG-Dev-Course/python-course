import sys
from importlib.util import find_spec
from pathlib import Path


def in_virtual_env():
    # Inside a venv, sys.prefix points at the venv folder,
    # while sys.base_prefix still points at the main Python install.
    return sys.prefix != sys.base_prefix


def is_installed(package):
    # find_spec() returns None when Python can't find the package
    return find_spec(package) is not None


def report(packages):
    print(f"Interpreter: {sys.executable}")

    if in_virtual_env():
        print(f"Virtual environment: yes ({Path(sys.prefix).name})")
    else:
        print("Virtual environment: no")
        print("Tip: create one with 'python -m venv .venv' and activate it.")

    for package in packages:
        if is_installed(package):
            print(f"{package}: installed")
        else:
            print(f"{package}: missing")


if __name__ == "__main__":
    report(["requests"])
