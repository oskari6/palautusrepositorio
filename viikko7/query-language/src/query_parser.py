"""Parser for the small player query language."""

import re

from matchers import And, HasAtLeast, HasFewerThan, Or, PlaysIn


_TOKEN = re.compile(r"\s*(>=|<|=|\(|\)|[A-Za-z_][A-Za-z0-9_]*|[0-9]+)")


def _tokenize(query):
    tokens = []
    position = 0
    while position < len(query):
        if query[position:].isspace():
            break
        match = _TOKEN.match(query, position)
        if match is None:
            raise ValueError(f"Invalid query syntax at position {position}")
        tokens.append(match.group(1))
        position = match.end()
    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]

    def _take(self, expected=None):
        token = self._peek()
        if token is None or (expected is not None and token != expected):
            wanted = f" {expected!r}" if expected is not None else ""
            raise ValueError(f"Expected{wanted} in query")
        self._position += 1
        return token

    def parse(self):
        if not self._tokens:
            raise ValueError("Query cannot be empty")
        matcher = self._parse_or()
        if self._peek() is not None:
            raise ValueError(f"Unexpected token {self._peek()!r}")
        return matcher

    def _parse_or(self):
        matchers = [self._parse_and()]
        while self._peek() == "or":
            self._take("or")
            matchers.append(self._parse_and())
        return matchers[0] if len(matchers) == 1 else Or(*matchers)

    def _parse_and(self):
        matchers = [self._parse_condition()]
        while self._peek() == "and":
            self._take("and")
            matchers.append(self._parse_condition())
        return matchers[0] if len(matchers) == 1 else And(*matchers)

    def _parse_condition(self):
        attribute = self._take()
        operator = self._take()

        if attribute == "team":
            if operator != "=":
                raise ValueError("team condition must use '='")
            return PlaysIn(self._take())

        if operator not in (">=", "<"):
            raise ValueError("Numeric conditions must use '>=' or '<'")
        value_token = self._take()
        if not value_token.isdigit():
            raise ValueError("Expected a number in numeric condition")
        value = int(value_token)
        if operator == ">=":
            return HasAtLeast(value, attribute)
        return HasFewerThan(value, attribute)


def parse(query):
    """Convert a query string into a matcher accepted by Statistics.matches."""
    return _Parser(_tokenize(query)).parse()
