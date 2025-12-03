from parser import VarDeclaration, Assignment, PrintStatement, IfStatement, WhileStatement, Number, Identifier, BinaryOp
from lexer import Lexer, TokenType
from parser import Parser

class SymbolTable:
    """Symbol table for tracking variable declarations and scopes"""
    def __init__(self):
        self.scopes = [{}]  # Stack of scopes, starting with global
        self.scope_level = 0
    
    def enter_scope(self):
        """Enter a new scope (e.g., for if/while blocks)"""
        self.scopes.append({})
        self.scope_level += 1
    
    def exit_scope(self):
        """Exit the current scope"""
        if self.scope_level > 0:
            self.scopes.pop()
            self.scope_level -= 1
    
    def declare(self, name, var_type, line):
        """Declare a new variable in the current scope"""
        current_scope = self.scopes[self.scope_level]
        if name in current_scope:
            raise SemanticError(f"Variable '{name}' already declared in this scope at line {line}")
        current_scope[name] = {'type': var_type, 'line': line}
    
    def lookup(self, name):
        """Look up a variable in all scopes (from innermost to outermost)"""
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None
    
    def __repr__(self):
        result = "Symbol Table:\n"
        for i, scope in enumerate(self.scopes):
            result += f"  Scope {i}: {scope}\n"
        return result

class SemanticError(Exception):
    pass

class SemanticAnalyzer:
    """Performs semantic analysis on the AST"""
    def __init__(self, ast):
        self.ast = ast
        self.symbol_table = SymbolTable()
        self.errors = []
    
    def analyze(self):
        """Perform semantic analysis on the entire program"""
        try:
            self.visit_program(self.ast)
            print("Semantic Analysis Completed Successfully!")
            print(self.symbol_table)
            return True
        except SemanticError as e:
            self.errors.append(str(e))
            print(f"Semantic Error: {e}")
            return False
    
    def visit_program(self, node):
        """Visit program node"""
        for statement in node.statements:
            self.visit_statement(statement)
    
    def visit_statement(self, node):
        """Visit a statement node"""
        if isinstance(node, VarDeclaration):
            return self.visit_var_declaration(node)
        elif isinstance(node, Assignment):
            return self.visit_assignment(node)
        elif isinstance(node, PrintStatement):
            return self.visit_print_statement(node)
        elif isinstance(node, IfStatement):
            return self.visit_if_statement(node)
        elif isinstance(node, WhileStatement):
            return self.visit_while_statement(node)
        else:
            raise SemanticError(f"Unknown statement type: {type(node)}")
    
    def visit_var_declaration(self, node):
        """Check variable declaration"""
        # Check if expression is valid
        expr_type = self.visit_expression(node.expression)
        
        # Declare the variable in symbol table
        self.symbol_table.declare(node.identifier, expr_type, line=0)
        
        return expr_type
    
    def visit_assignment(self, node):
        """Check assignment statement"""
        # Check if variable exists
        var_info = self.symbol_table.lookup(node.identifier)
        if var_info is None:
            raise SemanticError(f"Variable '{node.identifier}' used before declaration")
        
        # Check if expression is valid
        expr_type = self.visit_expression(node.expression)
        
        # Type checking (all variables are integers in this simple language)
        if expr_type != var_info['type']:
            raise SemanticError(f"Type mismatch in assignment to '{node.identifier}'")
        
        return expr_type
    
    def visit_print_statement(self, node):
        """Check print statement"""
        return self.visit_expression(node.expression)
    
    def visit_if_statement(self, node):
        """Check if statement"""
        # Check condition
        self.visit_expression(node.condition)
        
        # Enter new scope for if body
        self.symbol_table.enter_scope()
        for stmt in node.if_body:
            self.visit_statement(stmt)
        self.symbol_table.exit_scope()
        
        # Check else body if exists
        if node.else_body:
            self.symbol_table.enter_scope()
            for stmt in node.else_body:
                self.visit_statement(stmt)
            self.symbol_table.exit_scope()
    
    def visit_while_statement(self, node):
        """Check while statement"""
        # Check condition
        self.visit_expression(node.condition)
        
        # Enter new scope for while body
        self.symbol_table.enter_scope()
        for stmt in node.body:
            self.visit_statement(stmt)
        self.symbol_table.exit_scope()
    
    def visit_expression(self, node):
        """Visit an expression and return its type"""
        if isinstance(node, Number):
            return 'int'
        elif isinstance(node, Identifier):
            var_info = self.symbol_table.lookup(node.name)
            if var_info is None:
                raise SemanticError(f"Variable '{node.name}' used before declaration")
            return var_info['type']
        elif isinstance(node, BinaryOp):
            left_type = self.visit_expression(node.left)
            right_type = self.visit_expression(node.right)
            
            # Type checking for binary operations
            if left_type != right_type:
                raise SemanticError(f"Type mismatch in binary operation: {left_type} {node.operator} {right_type}")
            
            # Comparison operators return boolean (represented as int)
            if node.operator in ['==', '!=', '<', '>']:
                return 'int'  # In this simple language, booleans are ints
            
            return left_type
        else:
            raise SemanticError(f"Unknown expression type: {type(node)}")

# Test the semantic analyzer
if __name__ == "__main__":
    from lexer import Lexer
    from parser import Parser
    
    code = """
    var x = 10
    var y = 20
    var result = x + y * 2
    print result
    """
    
    # Lexical Analysis
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    
    # Syntax Analysis
    parser = Parser(tokens)
    ast = parser.parse()
    
    # Semantic Analysis
    analyzer = SemanticAnalyzer(ast)
    analyzer.analyze()
    
    print("\n--- Testing Error Detection ---")
    
    # Test with undeclared variable
    error_code = """
    var x = 10
    print y
    """
    
    lexer = Lexer(error_code)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    analyzer = SemanticAnalyzer(ast)
    analyzer.analyze()