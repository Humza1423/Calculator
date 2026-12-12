"""A two-stack calculator for decimal arithmetic."""

import operator
import re

NUMBER = re.compile(r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "pos": 3}
BINARY = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def tokenize(expression: str):
    tokens = []
    i = 0
    while i < len(expression):
        char = expression[i]
        if char.isspace():
            i += 1
        elif char in "+-*/()":
            tokens.append(char)
            i += 1
        elif match := NUMBER.match(expression, i):
            tokens.append(match.group())
            i = match.end()
        else:
            raise ValueError(f"Unexpected character {char!r} at column {i + 1}")
    return tokens


def apply_operator(operators, values):
    op = operators.pop()
    if op in ("pos", "neg"):
        if op == "neg":
            values[-1] = -values[-1]
    else:
        right = values.pop()
        values[-1] = BINARY[op](values[-1], right)


def evaluate(tokens):
    values, operators = [], []
    need_value = True
    for index, token in enumerate(tokens, 1):
        if need_value:
            if token in ("+", "-"):
                # Keep consecutive prefix signs right-associative.
                operators.append("neg" if token == "-" else "pos")
            elif token == "(":
                operators.append(token)
            elif NUMBER.fullmatch(token) or (
                token.startswith("-") and NUMBER.fullmatch(token[1:])
            ):
                values.append(float(token))
                need_value = False
            else:
                raise ValueError(f"Expected a number or '(' at token {index}")
        elif token in BINARY:
            while operators and PRECEDENCE.get(operators[-1], 0) >= PRECEDENCE[token]:
                apply_operator(operators, values)
            operators.append(token)
            need_value = True
        elif token == ")":
            while operators and operators[-1] != "(":
                apply_operator(operators, values)
            if not operators:
                raise ValueError(f"Unmatched ')' at token {index}")
            operators.pop()
        else:
            raise ValueError(f"Expected an operator at token {index}")

    if need_value:
        raise ValueError("Expected a number or '(' at end of expression")
    if "(" in operators:
        raise ValueError("Unclosed '('")
    while operators:
        apply_operator(operators, values)
    return values[0]


def calculate(expr):
    return evaluate(tokenize(expr))


if __name__ == "__main__":
    print(calculate("(4 * 3)/(-2 + 2 * 2)"))
