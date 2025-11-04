from typing import Any

from lexer.lexer import Lexer
from lexer.token import Token
from lexer.token_type import (
    ASSIGN,
    DIV,
    EOF,
    ID,
    INT,
    MINUS,
    MUL,
    NEQ,
    NL,
    PLUS,
    TokenType,
)

from .expr import Binary, Expr, IntLiteral, Variable
from .stmt import AssignStmt, Stmt


class Parser:
    """A recursive descent parser for a simple programming language."""

    #Initialize Parser with a Lexer and get the first lookahead token
    def __init__(self, lexer: Lexer):
        """Initialize Parser with a Lexer and get first lookahead token."""
        self.lexer = lexer
        self.lookahead = self.lexer.next_token()

    #Parse the entire program and return a list of statements
    def __program(self) -> list[Stmt]:
        stmts: list[Stmt] = []
        while not self.__eof():
            stmts.append(self.__stmt())
        self.__match(EOF)
        return stmts

    #Static method to parse a string input and return the list of statements
    @staticmethod
    def parse_string(src: str) -> list[Stmt]:
        """Parse source code into statements.

        Args:
            src (str): Source code to parse

        Returns:
            list[Stmt]: List of parsed statements
        """
        return Parser(Lexer(src)).__program()

    #Parse a single statement
    def __stmt(self) -> Stmt:
        return self.__assign()

    #Parse assignment statement
    def __assign(self) -> AssignStmt:
        name = self.__match(ID).lexeme
        self.__match(ASSIGN)
        e = self.__expr()
        self.__match(NL)

        return AssignStmt(var=name, expr=e)

    #Parse expression
    def __expr(self) -> Expr:
        lhs = self.__addition()

        if (self.__peek() == NEQ):
            op = self.__consume()
            rhs = self.__addition()

            return Binary(lhs=lhs, op=op, rhs=rhs)

        return lhs

    #Parse multiplicative first (handles * /), then handle +/-
    def __addition(self) -> Any:
        lhs = self.__multiplication()

        while self.__peek() in (PLUS, MINUS):
            op = self.__consume()
            rhs = self.__multiplication()
            lhs = Binary(lhs=lhs, op=op, rhs=rhs)

        return lhs

    #Parse primaries and handle * and / left-associatively
    def __multiplication(self) -> Any:
        lhs = self.__primary()

        while self.__peek() in (MUL, DIV):
            op = self.__consume()
            rhs = self.__primary()
            lhs = Binary(lhs=lhs, op=op, rhs=rhs)

        return lhs

    #Consume the current token and build node from it
    def __primary(self):
        tok = self.__consume()
        if tok.type == ID:
            return Variable(name=str(tok.lexeme))
        elif tok.type == INT:
            return IntLiteral(value=int(tok.lexeme))
        else:
            raise Exception("Unexpected token: " + str(tok))

    #Checks if the end of the input has been reached
    def __eof(self) -> bool:
        return self.lookahead.type == EOF

    #Returns the type of the current lookahead token
    def __peek(self) -> TokenType:
        return self.lookahead.type

    #Checks if the lookahead token type matches the expected type
    def __does_peek_equal_type(self, expected: TokenType) -> bool:
        return self.__peek() == expected

    #Consumes the current lookahead token and advances to the next token
    def __consume(self) -> Token:
        tok = self.lookahead
        self.lookahead = self.lexer.next_token()
        return tok

    #Matches the current lookahead token with the expected type
    def __match(self, type: TokenType) -> Token:
        if self.__does_peek_equal_type(type):
            return self.__consume()
        else:
            raise Exception(
            f"Lookahead {self.lookahead.type} does not match {type}"
        )
