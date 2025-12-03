# CalcLang Compiler

A complete compiler implementation demonstrating all six phases of compilation.

## Language Overview
CalcLang is a simple imperative language with:
- Variable declarations and assignments
- Arithmetic operations (+, -, *, /)
- Comparison operators (==, !=, <, >)
- Control flow (if-else, while)
- Print statements

## Installation

1. Ensure Python 3.7+ is installed
2. No external dependencies required (uses only standard library)

## Usage

### Run demo mode:
```bash
python compiler.py
```

### Compile and run a file:
```bash
python compiler.py examples/test1.calc
```

### Verbose mode (show all phases):
```bash
python compiler.py examples/test1.calc -v
```

### Show specific phases:
```bash
python compiler.py examples/test1.calc --show-tokens
python compiler.py examples/test1.calc --show-ast
python compiler.py examples/test1.calc --show-ir
python compiler.py examples/test1.calc --show-optimization
```

### Run all tests:
```bash
python test_cases.py
```

## File Structure

- `src/` - Source code for all compiler phases
- `examples/` - Sample CalcLang programs (.calc files)
- `handwritten/` - Scanned handwritten artifacts
- `docs/` - Documentation and specifications
- `compiler.py` - Main compiler CLI
- `test_cases.py` - Test suite

## Language Syntax

### Variable Declaration
```
var x = 10
var y = x + 20
```

### Arithmetic
```
var result = (x + y) * 2
```

### If-Else
```
if x < y {
    print x
} else {
    print y
}
```

### While Loop
```
var i = 0
while i < 10 {
    print i
    i = i + 1
}
```

## Compiler Phases

1. **Lexical Analysis** - Tokenization
2. **Syntax Analysis** - Parse tree/AST generation
3. **Semantic Analysis** - Type checking and symbol table
4. **Intermediate Code** - Three-address code generation
5. **Optimization** - Constant folding, dead code elimination
6. **Code Generation** - Interpretation/Execution

## Authors
[Your Names Here]

## Course
CS4031 - Compiler Construction, Fall 2025
