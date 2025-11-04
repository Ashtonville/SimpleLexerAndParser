from .token_type import TokenType


class Token:
    """A class representing a token.

    Attributes:
        type (TokenType): Type of the token.
        lexeme (str): The actual text of the token.
    """

    def __init__(self, type: TokenType, lexeme: str):
        """Initialize a new token.

        Args:
            type: The TokenType of the token.
            lexeme: The text content of the token.
        """
        self.type = type
        self.lexeme = lexeme

    def get_lexeme(self) -> str:
        """Return the token's lexeme."""
        return self.lexeme

    def get_type(self) -> TokenType:
        """Return the token's type."""
        return self.type
