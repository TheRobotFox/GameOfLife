#!/bin/python3
import re
import sys


TOKEN_PATTERN = re.compile(
    r"""
    \s*(
        cons\.pair
        | true(?:\.\!)?
        | false(?:\.\!)?
        | nil(?:\.\!)?
        | [(),]
    )
    """,
    re.VERBOSE,
)


def tokenize(text: str) -> list[str]:
    tokens = []
    position = 0

    while position < len(text):
        match = TOKEN_PATTERN.match(text, position)

        if match is None:
            if text[position:].strip() == "":
                break

            context = text[position : position + 20]
            raise ValueError(
                f"Unexpected character at position {position}: {context!r}"
            )

        token = match.group(1)

        # Remove the optional ".!" marker.
        if token.endswith(".!"):
            token = token[:-2]

        tokens.append(token)
        position = match.end()

    return tokens


def parse_cons(text: str):
    tokens = tokenize(text)
    position = 0

    def expect(expected: str) -> None:
        nonlocal position

        if position >= len(tokens):
            raise ValueError(
                f"Expected {expected!r}, but reached the end of the input"
            )

        actual = tokens[position]

        if actual != expected:
            raise ValueError(
                f"Expected {expected!r}, found {actual!r} "
                f"at token {position}"
            )

        position += 1

    def parse_value():
        nonlocal position

        if position >= len(tokens):
            raise ValueError("Unexpected end of input")

        token = tokens[position]
        position += 1

        if token == "true":
            return True

        if token == "false":
            return False

        if token == "nil":
            return []

        if token == "cons.pair":
            expect("(")
            head = parse_value()
            expect(",")
            tail = parse_value()
            expect(")")

            if not isinstance(tail, list):
                raise ValueError(
                    "The second argument of cons.pair must be "
                    "another cons list or nil"
                )

            return [head] + tail

        raise ValueError(
            f"Unexpected token"
        )

    result = parse_value()
    return result


def display_grid(grid: list, number: int) -> None:
    expected_width = len(grid)

    print(f"Iteration {number}:")
    for row_number, row in enumerate(grid, start=1):
        print(" ".join("■" if value else "·" for value in row))


def display_grids(expression: str) -> None:
    grids = parse_cons(expression)
    for index, grid in enumerate(grids, start=1):
        if index > 1:
            print()
        display_grid(grid, index)

res = sys.stdin.read()
idxBeg = res.find("\n",res.find("simp full"))
idxEnd = res.find(":", idxBeg)
print(res[idxBeg:idxEnd])
display_grids(res[idxBeg:idxEnd])
