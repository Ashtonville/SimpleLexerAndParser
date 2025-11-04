from lexer.Lexer import Lexer
from lexer.TokenType import TokenType
from parser.Parser import Parser
from parser.AstPrinter import AstPrinter

# Statements are definied as ID ASSIGN expr NL

# Testing single statement
sgl_stmts = 'x = 10 + 20\n'

# Testing multiple statements with various operations and a comment
mpl_stmts = '''x = 10 + 20
y = x * 2 - 5  # This is a comment
z = y != 15
'''

TEST_INPUTS = [sgl_stmts, mpl_stmts]

def debug_tokens(src: str):
    print("Source:\n", src)
    lexer = Lexer(src)
    while True:
        token = lexer.nextToken()
        print(f"Token: {token.type} - '{token.lexeme}'")
        if token.type == TokenType.EOF:
            break

def parse_and_print(src: str):
    parsed = Parser.parseString(src)
    printer = AstPrinter()
    print("\nAST Structure:")
    print(printer.print_ast(parsed))
    print("-" * 40)

if __name__ == "__main__":
    for src in TEST_INPUTS:
        debug_tokens(src)
        parse_and_print(src)