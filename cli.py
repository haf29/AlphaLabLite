
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import engine


def cmd_execute(args: argparse.Namespace) -> None:
    script = sys.stdin.read()
    try:
        script_id = engine.execute(script)
    except (SyntaxError, ValueError, KeyError) as exc:
        print(f"Script execution failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

    print(f"Script successfully executed: {script_id}")


def cmd_view(args: argparse.Namespace) -> None:
    try:
        variables = engine.view(args.id, args.variables)
    except KeyError as exc:
        print(f"View failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

    for name, series in variables.items():
        print(f"{name}:")
        print(f"  {series}")


def build_parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description="AlphaLabLite CLI")
    subparsers = root.add_subparsers(dest="command")

    subparsers.add_parser("execute", help="Read entire stdin as input script")

    view_parser = subparsers.add_parser("view", help="View variables by script id")
    view_parser.add_argument("--id", required=True, help="Script id returned by execute")
    view_parser.add_argument("variables", nargs="+", metavar="VAR", help="Variable names to display")

    return root


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "execute":
        cmd_execute(args)
    elif args.command == "view":
        cmd_view(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
