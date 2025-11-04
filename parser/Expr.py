from dataclasses import dataclass
from .sealed_class import Sealed


class Expr(Sealed):
    """Base class for all expression types."""

    __permits__ = ("Binary", "Variable", "IntLiteral")

@dataclass(frozen=True)
class Binary(Expr):
    """Binary expression with left-hand side, operator, and right-hand side."""

    lhs: Expr
    op: object
    rhs: Expr

    def accept(self, visitor: object) -> object:
        """Accept a visitor: try visit_Binary, then visit, else return None."""
        method = getattr(visitor, "visit_Binary", None) or getattr(visitor, "visit", None)
        if method:
            return method(self)
        return None

@dataclass(frozen=True)
class Variable(Expr):
    """Variable expression with a name."""

    name: str

    def accept(self, visitor: object) -> object:
        method = getattr(visitor, "visit_Variable", None) or getattr(visitor, "visit", None)
        if method:
            return method(self)
        return None

@dataclass(frozen=True)
class IntLiteral(Expr):
    """Integer literal expression with a value."""

    value: int

    def accept(self, visitor: object) -> object:
        method = getattr(visitor, "visit_IntLiteral", None) or getattr(visitor, "visit", None)
        if method:
            return method(self)
        return None
