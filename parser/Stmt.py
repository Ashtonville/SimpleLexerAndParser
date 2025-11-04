from lexer.Token import *
from .Parser import *

from dataclasses import dataclass
from .SealedClass import Sealed
from .Expr import Expr

class Stmt(Sealed):
    __permits__ = ("AssignStmt",)

@dataclass(frozen=True)
class AssignStmt(Stmt):
    var: str
    expr: Expr