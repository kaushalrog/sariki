import argparse

from .store import load_cases


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect the VaaniLab evaluation corpus.")
    parser.add_argument("command", choices=["case-count"], help="operation to run")
    args = parser.parse_args()
    if args.command == "case-count":
        print(len(load_cases()))
