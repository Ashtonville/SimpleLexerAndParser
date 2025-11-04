from parser.ast_printer import AstPrinter
from parser.parser import Parser

from lexer.lexer import Lexer
from lexer.token_type import TokenType

# Statements are definied as ID ASSIGN expr NL

# Testing single statement
sgl_stmts = 'x = 10 + 20\n'

# Testing multiple statements with various operations and a comment
mpl_stmts = '''x = 10 + 20
y = x * 2 - 5  # This is a comment
z = y != 15
'''

TEST_INPUTS = [sgl_stmts, mpl_stmts]

# Function to debug tokens from the lexer
def debug_tokens(src: str): #noqa: D103
    print("Source:\n", src)
    lexer = Lexer(src)
    while True:
        token = lexer.next_token()
        print(f"Token: {token.type} - '{token.lexeme}'")
        if token.type == TokenType.EOF:
            break

# Function to parse source and print AST
def parse_and_print(src: str): #noqa: D103
    parsed = Parser.parse_string(src)
    printer = AstPrinter()
    print("\nAST Structure:")
    print(printer.print_ast(parsed))
    print("-" * 40)

if __name__ == "__main__": #noqa: D103
    for src in TEST_INPUTS:
        debug_tokens(src)
        parse_and_print(src)
