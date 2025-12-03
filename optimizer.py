from ir_generator import IntermediateCodeGenerator, TACInstruction



class Optimizer:
    """Performs basic optimizations on three-address code"""
    def __init__(self, instructions):
        self.instructions = instructions
        self.optimized_instructions = []
    
    def optimize(self):
        """Apply all optimization passes"""
        # Copy original instructions
        self.optimized_instructions = self.instructions.copy()
        
        print("Original Code:")
        self.print_instructions(self.optimized_instructions)
        
        # Apply optimizations
        self.constant_folding()
        self.dead_code_elimination()
        
        print("\nOptimized Code:")
        self.print_instructions(self.optimized_instructions)
        
        return self.optimized_instructions
    
    def constant_folding(self):
        """Fold constant expressions at compile time"""
        print("\n--- Applying Constant Folding ---")
        new_instructions = []
        constants = {}  # Track constant values (only for temps and never-modified vars)
        modified_vars = set()  # Track variables that get modified
        
        # First pass: identify which variables get modified
        for instr in self.optimized_instructions:
            if instr.op == 'ASSIGN' and not instr.result.startswith('t'):
                # A user variable is being modified
                modified_vars.add(instr.result)
        
        for instr in self.optimized_instructions:
            # Track constant assignments ONLY for temporaries or never-modified variables
            if instr.op == 'ASSIGN':
                if self.is_literal(instr.arg1):
                    # Only track as constant if it's a temp or never modified
                    if instr.result.startswith('t') or instr.result not in modified_vars:
                        constants[instr.result] = int(instr.arg1)
                    new_instructions.append(instr)
                else:
                    # Variable is no longer constant (or involves other variables)
                    if instr.result in constants:
                        del constants[instr.result]
                    new_instructions.append(instr)
            
            # Fold arithmetic operations ONLY if BOTH operands are LITERALS
            elif instr.op in ['ADD', 'SUB', 'MUL', 'DIV']:
                # Only fold if both operands are literal numbers (not variables)
                if self.is_literal(instr.arg1) and self.is_literal(instr.arg2):
                    val1 = int(instr.arg1)
                    val2 = int(instr.arg2)
                    
                    # Compute the result
                    if instr.op == 'ADD':
                        result = val1 + val2
                    elif instr.op == 'SUB':
                        result = val1 - val2
                    elif instr.op == 'MUL':
                        result = val1 * val2
                    elif instr.op == 'DIV':
                        result = val1 // val2 if val2 != 0 else 0
                    
                    # Replace with constant assignment
                    new_instr = TACInstruction('ASSIGN', str(result), None, instr.result)
                    new_instructions.append(new_instr)
                    constants[instr.result] = result
                    print(f"  Folded: {instr} -> {new_instr}")
                else:
                    new_instructions.append(instr)
                    # Remove from constants if it depends on variables
                    if instr.result in constants:
                        del constants[instr.result]
            
            # Fold comparison operations ONLY if BOTH operands are LITERALS
            elif instr.op in ['EQ', 'NE', 'LT', 'GT']:
                if self.is_literal(instr.arg1) and self.is_literal(instr.arg2):
                    val1 = int(instr.arg1)
                    val2 = int(instr.arg2)
                    
                    if instr.op == 'EQ':
                        result = 1 if val1 == val2 else 0
                    elif instr.op == 'NE':
                        result = 1 if val1 != val2 else 0
                    elif instr.op == 'LT':
                        result = 1 if val1 < val2 else 0
                    elif instr.op == 'GT':
                        result = 1 if val1 > val2 else 0
                    
                    new_instr = TACInstruction('ASSIGN', str(result), None, instr.result)
                    new_instructions.append(new_instr)
                    constants[instr.result] = result
                    print(f"  Folded: {instr} -> {new_instr}")
                else:
                    new_instructions.append(instr)
            
            else:
                new_instructions.append(instr)
        
        self.optimized_instructions = new_instructions
    
    def dead_code_elimination(self):
        """Remove dead code (unused temporary variables)"""
        print("\n--- Applying Dead Code Elimination ---")
        
        # Find all used variables
        used_vars = set()
        for instr in self.optimized_instructions:
            if instr.op != 'LABEL':
                if instr.arg1 and not self.is_literal(instr.arg1):
                    used_vars.add(instr.arg1)
                if instr.arg2 and not self.is_literal(instr.arg2):
                    used_vars.add(instr.arg2)
        
        # Remove instructions that assign to unused temporaries
        new_instructions = []
        for instr in self.optimized_instructions:
            if instr.op in ['ADD', 'SUB', 'MUL', 'DIV', 'EQ', 'NE', 'LT', 'GT', 'ASSIGN']:
                if instr.result.startswith('t') and instr.result not in used_vars:
                    print(f"  Removed dead code: {instr}")
                    continue
            new_instructions.append(instr)
        
        self.optimized_instructions = new_instructions
    
    def is_constant(self, value, constants):
        """Check if a value is a constant"""
        return self.is_literal(value) or value in constants
    
    def is_literal(self, value):
        """Check if a string represents a literal number (not a variable)"""
        if value is None:
            return False
        try:
            int(value)
            return True
        except (ValueError, TypeError):
            return False
    
    def print_instructions(self, instructions):
        """Print a list of instructions"""
        for i, instr in enumerate(instructions):
            print(f"{i:3d}: {instr}")

# Test the optimizer
if __name__ == "__main__":
    from lexer import Lexer
    from parser import Parser
    from ir_generator import IntermediateCodeGenerator, TACInstruction
    
    code = """
    var x = 5
    var y = 10
    var z = x + y
    var result = z * 2
    print result
    
    var a = 3 + 4
    var b = a * 2
    print b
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
    
    # Optimization
    optimizer = Optimizer(instructions)
    optimized = optimizer.optimize()