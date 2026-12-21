"""Command-line entry point: python -m jobagent posting.txt"""

import argparse
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m jobagent",
        description="Read a job posting and prepare drafts for you to review. Nothing is ever sent.",
    )
    parser.add_argument("posting", help="path to a text file with the job posting")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # argparse exits on bad input; we return the code instead
        return int(exc.code or 0)

    print(f"Agent not implemented yet. Posting: {args.posting}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
