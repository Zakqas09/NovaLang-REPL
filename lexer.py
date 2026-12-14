
# lexer.py

from errors import IllegalCharacterError


TT_INT = "INT"
TT_FLOAT = "FLOAT"
TT_IDENT = "IDENT"
TT_BOOL = "BOOL"

TT_PLUS = "PLUS"
TT_MINUS = "MINUS"
TT_MUL = "MUL"
TT_DIV = "DIV"
TT_FLOOR_DIV = "FLOOR_DIV"
TT_MOD = "MOD"
TT_POW = "POW"

TT_EQ = "EQ"
TT_EE = "EE"
TT_NE = "NE"
TT_GT = "GT"
TT_LT = "LT"
TT_GTE = "GTE"
TT_LTE = "LTE"

TT_LPAREN = "LPAREN"
TT_RPAREN = "RPAREN"
TT_LBRACE = "LBRACE"
TT_RBRACE = "RBRACE"

TT_PRINT = "PRINT"
TT_LET = "LET"
TT_IF = "IF"
TT_ELIF = "ELIF"
TT_ELSE = "ELSE"

TT_AND = "AND"
TT_OR = "OR"
TT_NOT = "NOT"

TT_NEWLINE = "NEWLINE"
TT_SEMI = "SEMI"
TT_EOF = "EOF"


class Token:

    def __init__(self, type_, value=None, line=1, column=1):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        if self.value is not None:
            return f"{self.type}:{self.value}"
        return self.type


class Lexer:

    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line = 1
        self.column = 1

    def current(self):
        if self.pos >= len(self.text):
            return None
        return self.text[self.pos]

    def advance(self):
        if self.current() == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        self.pos += 1

    def make_number(self):
        number = ""
        start_line = self.line
        start_column = self.column

        while self.current() and self.current().isdigit():
            number += self.current()
            self.advance()

        if self.current() == ".":
            number += "."
            self.advance()

            if not self.current() or not self.current().isdigit():
                raise IllegalCharacterError(
                    "Expected a digit after decimal point",
                    self.line,
                    self.column
                )

            while self.current() and self.current().isdigit():
                number += self.current()
                self.advance()

            return Token(
                TT_FLOAT, float(number), start_line, start_column
            )

        return Token(
            TT_INT, int(number), start_line, start_column
        )

    def make_identifier(self):
        identifier = ""
        start_line = self.line
        start_column = self.column

        while self.current() and (
            self.current().isalnum() or self.current() == "_"
        ):
            identifier += self.current()
            self.advance()

        keywords = {
            "print": TT_PRINT,
            "let": TT_LET,
            "if": TT_IF,
            "elif": TT_ELIF,
            "else": TT_ELSE,
            "and": TT_AND,
            "or": TT_OR,
            "not": TT_NOT
        }

        if identifier == "true":
            return Token(TT_BOOL, True, start_line, start_column)

        if identifier == "false":
            return Token(TT_BOOL, False, start_line, start_column)

        token_type = keywords.get(identifier, TT_IDENT)

        return Token(
            token_type,
            identifier if token_type == TT_IDENT else None,
            start_line,
            start_column
        )

    def generate_tokens(self):
        tokens = []

        single_tokens = {
            "+": TT_PLUS,
            "-": TT_MINUS,
            "*": TT_MUL,
            "/": TT_DIV,
            "%": TT_MOD,
            "^": TT_POW,
            "=": TT_EQ,
            ">": TT_GT,
            "<": TT_LT,
            "(": TT_LPAREN,
            ")": TT_RPAREN,
            "{": TT_LBRACE,
            "}": TT_RBRACE,
            ";": TT_SEMI
        }

        double_tokens = {
            "//": TT_FLOOR_DIV,
            "==": TT_EE,
            "!=": TT_NE,
            ">=": TT_GTE,
            "<=": TT_LTE
        }

        while self.current() is not None:
            char = self.current()

            if char in " \t\r":
                self.advance()

            elif char == "\n":
                tokens.append(
                    Token(TT_NEWLINE, None, self.line, self.column)
                )
                self.advance()

            elif char == "#":
                while self.current() is not None and self.current() != "\n":
                    self.advance()

            elif char.isdigit():
                tokens.append(self.make_number())

            elif char.isalpha() or char == "_":
                tokens.append(self.make_identifier())

            else:
                pair = (
                    char + self.text[self.pos + 1]
                    if self.pos + 1 < len(self.text)
                    else ""
                )

                if pair in double_tokens:
                    tokens.append(
                        Token(double_tokens[pair], None, self.line, self.column)
                    )
                    self.advance()
                    self.advance()

                elif pair == "!=":
                    tokens.append(
                        Token(TT_NE, None, self.line, self.column)
                    )
                    self.advance()
                    self.advance()

                elif char == "!":
                    raise IllegalCharacterError(
                        "Expected '=' after '!'",
                        self.line,
                        self.column
                    )

                elif char in single_tokens:
                    tokens.append(
                        Token(
                            single_tokens[char],
                            None,
                            self.line,
                            self.column
                        )
                    )
                    self.advance()

                else:
                    raise IllegalCharacterError(
                        f"Illegal character: '{char}'",
                        self.line,
                        self.column
                    )

        tokens.append(Token(TT_EOF, None, self.line, self.column))

        return tokens
