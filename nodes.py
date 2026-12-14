
# nodes.py

from dataclasses import dataclass


@dataclass
class NumberNode:
    value: int | float


@dataclass
class BooleanNode:
    value: bool


@dataclass
class VarAssignNode:
    name: str
    value: object


@dataclass
class VarAccessNode:
    name: str


@dataclass
class BinOpNode:
    left: object
    op: object
    right: object


@dataclass
class UnaryOpNode:
    op: object
    node: object


@dataclass
class PrintNode:
    expr: object


@dataclass
class ExpressionStatement:
    expr: object


@dataclass
class IfNode:
    cases: list
    else_body: object = None


@dataclass
class ProgramNode:
    statements: list
