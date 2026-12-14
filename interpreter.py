
# interpreter.py

from nodes import *

from lexer import (
    TT_PLUS,
    TT_MINUS,
    TT_MUL,
    TT_DIV,
    TT_FLOOR_DIV,
    TT_MOD,
    TT_POW,
    TT_EE,
    TT_NE,
    TT_GT,
    TT_LT,
    TT_GTE,
    TT_LTE,
    TT_AND,
    TT_OR,
    TT_NOT
)

from errors import RuntimeErrorNova


class Interpreter:

    def __init__(self):
        self.variables = {}

    def visit(self, node):

        if isinstance(node, ProgramNode):
            results = []

            for statement in node.statements:
                results.append(self.visit(statement))

            return results

        if isinstance(node, NumberNode):
            return node.value

        if isinstance(node, BooleanNode):
            return node.value

        if isinstance(node, VarAssignNode):
            value = self.visit(node.value)
            self.variables[node.name] = value
            return None

        if isinstance(node, VarAccessNode):
            if node.name not in self.variables:
                raise RuntimeErrorNova(
                    f"Undefined variable '{node.name}'"
                )

            return self.variables[node.name]

        if isinstance(node, UnaryOpNode):
            value = self.visit(node.node)

            if node.op.type == TT_MINUS:
                return -value

            if node.op.type == TT_PLUS:
                return +value

            if node.op.type == TT_NOT:
                if not isinstance(value, bool):
                    raise RuntimeErrorNova(
                        "'not' requires a Boolean value"
                    )

                return not value

        if isinstance(node, BinOpNode):

            left = self.visit(node.left)

            # Logical AND / OR with short-circuit evaluation
            if node.op.type in (TT_AND, TT_OR):

                if not isinstance(left, bool):
                    raise RuntimeErrorNova(
                        "Logical operators require Boolean values"
                    )

                if node.op.type == TT_AND and not left:
                    return False

                if node.op.type == TT_OR and left:
                    return True

                right = self.visit(node.right)

                if not isinstance(right, bool):
                    raise RuntimeErrorNova(
                        "Logical operators require Boolean values"
                    )

                if node.op.type == TT_AND:
                    return left and right

                return left or right

            right = self.visit(node.right)

            # Arithmetic operations
            if node.op.type == TT_PLUS:
                return left + right

            if node.op.type == TT_MINUS:
                return left - right

            if node.op.type == TT_MUL:
                return left * right

            if node.op.type in (
                TT_DIV,
                TT_FLOOR_DIV,
                TT_MOD
            ) and right == 0:
                raise RuntimeErrorNova("Division by zero")

            if node.op.type == TT_DIV:
                return left / right

            if node.op.type == TT_FLOOR_DIV:
                return left // right

            if node.op.type == TT_MOD:
                return left % right

            if node.op.type == TT_POW:
                return left ** right

            # Comparison operations
            if node.op.type == TT_EE:
                return left == right

            if node.op.type == TT_NE:
                return left != right

            if node.op.type == TT_GT:
                return left > right

            if node.op.type == TT_LT:
                return left < right

            if node.op.type == TT_GTE:
                return left >= right

            if node.op.type == TT_LTE:
                return left <= right

        if isinstance(node, IfNode):

            for condition, body in node.cases:

                result = self.visit(condition)

                if not isinstance(result, bool):
                    raise RuntimeErrorNova(
                        "If condition must evaluate to true or false"
                    )

                if result:
                    return self.visit(body)

            if node.else_body is not None:
                return self.visit(node.else_body)

            return None

        if isinstance(node, PrintNode):
            value = self.visit(node.expr)
            print(value)
            return None

        if isinstance(node, ExpressionStatement):
            return self.visit(node.expr)

        raise RuntimeErrorNova(
            f"Unknown syntax node: {type(node).__name__}"
        )
