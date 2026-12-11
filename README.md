NovaLang 2.0 🚀
NovaLang is an independent, Python-inspired interpreted programming language developed using Python. It features its own lexer, parser, Abstract Syntax Tree (AST), runtime environment and interpreter.

The project explores the fundamentals of programming language design, including lexical analysis, syntax parsing, expression evaluation and code execution.

✨ Features
Custom Lexer: Converts source code into tokens.
Parser: Analyses syntax and builds an Abstract Syntax Tree.
AST: Represents program instructions in a structured format.
Interpreter: Executes NovaLang instructions independently.
Variables: Supports variable assignment and reassignment.
Data Types: Integers, floating-point numbers, strings, booleans and None.
Mathematical Operations: Addition, subtraction, multiplication, division, floor division, modulus and exponentiation.
Data Structures: Lists and dictionaries.
Conditional Statements: Supports if, elif and else.
Loops: Supports for and while loops.
Functions: Supports user-defined functions, parameters and return statements.
Logical Operators: Supports and, or and not.
Built-in Functions: Includes print(), input(), len(), range(), type(), str(), int() and more.
Interactive REPL: Execute NovaLang expressions interactively.
File Execution: Run programs saved using the .nova extension.
Error Handling: Provides syntax and runtime error reporting.

🛠️ Technologies
Python 3.10+
Object-oriented programming
Lexical analysis
Recursive-descent parsing
Abstract Syntax Trees
Interpreter design

📁 Project Structure

text
NovaLang-REPL/
│
├── main.py
├── lexer.py
├── parser.py
├── nodes.py
├── interpreter.py
├── runtime.py
├── errors.py
│
├── examples/
│   ├── example.nova
│   └── calculator.nova
│
├── tests/
│   └── test_language.py
│
├── README.md
└── LICENSE

🚀 Getting Started
Prerequisites
Python 3.10 or newer
PyCharm, VS Code or another code editor
Git (optional)
No external Python packages are required.

Installation
Clone the repository:


bash
git clone https://github.com/Zakqas09/NovaLang-REPL.git
Navigate into the project directory:


bash
cd NovaLang-REPL
Running the Interpreter
Start the interactive NovaLang terminal:


bash
python main.py
Running a NovaLang File
Execute a .nova program:


bash
python main.py examples/example.nova

💻 Example Code
NovaLang uses a Python-inspired syntax.

Variables and Mathematics

python
let x = 9
let y = 9

print(x + y)
print(x * y)
print(x ** y)
print(x ^ y)
print(x % y)
Conditional Statements

python
let age = 20

if age >= 18:
    print("You are an adult")
else:
    print("You are under 18")
Loops

python
for i in range(1, 6):
    print(i)
Functions

python
def square(number):
    return number ** 2

print(square(5))
Lists

python
let numbers = [10, 20, 30, 40]

print(numbers)
print(numbers[0])
print(len(numbers))

🧪 Testing
Run the automated test suite:


bash
python -m unittest discover -s tests -v
The tests cover core functionality, including mathematical operations, variables, lists, functions, conditions and loops.

🎯 Project Objectives
NovaLang was developed to explore how programming languages work internally and to gain practical experience with:

Designing a programming language.
Building a lexical analyser and parser.
Creating and traversing an Abstract Syntax Tree.
Implementing an interpreter and runtime environment.
Managing variables and function execution.
Developing an interactive programming environment.

🔮 Future Development
Planned improvements include:

Improved multiline REPL support.
Exception handling with try and except.
Module and import support.
Classes and object-oriented programming.
Improved list and dictionary manipulation.
More comprehensive built-in functions.
Better syntax highlighting.
Enhanced debugging and error messages.
Expanded automated testing.

👨‍💻 Author
Zakqas09

Developed as an independent software engineering and programming language project.

NovaLang is an ongoing project. Its syntax and functionality are independently implemented and are inspired by Python, rather than being fully Python-compatible.
