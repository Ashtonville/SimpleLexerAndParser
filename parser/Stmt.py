from dataclasses import dataclass
from .sealed_class import Sealed
from .expr import Expr


class Stmt(Sealed):
    """Base class for all statement types."""

    __permits__ = ("AssignStmt",)

@dataclass(frozen=True)
class AssignStmt(Stmt):
    """Assignment statement class with variable name and expression."""

    var: str
    expr: Expr

    def accept(self, visitor: object) -> object:
        method = getattr(visitor, "visit_AssignStmt", None) or getattr(visitor, "visit", None)
        if method:
            return method(self)
        return None
