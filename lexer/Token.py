from .TokenType import *

class Token():
    """A class representing a token in the lexer.
    
    Attributes:
        type (TokenType): Type of the token.
        lexeme (str): The corresponding lexeme.

    """
    
    def __init__(self, type: TokenType, lexeme: str):
        self.type = type
        self.lexeme = lexeme

    def lexeme(self):
        return self.lexeme
    
    def type(self):
        return self.type