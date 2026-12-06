#!/usr/bin/env python3
"""Print a readable tree for a directory."""

import argparse
import sys
from pathlib import Path


DEFAULT_IGNORES = {".git", "__pycache__", ".venv", "venv", "node_modules"}


def print_tree(root: Path, max_depth: int | None, ignores: set[str]) -> None:
    print(root.name or str(root))
    if not root.is_dir():
        raise NotADirectoryError(f"not a directory: {root}")

    def walk(directory: Path, prefix: str, depth: int) -> None:
        if max_depth is not None and depth >= max_depth:
            return
        try:
            entries = [item for item in directory.iterdir() if item.name not in ignores]
        except OSError as error:
            print(f"{prefix}└── [cannot read: {error}]")
            return
        entries.sort(key=lambda item: (not item.is_dir(), item.name.casefold()))
        for index, item in enumerate(entries):
            last = index == len(entries) - 1
            connector = "└── " if last else "├── "
            suffix = "/" if item.is_dir() else ""
            print(f"{prefix}{connector}{item.name}{suffix}")
            if item.is_dir() and not item.is_symlink():
                walk(item, prefix + ("    " if last else "│   "), depth + 1)

    walk(root, "", 0)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--max-depth", type=int, help="maximum levels below the root")
    parser.add_argument("--ignore", default="", help="comma-separated additional names to skip")
    args = parser.parse_args()
    if args.max_depth is not None and args.max_depth < 0:
        parser.error("--max-depth must be zero or greater")
    ignores = DEFAULT_IGNORES | {name.strip() for name in args.ignore.split(",") if name.strip()}
    try:
        print_tree(args.path, args.max_depth, ignores)
    except (OSError, NotADirectoryError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
