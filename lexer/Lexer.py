from .string_builder import StringBuilder
from .token import Token
from .token_type import ASSIGN, EOF, ID, INT, MINUS, MUL, NEQ, NL, PLUS


class Lexer:
    """A simple lexer for tokenizing input source code.

    Attributes:
        src (str): The input string to be tokenized.
        index (int): The current index in the input string.

    """

    #Initialize Lexer with empty input string and index 0
    def __init__(self, src: str):
        """Initialize Lexer with empty input string and index 0."""
        self.__src = src
        self.__index = 0

    #Iterates through the source and returns the next token
    def next_token(self):
        """Iterates through the source and returns the next token."""
        self.__gobble_whitespace_and_comments()

        if (not self.__eof()):
            c = self.__consume()
            return self.__is_token_type(c)
        return Token(EOF, "<EOF>")

    #Determines the token type based on the current character
    def __is_token_type(self, c: str) -> Token:
        match(c):
            case '\n':
                return Token(NL, "\\n")
            case '=':
                return Token(ASSIGN, "=")
            case '!':
                self.__match("=")
                return Token(NEQ, "!=")
            case '+':
                return Token(PLUS, "+")
            case '-':
                return Token(MINUS, "-")
            case '*':
                return Token(MUL, "*")
            case _:
                if (c.isdigit()):
                    return Token(INT, c + self.__read_while(self.__is_digit))
                if (c.isalpha()):
                    return Token(ID, c + self.__read_while(self.__is_alpha))
                raise ValueError("Unexpected character: " + f"{c}!")

    #Checks if character is a digit
    def __is_digit(self, c: str):
        return c.isdigit()

    #Checks if character is an alphabet letter
    def __is_alpha(self, c: str):
        return c.isalpha()

    #Checks if the end of the input string is reached
    def __eof(self) -> bool:
        return self.__index >= len(self.__src)

    #Peeks at the current character without consuming it
    def __peek(self) -> str:
        """Peeks at the current character without consuming it."""
        if (self.__eof()):
            return "<EOF>"
        return self.__src[self.__index]

    #Checks if the current character matches the expected character
    def __does_peek_equal_expected(self, expected: str) -> bool:
        return self.__peek() == expected

    #Consumes the current character and advances the index
    def __consume(self) -> str:
        if self.__eof():
            return '\0'
        ch = self.__src[self.__index]
        self.__index += 1
        return ch

    #Matches the current character with the expected character
    def __match(self, expected: str) -> str:
        if (self.__does_peek_equal_expected(expected)):
            return self.__consume()
        else:
            raise ValueError(
                f"Unexpected character {self.__peek()} expected {expected}!"
            )

    #Gobbles whitespace and comments from the input source
    def __gobble_whitespace_and_comments(self) -> None:
        """Gobbles whitespace and comments from the input source."""
        while(not self.__eof()): #gobble as long as eof of string is not reached
            match(self.__peek()):
                case '#':
                    self.__skip_comments()
                case ' ' | '\t':
                    self.__skip_whitespace()
                case _:
                    return

    #Reads characters while the predicate is true
    def __read_while(self, predicate) -> str:
        sb = StringBuilder()
        while(not self.__eof() and predicate(self.__peek())):
            sb.append(self.__consume())
        return sb.__str__()

    #Skips comments in the input source
    def __skip_comments(self) -> None:
        self.__read_while(lambda c: c != '\n')

    #Skips whitespace in the input source
    def __skip_whitespace(self) -> None:
        self.__read_while(lambda c: c == ' ' or c == '\t')
