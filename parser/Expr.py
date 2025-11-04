#from lexer.Token import *
#from .Parser import *

from dataclasses import dataclass
from .SealedClass import Sealed

class Expr(Sealed):
    __permits__ = ("Binary", "Variable", "IntLiteral")

@dataclass(frozen=True)
class Binary(Expr):
    lhs: Expr
    op: str
    rhs: Expr

@dataclass(frozen=True)
class Variable(Expr):
    name: str

@dataclass(frozen=True)
class IntLiteral(Expr):
    value: int