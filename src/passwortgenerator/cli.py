import argparse
from collections.abc import Sequence

from .generator import generate_password


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Erzeugt sichere Passwörter mit dem secrets-Modul."
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="Länge jedes Passworts (Standard: 16)",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=1,
        help="Anzahl der Passwörter (Standard: 1)",
    )
    parser.add_argument("--no-lowercase", action="store_true")
    parser.add_argument("--no-uppercase", action="store_true")
    parser.add_argument("--no-digits", action="store_true")
    parser.add_argument("--no-symbols", action="store_true")
    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="Mehrdeutige Zeichen wie Il1O0o ausschließen",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = create_parser()
    arguments = parser.parse_args(argv)

    if arguments.count < 1:
        parser.error("--count muss mindestens 1 sein.")

    try:
        passwords = [
            generate_password(
                arguments.length,
                include_lowercase=not arguments.no_lowercase,
                include_uppercase=not arguments.no_uppercase,
                include_digits=not arguments.no_digits,
                include_symbols=not arguments.no_symbols,
                exclude_ambiguous=arguments.exclude_ambiguous,
            )
            for _ in range(arguments.count)
        ]
    except ValueError as error:
        parser.error(str(error))

    for password in passwords:
        print(password)

