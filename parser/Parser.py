from lexer.Lexer import *
from lexer.Token import *
from lexer.TokenType import *
from typing import List, Any
from .Stmt import *
from .Expr import *

class Parser:
    
    def __init__(self, lexer: Lexer):
        self.lexer = lexer
        self.lookahead = self.lexer.nextToken()

    def __program(self) -> List[Stmt]:
        stmts: List[Stmt] = []
        while not self.__eof():
            stmts.append(self.__stmt())
        self.__match(EOF)
        return stmts

    @staticmethod
    def parseString(src: str) -> List[Stmt]:
        out = Lexer(src)
        print(out)
        return Parser(Lexer(src)).__program()
    
    def __stmt(self) -> Stmt:
        return self.__assign()

    def __assign(self) -> AssignStmt:
        name = self.__match(ID).lexeme
        self.__match(ASSIGN)
        e = self.__expr()
        self.__match(NL)

        return AssignStmt(var=name, expr=e)
    
    def __expr(self) -> Expr:
        lhs = self.__addition()

        if (self.__peek() == NEQ):
            op = self.__consume()
            rhs = self.__addition()

            return Binary(lhs=lhs, op=op, rhs=rhs)
        
        return lhs
    
    def __addition(self) -> Any:
        # parse multiplicative first (handles * /), then handle +/-
        lhs = self.__multiplication()

        while self.__peek() in (PLUS, MINUS):
            op = self.__consume()
            rhs = self.__multiplication()
            lhs = Binary(lhs=lhs, op=op, rhs=rhs)

        return lhs

    def __multiplication(self) -> Any:
        # parse primaries and handle * and / left-associatively
        lhs = self.__primary()

        while self.__peek() in (MUL, DIV):
            op = self.__consume()
            rhs = self.__primary()
            lhs = Binary(lhs=lhs, op=op, rhs=rhs)

        return lhs

    #def __primary(self):
    #    match(self.__peek()):
    #        case TokenType.ID:
    #            return Variable(name=str(self.lookahead.lexeme))
    #        case TokenType.INT:
    #            return IntLiteral(value=int(self.lookahead.lexeme))
    #        case _:
    #            raise Exception("Unexpected token: " + str(self.lookahead))
            
    def __primary(self):
    # consume the current token and build node from it
        tok = self.__consume()
        if tok.type == ID:
            return Variable(name=str(tok.lexeme))
        elif tok.type == INT:
            return IntLiteral(value=int(tok.lexeme))
        else:
            raise Exception("Unexpected token: " + str(tok))
    
    def __eof(self) -> bool:
        return self.lookahead.type == EOF
    
    def __peek(self) -> TokenType:
        return self.lookahead.type
    
    def __doesPeekEqualType(self, expected: TokenType) -> bool:
        return self.__peek() == expected

    def __consume(self) -> Token:
        tok = self.lookahead
        self.lookahead = self.lexer.nextToken()
        return tok
        
    def __match(self, type: TokenType) -> Token:
        if self.__doesPeekEqualType(type):
            return self.__consume()
        else:
            raise Exception("Lookahead " + str(self.lookahead.type) + " does not match " + str(type))