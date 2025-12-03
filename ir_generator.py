from parser import VarDeclaration, Assignment, PrintStatement, IfStatement, WhileStatement, Number, Identifier, BinaryOp
from lexer import Lexer, TokenType
from parser import Parser

class TACInstruction:
    """Represents a three-address code instruction"""
    def __init__(self, op, arg1=None, arg2=None, result=None):
        self.op = op        # Operation
        self.arg1 = arg1    # First argument
        self.arg2 = arg2    # Second argument
        self.result = result # Result
    
    def __repr__(self):
        if self.op == 'ASSIGN':
            return f"{self.result} = {self.arg1}"
        elif self.op in ['ADD', 'SUB', 'MUL', 'DIV', 'EQ', 'NE', 'LT', 'GT']:
            return f"{self.result} = {self.arg1} {self.op} {self.arg2}"
        elif self.op == 'PRINT':
            return f"PRINT {self.arg1}"
        elif self.op == 'LABEL':
            return f"{self.result}:"
        elif self.op == 'GOTO':
            return f"GOTO {self.result}"
        elif self.op == 'IF_FALSE':
            return f"IF_FALSE {self.arg1} GOTO {self.result}"
        else:
            return f"{self.op} {self.arg1} {self.arg2} {self.result}"

class IntermediateCodeGenerator:
    """Generates three-address code from AST"""
    def __init__(self, ast):
        self.ast = ast
        self.instructions = []
        self.temp_counter = 0
        self.label_counter = 0
    
    def new_temp(self):
        """Generate a new temporary variable"""
        temp = f"t{self.temp_counter}"
        self.temp_counter += 1
        return temp
    
    def new_label(self):
        """Generate a new label"""
        label = f"L{self.label_counter}"
        self.label_counter += 1
        return label
    
    def emit(self, op, arg1=None, arg2=None, result=None):
        """Emit a three-address code instruction"""
        instruction = TACInstruction(op, arg1, arg2, result)
        self.instructions.append(instruction)
        return instruction
    
    def generate(self):
        """Generate intermediate code for the entire program"""
        self.visit_program(self.ast)
        return self.instructions
    
    def visit_program(self, node):
        """Generate code for program"""
        for statement in node.statements:
            self.visit_statement(statement)
    
    def visit_statement(self, node):
        """Generate code for a statement"""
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
    
    def visit_var_declaration(self, node):
        """Generate code for variable declaration"""
        expr_result = self.visit_expression(node.expression)
        self.emit('ASSIGN', expr_result, None, node.identifier)
    
    def visit_assignment(self, node):
        """Generate code for assignment"""
        expr_result = self.visit_expression(node.expression)
        self.emit('ASSIGN', expr_result, None, node.identifier)
    
    def visit_print_statement(self, node):
        """Generate code for print statement"""
        expr_result = self.visit_expression(node.expression)
        self.emit('PRINT', expr_result)
    
    def visit_if_statement(self, node):
        """Generate code for if statement"""
        # Evaluate condition
        cond_result = self.visit_expression(node.condition)
        
        # Create labels
        else_label = self.new_label()
        end_label = self.new_label()
        
        # If condition is false, jump to else
        self.emit('IF_FALSE', cond_result, None, else_label)
        
        # Generate code for if body
        for stmt in node.if_body:
            self.visit_statement(stmt)
        
        # Jump to end after if body
        self.emit('GOTO', None, None, end_label)
        
        # Else label
        self.emit('LABEL', None, None, else_label)
        
        # Generate code for else body if exists
        if node.else_body:
            for stmt in node.else_body:
                self.visit_statement(stmt)
        
        # End label
        self.emit('LABEL', None, None, end_label)
    
    def visit_while_statement(self, node):
        """Generate code for while statement"""
        # Create labels
        start_label = self.new_label()
        end_label = self.new_label()
        
        # Start label
        self.emit('LABEL', None, None, start_label)
        
        # Evaluate condition
        cond_result = self.visit_expression(node.condition)
        
        # If condition is false, jump to end
        self.emit('IF_FALSE', cond_result, None, end_label)
        
        # Generate code for body
        for stmt in node.body:
            self.visit_statement(stmt)
        
        # Jump back to start
        self.emit('GOTO', None, None, start_label)
        
        # End label
        self.emit('LABEL', None, None, end_label)
    
    def visit_expression(self, node):
        """Generate code for expression and return result variable"""
        if isinstance(node, Number):
            return str(node.value)
        
        elif isinstance(node, Identifier):
            return node.name
        
        elif isinstance(node, BinaryOp):
            left = self.visit_expression(node.left)
            right = self.visit_expression(node.right)
            
            # Map operators to TAC operations
            op_map = {
                '+': 'ADD',
                '-': 'SUB',
                '*': 'MUL',
                '/': 'DIV',
                '==': 'EQ',
                '!=': 'NE',
                '<': 'LT',
                '>': 'GT'
            }
            
            op = op_map.get(node.operator, node.operator)
            temp = self.new_temp()
            self.emit(op, left, right, temp)
            return temp
    
    def print_code(self):
        """Print the generated three-address code"""
        print("Three-Address Code:")
        print("-" * 40)
        for i, instruction in enumerate(self.instructions):
            print(f"{i:3d}: {instruction}")

# Test the IR generator
if __name__ == "__main__":
    from lexer import Lexer
    from parser import Parser
    
    code = """
    var x = 10
    var y = 20
    var result = x + y * 2
    print result
    
    if x < y {
        print x
    } else {
        print y
    }
    """
    
    # Lexical Analysis
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    
    # Syntax Analysis
    parser = Parser(tokens)
    ast = parser.parse()
    
    # Intermediate Code Generation
    ir_gen = IntermediateCodeGenerator(ast)
    instructions = ir_gen.generate()
    ir_gen.print_code()