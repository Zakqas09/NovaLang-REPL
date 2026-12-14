
# parser.py

from lexer import *
from nodes import *
from errors import InvalidSyntaxError


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def advance(self):
        if self.pos < len(self.tokens) - 1:
            self.pos += 1

    def error(self, message):
        token = self.current()
        raise InvalidSyntaxError(
            message,
            token.line,
            token.column
        )

    def skip_newlines(self):
        while self.current().type in (TT_NEWLINE, TT_SEMI):
            self.advance()

    def skip_branch_newlines(self):
        """Skip newlines when they lead to elif or else."""

        position = self.pos

        while self.tokens[position].type == TT_NEWLINE:
            position += 1

        if self.tokens[position].type in (TT_ELIF, TT_ELSE):
            self.pos = position

    # Main program parser
    def parse(self):
        statements = []

        self.skip_newlines()

        while self.current().type != TT_EOF:
            statements.append(self.statement())

            if self.current().type == TT_EOF:
                break

            if self.current().type not in (TT_NEWLINE, TT_SEMI):
                self.error(
                    "Expected a new line or ';' between statements"
                )

            self.skip_newlines()

        return ProgramNode(statements)

    # Statement parser
    def statement(self):
        token = self.current()

        if token.type == TT_LET:
            return self.assignment()

        if token.type == TT_PRINT:
            self.advance()
            return PrintNode(self.condition())

        if token.type == TT_IF:
            return self.if_statement()

        return ExpressionStatement(self.condition())

    # Variable assignment
    def assignment(self):
        self.advance()

        name = self.current()

        if name.type != TT_IDENT:
            self.error("Expected a variable name after 'let'")

        self.advance()

        if self.current().type != TT_EQ:
            self.error("Expected '=' after variable name")

        self.advance()

        return VarAssignNode(name.value, self.condition())

    # IF / ELIF / ELSE statements
    def if_statement(self):
        cases = []

        self.advance()  # Skip 'if'

        condition = self.condition()
        body = self.block()

        cases.append((condition, body))

        self.skip_branch_newlines()

        # ELIF statements
        while self.current().type == TT_ELIF:
            self.advance()

            condition = self.condition()
            body = self.block()

            cases.append((condition, body))

            self.skip_branch_newlines()

        # ELSE statement
        else_body = None

        if self.current().type == TT_ELSE:
            self.advance()
            else_body = self.block()

        return IfNode(cases, else_body)

    # Parse code inside curly brackets
    def block(self):
        if self.current().type != TT_LBRACE:
            self.error("Expected '{' to start code block")

        self.advance()

        self.skip_newlines()

        statements = []

        while self.current().type not in (TT_RBRACE, TT_EOF):

            statements.append(self.statement())

            if self.current().type == TT_RBRACE:
                break

            if self.current().type not in (TT_NEWLINE, TT_SEMI):
                self.error(
                    "Expected a new line or ';' between statements"
                )

            self.skip_newlines()

        if self.current().type != TT_RBRACE:
            self.error("Expected '}' to close code block")

        self.advance()

        return ProgramNode(statements)

    # Logical OR
    def condition(self):
        node = self.logical_and()

        while self.current().type == TT_OR:
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.logical_and()
            )

        return node

    # Logical AND
    def logical_and(self):
        node = self.logical_not()

        while self.current().type == TT_AND:
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.logical_not()
            )

        return node

    # Logical NOT
    def logical_not(self):
        if self.current().type == TT_NOT:
            operator = self.current()
            self.advance()

            return UnaryOpNode(
                operator,
                self.logical_not()
            )

        return self.comparison()

    # Comparison operators
    def comparison(self):
        node = self.expr()

        comparison_operators = (
            TT_EE,
            TT_NE,
            TT_GT,
            TT_LT,
            TT_GTE,
            TT_LTE
        )

        while self.current().type in comparison_operators:
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.expr()
            )

        return node

    # Addition and subtraction
    def expr(self):
        node = self.term()

        while self.current().type in (TT_PLUS, TT_MINUS):
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.term()
            )

        return node

    # Multiplication and division
    def term(self):
        node = self.factor()

        operators = (
            TT_MUL,
            TT_DIV,
            TT_FLOOR_DIV,
            TT_MOD
        )

        while self.current().type in operators:
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.factor()
            )

        return node

    # Unary positive and negative operators
    def factor(self):
        token = self.current()

        if token.type in (TT_PLUS, TT_MINUS):
            self.advance()

            return UnaryOpNode(
                token,
                self.factor()
            )

        return self.power()

    # Exponentiation (right-associative)
    def power(self):
        node = self.atom()

        if self.current().type == TT_POW:
            operator = self.current()
            self.advance()

            node = BinOpNode(
                node,
                operator,
                self.factor()
            )

        return node

    # Numbers, Boolean values, variables and parentheses
    def atom(self):
        token = self.current()

        if token.type in (TT_INT, TT_FLOAT):
            self.advance()
            return NumberNode(token.value)

        if token.type == TT_BOOL:
            self.advance()
            return BooleanNode(token.value)

        if token.type == TT_IDENT:
            self.advance()
            return VarAccessNode(token.value)

        if token.type == TT_LPAREN:
            self.advance()

            node = self.condition()

            if self.current().type != TT_RPAREN:
                self.error("Expected ')'")

            self.advance()

            return node

        self.error(f"Unexpected token: {token.type}")
