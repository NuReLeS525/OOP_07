import ast
import operator as op
from dataclasses import dataclass

_ALLOWED_BINOPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
}

_ALLOWED_UNARYOPS = {
    ast.UAdd: op.pos,
    ast.USub: op.neg,
}


def _safe_eval(expr: str) -> float:
    if not expr.strip():
        raise ValueError("Empty")

    node = ast.parse(expr, mode="eval")

    def _eval(n):
        if isinstance(n, ast.Expression):
            return _eval(n.body)

        if isinstance(n, ast.Constant):
            return float(n.value)

        if isinstance(n, ast.BinOp):
            left = _eval(n.left)
            right = _eval(n.right)
            return _ALLOWED_BINOPS[type(n.op)](left, right)

        if isinstance(n, ast.UnaryOp):
            return _ALLOWED_UNARYOPS[type(n.op)](_eval(n.operand))

        raise ValueError("Invalid")

    return _eval(node)


@dataclass
class Calculator:
    expression: str = ""

    def add(self, char: str):
        self.expression += char

    def remove_last(self):
        self.expression = self.expression[:-1]

    def clear(self):
        self.expression = ""

    def calculate(self):
        try:
            result = _safe_eval(self.expression)

            if abs(result - round(result)) < 1e-12:
                return int(round(result))

            return result

        except ZeroDivisionError:
            return "Error: division by zero"
        except Exception:
            return "Error"

    def get_expression(self):
        return self.expression