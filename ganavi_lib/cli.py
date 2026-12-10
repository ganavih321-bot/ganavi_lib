import argparse

from .calculator import add, subtract, multiply, divide
from .version import __version__


def main():

    parser = argparse.ArgumentParser(
        prog="ganavi-lib",
        description="Ganavi's Python Utility Library"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ADD COMMAND
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("a", type=float)
    add_parser.add_argument("b", type=float)

    # SUBTRACT COMMAND
    sub_parser = subparsers.add_parser("subtract")
    sub_parser.add_argument("a", type=float)
    sub_parser.add_argument("b", type=float)

    # MULTIPLY COMMAND
    mul_parser = subparsers.add_parser("multiply")
    mul_parser.add_argument("a", type=float)
    mul_parser.add_argument("b", type=float)

    # DIVIDE COMMAND
    div_parser = subparsers.add_parser("divide")
    div_parser.add_argument("a", type=float)
    div_parser.add_argument("b", type=float)

    args = parser.parse_args()

    try:
        if args.command == "add":
            result = add(args.a, args.b)

        elif args.command == "subtract":
            result = subtract(args.a, args.b)

        elif args.command == "multiply":
            result = multiply(args.a, args.b)

        elif args.command == "divide":
            result = divide(args.a, args.b)

        print(result)

    except ValueError as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()