#!/usr/bin/env python3
"""
Debug script to trace the infinite loop issue
"""

import sys
sys.path.insert(0, "src")

from lexer import Lexer
from parser import Parser

code = """
var n = 10
var i = 1
var sum = 0

while i < n {
    if i > 5 {
        sum = sum + i
    }
    i = i + 1
}

print sum
"""

print("="*60)
print("DEBUGGING COMPLEX PROGRAM")
print("="*60)

# Step 1: Check tokens
print("\n1. TOKENS:")
print("-"*60)
lexer = Lexer(code)
tokens = lexer.tokenize()
for i, token in enumerate(tokens):
    if token.type.name not in ['NEWLINE', 'EOF']:
        print(f"{i:3d}: {token}")

# Step 2: Check AST
print("\n2. ABSTRACT SYNTAX TREE:")
print("-"*60)
parser = Parser(tokens)
ast = parser.parse()

print(f"Program has {len(ast.statements)} statements\n")

for i, stmt in enumerate(ast.statements):
    print(f"Statement {i}: {type(stmt).__name__}")
    if hasattr(stmt, 'identifier'):
        print(f"  Identifier: {stmt.identifier}")
    if hasattr(stmt, 'body'):
        print(f"  Body has {len(stmt.body)} statements:")
        for j, body_stmt in enumerate(stmt.body):
            print(f"    {j}: {type(body_stmt).__name__}", end="")
            if hasattr(body_stmt, 'identifier'):
                print(f" - {body_stmt.identifier}", end="")
            if hasattr(body_stmt, 'if_body'):
                print(f" (if_body: {len(body_stmt.if_body)} stmts)", end="")
            print()

# Step 3: Try to execute with iteration limit
print("\n3. EXECUTION WITH SAFETY LIMIT:")
print("-"*60)

from semantic import SemanticAnalyzer
from ir_generator import IntermediateCodeGenerator
from optimizer import Optimizer

analyzer = SemanticAnalyzer(ast)
if not analyzer.analyze():
    print("Semantic analysis failed!")
    sys.exit(1)

ir_gen = IntermediateCodeGenerator(ast)
instructions = ir_gen.generate()

print("\nGenerated TAC:")
for i, instr in enumerate(instructions):
    print(f"{i:3d}: {instr}")

optimizer = Optimizer(instructions)
optimized = optimizer.optimize()

print("\n4. SAFE EXECUTION (max 50 iterations):")
print("-"*60)

class SafeInterpreter:
    def __init__(self, instructions, max_iterations=50):
        self.instructions = instructions
        self.variables = {}
        self.pc = 0
        self.labels = {}
        self.output = []
        self.iteration_count = 0
        self.max_iterations = max_iterations
    
    def identify_labels(self):
        for i, instr in enumerate(self.instructions):
            if instr.op == 'LABEL':
                self.labels[instr.result] = i
    
    def get_value(self, operand):
        try:
            return int(operand)
        except ValueError:
            if operand in self.variables:
                return self.variables[operand]
            else:
                raise RuntimeError(f"Variable '{operand}' not defined")
    
    def execute(self):
        self.identify_labels()
        
        while self.pc < len(self.instructions):
            self.iteration_count += 1
            
            if self.iteration_count > self.max_iterations:
                print(f"\n⚠ STOPPED: Exceeded {self.max_iterations} iterations (likely infinite loop)")
                print(f"Current variables: {self.variables}")
                print(f"Current PC: {self.pc}")
                print(f"Current instruction: {self.instructions[self.pc]}")
                return False
            
            instr = self.instructions[self.pc]
            
            if instr.op == 'ASSIGN':
                value = self.get_value(instr.arg1)
                self.variables[instr.result] = value
                print(f"[{self.pc:3d}] {instr.result} = {value}")
            
            elif instr.op in ['ADD', 'SUB', 'MUL', 'DIV']:
                val1 = self.get_value(instr.arg1)
                val2 = self.get_value(instr.arg2)
                if instr.op == 'ADD': result = val1 + val2
                elif instr.op == 'SUB': result = val1 - val2
                elif instr.op == 'MUL': result = val1 * val2
                elif instr.op == 'DIV': result = val1 // val2
                self.variables[instr.result] = result
                print(f"[{self.pc:3d}] {instr.result} = {val1} {instr.op} {val2} = {result}")
            
            elif instr.op in ['EQ', 'NE', 'LT', 'GT']:
                val1 = self.get_value(instr.arg1)
                val2 = self.get_value(instr.arg2)
                if instr.op == 'EQ': result = 1 if val1 == val2 else 0
                elif instr.op == 'NE': result = 1 if val1 != val2 else 0
                elif instr.op == 'LT': result = 1 if val1 < val2 else 0
                elif instr.op == 'GT': result = 1 if val1 > val2 else 0
                self.variables[instr.result] = result
                print(f"[{self.pc:3d}] {instr.result} = ({val1} {instr.op} {val2}) = {result}")
            
            elif instr.op == 'PRINT':
                value = self.get_value(instr.arg1)
                print(f"[{self.pc:3d}] OUTPUT: {value}")
                self.output.append(value)
            
            elif instr.op == 'LABEL':
                print(f"[{self.pc:3d}] {instr.result}:")
            
            elif instr.op == 'GOTO':
                target = instr.result
                print(f"[{self.pc:3d}] GOTO {target} (jump to {self.labels[target]})")
                self.pc = self.labels[target] - 1
            
            elif instr.op == 'IF_FALSE':
                condition = self.get_value(instr.arg1)
                target = instr.result
                if condition == 0:
                    print(f"[{self.pc:3d}] IF_FALSE {instr.arg1}({condition}) GOTO {target} (jumping to {self.labels[target]})")
                    self.pc = self.labels[target] - 1
                else:
                    print(f"[{self.pc:3d}] IF_FALSE {instr.arg1}({condition}) GOTO {target} (not jumping)")
            
            self.pc += 1
        
        print(f"\n✓ Execution completed in {self.iteration_count} iterations")
        print(f"Final variables: {self.variables}")
        print(f"Output: {self.output}")
        return True

interpreter = SafeInterpreter(optimized, max_iterations=50)
interpreter.execute()