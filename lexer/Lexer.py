from .Token import *
from .StringBuilder import StringBuilder

class Lexer():
    """A simple lexer for tokenizing input source code.
    
    Attributes:
        src (str): The input string to be tokenized.
        index (int): The current index in the input string.
    
    """

    def __init__(self, src: str): #Initialize Lexer with empty input string and index 0
        self.__src = src
        self.__index = 0


    def nextToken(self): #Iterates through the source and returns the next token
        self.__gobbleWhiteSpaceAndComments()

        if (not self.__eof()):
            c = self.__consume()
            return self.__isTokenType(c)
        return Token(EOF, "<EOF>")

    def __isTokenType(self, c: str) -> Token:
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
                    return Token(INT, c + self.__readWhile(self.__isDigit))
                if (c.isalpha()):
                    return Token(ID, c + self.__readWhile(self.__isAlpha))
                raise ValueError("Unexpected character: " + f"{c}!")
            
    def __isDigit(self, c: str):
        return c.isdigit()
    
    def __isAlpha(self, c: str):
        return c.isalpha()

    def __eof(self) -> bool:
        return self.__index >= len(self.__src)

    def __peek(self) -> str:
        """Peeks at the current character without consuming it."""
        if (self.__eof()):
            return "<EOF>" #if end of string reached return EOF token
        return self.__src[self.__index] #else return current character
    
    def __doesPeekEqualExpected(self, expected: str) -> bool:
        return self.__peek() == expected
    
    def __consume(self) -> str:
        if self.__eof():
            return '\0'
        ch = self.__src[self.__index]
        self.__index += 1
        return ch
    
    def __match(self, expected: str) -> str:
        if (self.__doesPeekEqualExpected(expected)):
            return self.__consume()
        else:
            raise ValueError(f"Unexpected character {self.__peek()} expected {expected}!")
        
    def __gobbleWhiteSpaceAndComments(self) -> None:
        """Gobbles whitespace and comments from the input source."""
        while(not self.__eof()): #gobble as long as eof of string is not reached
            match(self.__peek()):
                case '#':
                    self.__skipComments()
                case ' ' | '\t':
                    self.__skipWhiteSpace()
                case _:
                    return    

    def __readWhile(self, predicate) -> str:
        sb = StringBuilder()
        while(not self.__eof() and predicate(self.__peek())):
            sb.append(self.__consume())
        return sb.__str__()

    def __skipComments(self) -> None:
        self.__readWhile(lambda c: c != '\n')

    def __skipWhiteSpace(self) -> None:
        self.__readWhile(lambda c: c == ' ' or c == '\t')