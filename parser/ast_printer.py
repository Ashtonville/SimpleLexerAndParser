from .expr import Binary, IntLiteral, Variable
from .stmt import AssignStmt


class AstPrinter:
    """A class to print the Abstract Syntax Tree (AST) in a readable format."""

    def __init__(self, indent_size: int = 2):
        """Initialize the AST printer with a specified indentation size."""
        self.indent_size = indent_size

    def print_ast(self, stmts):
        """Print the entire AST consisting of a list of statements."""
        return "\n".join(self.print_stmt(s, 0) for s in stmts)

    def print_stmt(self, stmt, indent: int = 0):
        """Recursively print statements with indentation."""
        if isinstance(stmt, AssignStmt):
            header = self._indent(f"Assign {stmt.var} =", indent)
            body = self.print_expr(stmt.expr, indent + self.indent_size)
            return header + "\n" + body
        return self._indent("Unknown Statement", indent)

    def print_expr(self, expr, indent: int = 0):
        """Recursively print expressions with indentation."""
        if isinstance(expr, IntLiteral):
            return self._indent(f"Int({expr.value})", indent)
        if isinstance(expr, Variable):
            return self._indent(f"Var({expr.name})", indent)
        if isinstance(expr, Binary):
            head = self._indent(f"Binary({expr.op.lexeme})", indent)
            left = self.print_expr(expr.lhs, indent + self.indent_size)
            right = self.print_expr(expr.rhs, indent + self.indent_size)
            return "\n".join([head, left, right])
        return self._indent("Unknown Expression", indent)

    def _indent(self, text: str, indent: int):
        """Helper method to indent text by a given number of spaces."""
        return " " * indent + text
