from enum import Enum, auto


class TokenType(Enum):
    """Enumeration of possible token types in the lexer."""

    ASSIGN = auto()
    NEQ = auto()
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    INT = auto()
    ID = auto()
    NL = auto()
    COMMENT = auto()
    WS = auto()
    EOF = auto()
    
ASSIGN, NEQ, PLUS, MINUS, MUL, DIV, INT, ID, NL, COMMENT, WS, EOF  = TokenType.ASSIGN, TokenType.NEQ, TokenType.PLUS, TokenType.MINUS, TokenType.MUL, TokenType.DIV, TokenType.INT, TokenType.ID, TokenType.NL, TokenType.COMMENT, TokenType.WS, TokenType.EOF