from lexer.Lexer import *
from parser.Parser import Parser
from parser.AstPrinter import AstPrinter

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Testing single statement
sgl_stmts = 'x = 10 + 20\n'

# Testing multiple statements with various operations and a comment
mpl_stmts = '''x = 10 + 20
 y = x * 2 - 5  # This is a comment
 z = y != 15
 '''

stmts = [sgl_stmts, mpl_stmts]

# Debug code to print tokens
lexer = Lexer(stmts)
tokens = []
while True:
    token = lexer.nextToken()
    tokens.append(token)
    if token.type == TokenType.EOF:
        break
    print(f"Token: {token.type} - '{token.lexeme}'")

parsed_stmts = Parser.parseString(stmts)
printer = AstPrinter()
print("\nAST Structure:")
print(printer.print_ast(parsed_stmts))