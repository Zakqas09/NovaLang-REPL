
# errors.py

class NovaLangError(Exception):
    """Base class for all NovaLang errors."""

    def __init__(self, message, line=None, column=None):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(self.__str__())

    def __str__(self):
        if self.line is not None:
            return f"{self.message} (line {self.line}, column {self.column})"
        return self.message


class IllegalCharacterError(NovaLangError):
    """Raised when the lexer finds an invalid character."""


class InvalidSyntaxError(NovaLangError):
    """Raised when NovaLang code has invalid syntax."""


class RuntimeErrorNova(NovaLangError):
    """Raised when an error occurs during execution."""
