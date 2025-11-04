from enum import Enum, auto


class TokenType(Enum):
    """Enumeration of possible token types in the lexer."""

    ASSIGN = auto()
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    INT = auto()
    ID = auto()
    NEQ = auto()
    NL = auto()
    COMMENT = auto()
    WS = auto()
    EOF = auto()

# module-level aliases for backward compatibility
ASSIGN = TokenType.ASSIGN
PLUS = TokenType.PLUS
MINUS = TokenType.MINUS
MUL = TokenType.MUL
DIV = TokenType.DIV
INT = TokenType.INT
ID = TokenType.ID
NEQ = TokenType.NEQ
NL = TokenType.NL
COMMENT = TokenType.COMMENT
WS = TokenType.WS
EOF = TokenType.EOF

__all__ = [
    "TokenType",
    "ASSIGN",
    "PLUS",
    "MINUS",
    "MUL",
    "DIV",
    "INT",
    "ID",
    "NEQ",
    "NL",
    "COMMENT",
    "WS",
    "EOF",
]
