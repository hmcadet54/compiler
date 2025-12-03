#!/usr/bin/env python3
"""
CalcLang Compiler
A complete compiler demonstrating all six phases of compilation
"""

import sys
import argparse
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Import all compiler phases
from lexer import Lexer, TokenType
from parser import Parser, Program
from semantic import SemanticAnalyzer, SemanticError
from ir_generator import IntermediateCodeGenerator
from optimizer import Optimizer
from interpreter import Interpreter

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def compile_and_run(source_code, show_tokens=False, show_ast=False, 
                    show_ir=False, show_optimization=False, verbose=False):
    """
    Complete compilation pipeline
    
    Args:
        source_code: The source code to compile
        show_tokens: Print token list
        show_ast: Print abstract syntax tree
        show_ir: Print intermediate representation
        show_optimization: Show optimization steps
        verbose: Print all intermediate steps
    
    Returns:
        bool: True if compilation successful, False otherwise
    """
    
    try:
        # Phase 1: Lexical Analysis
        print_header("PHASE 1: LEXICAL ANALYSIS")
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        
        if show_tokens or verbose:
            print("Tokens:")
            for token in tokens:
                if token.type != TokenType.EOF and token.type != TokenType.NEWLINE:
                    print(f"  {token}")
        print(f"✓ Generated {len([t for t in tokens if t.type != TokenType.NEWLINE])} tokens")
        
        # Phase 2: Syntax Analysis
        print_header("PHASE 2: SYNTAX ANALYSIS")
        parser = Parser(tokens)
        ast = parser.parse()
        
        if show_ast or verbose:
            print("Abstract Syntax Tree:")
            for stmt in ast.statements:
                print(f"  {stmt}")
        print(f"✓ AST created with {len(ast.statements)} statements")
        
        # Phase 3: Semantic Analysis
        print_header("PHASE 3: SEMANTIC ANALYSIS")
        analyzer = SemanticAnalyzer(ast)
        success = analyzer.analyze()
        
        if not success:
            print("✗ Semantic errors detected!")
            for error in analyzer.errors:
                print(f"  Error: {error}")
            return False
        print("✓ Semantic analysis passed")
        
        # Phase 4: Intermediate Code Generation
        print_header("PHASE 4: INTERMEDIATE CODE GENERATION")
        ir_gen = IntermediateCodeGenerator(ast)
        instructions = ir_gen.generate()
        
        if show_ir or verbose:
            print("Three-Address Code:")
            for i, instr in enumerate(instructions):
                print(f"  {i:3d}: {instr}")
        print(f"✓ Generated {len(instructions)} TAC instructions")
        
        # Phase 5: Optimization
        print_header("PHASE 5: OPTIMIZATION")
        optimizer = Optimizer(instructions)
        optimized = optimizer.optimize()
        
        reduction = len(instructions) - len(optimized)
        if reduction > 0:
            print(f"✓ Optimized: removed {reduction} instructions")
        else:
            print("✓ No optimizations applied (code already optimal)")
        
        # Phase 6: Code Generation and Execution
        print_header("PHASE 6: CODE EXECUTION")
        interpreter = Interpreter(optimized)
        output = interpreter.execute()
        
        print_header("COMPILATION SUCCESSFUL")
        return True
        
    except SyntaxError as e:
        print(f"\n✗ SYNTAX ERROR: {e}")
        return False
    except SemanticError as e:
        print(f"\n✗ SEMANTIC ERROR: {e}")
        return False
    except Exception as e:
        print(f"\n✗ COMPILER ERROR: {e}")
        import traceback
        if verbose:
            traceback.print_exc()
        return False

def main():
    """Main entry point for the compiler"""
    parser = argparse.ArgumentParser(
        description='CalcLang Compiler - A demonstration compiler for CS4031',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python compiler.py examples/test1.calc           # Compile and run a file
  python compiler.py examples/test1.calc -v        # Verbose output
  python compiler.py examples/test1.calc --show-tokens   # Show token list
  python compiler.py examples/test1.calc --show-all      # Show everything

Input File Format:
  - Files should have .calc extension
  - Use CalcLang syntax (see docs/language_spec.md)
  - Comments start with #
        """
    )
    
    parser.add_argument('file', type=str, nargs='?', 
                       help='Source file to compile (.calc file)')
    parser.add_argument('-v', '--verbose', action='store_true', 
                       help='Show all compilation phases in detail')
    parser.add_argument('--show-tokens', action='store_true',
                       help='Display token list')
    parser.add_argument('--show-ast', action='store_true',
                       help='Display abstract syntax tree')
    parser.add_argument('--show-ir', action='store_true',
                       help='Display intermediate representation')
    parser.add_argument('--show-optimization', action='store_true',
                       help='Show optimization steps')
    parser.add_argument('--show-all', action='store_true',
                       help='Show all intermediate steps')
    
    args = parser.parse_args()
    
    # If no file provided, run demo
    if not args.file:
        print("="*60)
        print("  CalcLang Compiler - Demo Mode")
        print("  (Run with --help for usage information)")
        print("="*60)
        
        demo_code = """# CalcLang Demo Program
var x = 10
var y = 20
var sum = x + y
var product = x * y

print sum
print product

if x < y {
    print x
} else {
    print y
}
"""
        
        print("\nDemo Source Code:")
        print(demo_code)
        
        success = compile_and_run(demo_code, verbose=True)
        return 0 if success else 1
    
    # Read source file
    try:
        source_path = Path(args.file)
        if not source_path.exists():
            print(f"Error: File '{args.file}' not found")
            print(f"\nMake sure the file exists and path is correct.")
            print(f"Expected: {source_path.absolute()}")
            return 1
        
        source_code = source_path.read_text()
        
        if not source_code.strip():
            print(f"Error: File '{args.file}' is empty")
            return 1
        
    except Exception as e:
        print(f"Error reading file: {e}")
        return 1
    
    # Set flags
    show_all = args.show_all or args.verbose
    
    print(f"\n{'='*60}")
    print(f"  CalcLang Compiler v1.0")
    print(f"  Compiling: {args.file}")
    print(f"{'='*60}")
    
    print(f"\nSource Code:")
    print("-" * 60)
    print(source_code)
    print("-" * 60)
    
    # Compile and run
    success = compile_and_run(
        source_code,
        show_tokens=args.show_tokens or show_all,
        show_ast=args.show_ast or show_all,
        show_ir=args.show_ir or show_all,
        show_optimization=args.show_optimization or show_all,
        verbose=args.verbose
    )
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())