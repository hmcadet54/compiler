class Interpreter:
    """Interprets and executes three-address code"""
    def __init__(self, instructions):
        self.instructions = instructions
        self.variables = {}  # Variable storage
        self.pc = 0  # Program counter
        self.labels = {}  # Label positions
        self.output = []  # Captured output
    
    def execute(self):
        """Execute the three-address code"""
        print("\n" + "="*50)
        print("EXECUTING PROGRAM")
        print("="*50 + "\n")
        
        # First pass: identify label positions
        self.identify_labels()
        
        # Second pass: execute instructions
        while self.pc < len(self.instructions):
            instr = self.instructions[self.pc]
            self.execute_instruction(instr)
            self.pc += 1
        
        print("\n" + "="*50)
        print("EXECUTION COMPLETE")
        print("="*50)
        print(f"\nFinal Variables: {self.variables}")
        print(f"Program Output: {self.output}")
        
        return self.output
    
    def identify_labels(self):
        """First pass to identify all label positions"""
        for i, instr in enumerate(self.instructions):
            if instr.op == 'LABEL':
                self.labels[instr.result] = i
    
    def execute_instruction(self, instr):
        """Execute a single instruction"""
        if instr.op == 'ASSIGN':
            value = self.get_value(instr.arg1)
            self.variables[instr.result] = value
            print(f"[{self.pc:3d}] {instr.result} = {value}")
        
        elif instr.op == 'ADD':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = val1 + val2
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = {val1} + {val2} = {result}")
        
        elif instr.op == 'SUB':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = val1 - val2
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = {val1} - {val2} = {result}")
        
        elif instr.op == 'MUL':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = val1 * val2
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = {val1} * {val2} = {result}")
        
        elif instr.op == 'DIV':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            if val2 == 0:
                raise RuntimeError("Division by zero")
            result = val1 // val2
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = {val1} / {val2} = {result}")
        
        elif instr.op == 'EQ':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = 1 if val1 == val2 else 0
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = ({val1} == {val2}) = {result}")
        
        elif instr.op == 'NE':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = 1 if val1 != val2 else 0
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = ({val1} != {val2}) = {result}")
        
        elif instr.op == 'LT':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = 1 if val1 < val2 else 0
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = ({val1} < {val2}) = {result}")
        
        elif instr.op == 'GT':
            val1 = self.get_value(instr.arg1)
            val2 = self.get_value(instr.arg2)
            result = 1 if val1 > val2 else 0
            self.variables[instr.result] = result
            print(f"[{self.pc:3d}] {instr.result} = ({val1} > {val2}) = {result}")
        
        elif instr.op == 'PRINT':
            value = self.get_value(instr.arg1)
            print(f"[{self.pc:3d}] OUTPUT: {value}")
            self.output.append(value)
        
        elif instr.op == 'LABEL':
            print(f"[{self.pc:3d}] {instr.result}:")
        
        elif instr.op == 'GOTO':
            target = instr.result
            if target in self.labels:
                print(f"[{self.pc:3d}] GOTO {target} (jump to {self.labels[target]})")
                self.pc = self.labels[target] - 1  # -1 because pc will be incremented
            else:
                raise RuntimeError(f"Label {target} not found")
        
        elif instr.op == 'IF_FALSE':
            condition = self.get_value(instr.arg1)
            target = instr.result
            if condition == 0:
                if target in self.labels:
                    print(f"[{self.pc:3d}] IF_FALSE {instr.arg1}({condition}) GOTO {target} (jumping)")
                    self.pc = self.labels[target] - 1
                else:
                    raise RuntimeError(f"Label {target} not found")
            else:
                print(f"[{self.pc:3d}] IF_FALSE {instr.arg1}({condition}) GOTO {target} (not jumping)")
    
    def get_value(self, operand):
        """Get the value of an operand (either a variable or a constant)"""
        try:
            # Try to parse as integer constant
            return int(operand)
        except ValueError:
            # It's a variable
            if operand in self.variables:
                return self.variables[operand]
            else:
                raise RuntimeError(f"Variable '{operand}' not defined")

# Test the interpreter
if __name__ == "__main__":
    from lexer import Lexer
    from parser import Parser
    from ir_generator import IntermediateCodeGenerator
    from optimizer import Optimizer
    
    code = """
    var x = 5
    var y = 10
    var z = x + y * 2
    print z
    
    if x < y {
        print x
    } else {
        print y
    }
    """
    
    print("Source Code:")
    print(code)
    print("\n" + "="*50)
    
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
    
    # Execution
    interpreter = Interpreter(optimized)
    output = interpreter.execute()