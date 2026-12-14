
# main.py

import argparse
from pathlib import Path

from runtime import execute
from interpreter import Interpreter
from errors import NovaLangError


def run_file(filename):
    """Execute a NovaLang source file."""

    path = Path(filename)

    if not path.is_file():
        print(f"File not found: {filename}")
        return 1

    if path.suffix != ".nova":
        print("NovaLang files must use the .nova extension.")
        return 1

    try:
        source = path.read_text(encoding="utf-8")
        execute(source)
        return 0

    except NovaLangError as error:
        print(f"NovaLang Error: {error}")
        return 1


def start_repl():
    """Start the multiline NovaLang REPL."""

    interpreter = Interpreter()

    print("NovaLang v1.1")
    print("Interactive programming environment")
    print("Type help for commands or exit to quit.")
    print("Use run to execute a multiline program.\n")

    buffer = []
    multiline = False

    while True:
        try:
            if multiline:
                prompt = "... "
            else:
                prompt = "nova> "

            source = input(prompt)

            # REPL commands
            if not multiline:

                if source.strip() == "":
                    continue

                if source.strip() == "exit":
                    print("Exiting NovaLang...")
                    break

                if source.strip() == "help":
                    print("""
NovaLang Commands:

  help       Show help
  run        Start multiline input
  exit       Exit NovaLang

Programming:

  let x = 10
  print x

Conditionals:

  if x > 5 {
      print 1
  } else {
      print 0
  }

Mathematical Operators:

  +   Addition
  -   Subtraction
  *   Multiplication
  /   Division
  //  Floor division
  %   Modulo
  ^   Power

Logical Operators:

  ==  Equal
  !=  Not equal
  >   Greater than
  <   Less than
  >=  Greater than or equal
  <=  Less than or equal
  and Logical AND
  or  Logical OR
  not Logical NOT

Boolean Values:

  true
  false
""")
                    continue

                if source.strip() == "run":
                    multiline = True
                    buffer = []
                    print("Enter your NovaLang program.")
                    print("Type :end on a new line to execute.\n")
                    continue

            # Multiline input
            if multiline:

                if source.strip() == ":end":
                    multiline = False

                    program = "\n".join(buffer)
                    buffer = []

                    if program.strip():
                        try:
                            execute(program, interpreter)
                        except NovaLangError as error:
                            print(f"Error: {error}")

                    continue

                if source.strip() == ":cancel":
                    multiline = False
                    buffer = []
                    print("Multiline input cancelled.")
                    continue

                buffer.append(source)
                continue

            # Execute normal single-line input
            try:
                results = execute(source, interpreter)

                for result in results:
                    if result is not None:
                        print(result)

            except NovaLangError as error:
                print(f"Error: {error}")

        except KeyboardInterrupt:
            print("\nUse :exit to quit NovaLang.")
            buffer = []
            multiline = False

        except EOFError:
            print("\nExiting NovaLang...")
            break


def main():
    parser = argparse.ArgumentParser(
        description="NovaLang Programming Language"
    )

    parser.add_argument(
        "file",
        nargs="?",
        help="NovaLang file to execute"
    )

    args = parser.parse_args()

    if args.file:
        return run_file(args.file)

    start_repl()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
