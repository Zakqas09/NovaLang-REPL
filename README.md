
# NovaLang

### A lightweight interpreted programming language built with Python.

NovaLang is a custom programming language developed from scratch using Python. It features its own lexer, parser, syntax tree and interpreter, allowing users to write and execute simple programs through an interactive REPL or source files.

## Features

- Custom lexical analysis and token generation.
- Recursive descent parser.
- Abstract syntax tree (AST).
- Variable declaration and assignment.
- Integer and decimal arithmetic.
- Mathematical operator precedence.
- Parentheses and unary operators.
- Print statements.
- Interactive REPL.
- Execution of `.nova` source files.
- Error handling and comments.

## Project Structure

```text
NovaLang-REPL/
│
├── examples/
│   ├── calculator.nova
│   └── example.nova
│
├── errors.py
├── interpreter.py
├── lexer.py
├── main.py
├── nodes.py
├── parser.py
├── runtime.py
├── README.md
└── LICENSE
```

## Requirements

- Python 3.10 or later.
- No external dependencies required.

## Getting Started

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd NovaLang-REPL
```

Start the interactive REPL:

```bash
python main.py
```

## Running NovaLang Programs

Run an example program:

```bash
python main.py examples/calculator.nova
```

## Example Syntax

```text
let x = 10
let y = 20

print x + y
print x * y
```

Output:

```text
30
200
```

## How It Works

NovaLang uses a multi-stage execution process:

1. Lexer: Converts source code into tokens.
2. Parser: Analyses tokens and creates an AST.
3. AST: Represents the structure of the program.
4. Interpreter: Evaluates the AST and executes instructions.
5. Runtime: Connects the different components.

## Development Goals

NovaLang is an ongoing programming language project.

Future improvements may include:

- Conditional statements.
- Loops and iteration.
- Functions and parameters.
- String data types.
- Boolean expressions.
- Improved debugging tools.
- Better error reporting.

## Technologies

- Python
- Object-Oriented Programming
- Lexical Analysis
- Recursive Descent Parsing
- Abstract Syntax Trees
- Interpreter Design

---

Developed as an independent software development project.
