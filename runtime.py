
# runtime.py

from lexer import Lexer
from parser import Parser
from interpreter import Interpreter


def execute(source, interpreter=None):
    """
    Executes NovaLang source code.

    Args:
        source: NovaLang source code as a string.
        interpreter: Existing interpreter instance (optional).

    Returns:
        A list containing the results of expression statements.
    """

    if interpreter is None:
        interpreter = Interpreter()

    tokens = Lexer(source).generate_tokens()

    syntax_tree = Parser(tokens).parse()

    results = interpreter.visit(syntax_tree)

    return results
