#!/usr/bin/env python3
"""
Setup script to create complete project structure
Run this to automatically create all necessary files
"""

import os
from pathlib import Path

def create_project_structure():
    """Create complete project directory structure"""
    
    # Base directory
    base = Path("CalcLang-Compiler")
    base.mkdir(exist_ok=True)
    
    # Create subdirectories
    (base / "src").mkdir(exist_ok=True)
    (base / "examples").mkdir(exist_ok=True)
    (base / "handwritten").mkdir(exist_ok=True)
    (base / "docs").mkdir(exist_ok=True)
    
    # Create __init__.py
    (base / "src" / "__init__.py").write_text("")
    
    # Create README.md
    readme_content = """# CalcLang Compiler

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
"""
    (base / "README.md").write_text(readme_content)
    
    # Create example input files
    examples = {
        "test1.calc": """# Test 1: Basic Arithmetic
var x = 10
var y = 20
var sum = x + y
print sum
""",
        "test2.calc": """# Test 2: Expressions
var a = 5
var b = 3
var result = a + b * 2
print result
""",
        "test3.calc": """# Test 3: Control Flow
var x = 15
var y = 20

if x < y {
    print x
} else {
    print y
}
""",
        "fibonacci.calc": """# Fibonacci Sequence
var a = 0
var b = 1
var temp = 0
var count = 0

print a
print b

while count < 8 {
    temp = a + b
    a = b
    b = temp
    print temp
    count = count + 1
}
""",
        "complex.calc": """# Complex Program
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
    }
    
    for filename, content in examples.items():
        (base / "examples" / filename).write_text(content)
    
    # Create language specification
    lang_spec = """# CalcLang Language Specification

## 1. Lexical Rules

### Keywords
- `var` - Variable declaration
- `print` - Output statement
- `if` - Conditional statement
- `else` - Alternative branch
- `while` - Loop statement

### Operators
- Arithmetic: `+`, `-`, `*`, `/`
- Assignment: `=`
- Comparison: `==`, `!=`, `<`, `>`

### Identifiers
- Pattern: `[a-zA-Z_][a-zA-Z0-9_]*`
- Examples: `x`, `counter`, `my_var`

### Literals
- Integer numbers: `[0-9]+`
- Examples: `0`, `42`, `1000`

### Delimiters
- `(` `)` - Parentheses
- `{` `}` - Braces (for blocks)
- Newline - Statement separator

### Comments
- `#` - Single line comment

## 2. Grammar (BNF)

```
<program>     ::= <statement>*

<statement>   ::= <declaration>
                | <assignment>
                | <print_stmt>
                | <if_stmt>
                | <while_stmt>

<declaration> ::= "var" <identifier> "=" <expression>

<assignment>  ::= <identifier> "=" <expression>

<print_stmt>  ::= "print" <expression>

<if_stmt>     ::= "if" <expression> "{" <statement>* "}"
                  ["else" "{" <statement>* "}"]

<while_stmt>  ::= "while" <expression> "{" <statement>* "}"

<expression>  ::= <term> (("+" | "-") <term>)*

<term>        ::= <comparison> (("*" | "/") <comparison>)*

<comparison>  ::= <factor> [("==" | "!=" | "<" | ">") <factor>]

<factor>      ::= <number>
                | <identifier>
                | "(" <expression> ")"

<number>      ::= [0-9]+

<identifier>  ::= [a-zA-Z_][a-zA-Z0-9_]*
```

## 3. Semantic Rules

### Type System
- Single type: `int` (integer)
- All variables and expressions are integers
- Booleans represented as integers (0 = false, 1 = true)

### Scope Rules
- Global scope by default
- Block scope for if/while bodies
- Variables must be declared before use
- No redeclaration in same scope

### Type Checking
- All operands must be integers
- Type checking performed during semantic analysis

## 4. Example Programs

### Example 1: Simple Calculation
```
var x = 10
var y = 20
var result = x + y * 2
print result  # Outputs: 50
```

### Example 2: Conditional
```
var age = 18
if age < 18 {
    print 0  # Minor
} else {
    print 1  # Adult
}
```

### Example 3: Loop
```
var i = 0
while i < 5 {
    print i
    i = i + 1
}
# Outputs: 0, 1, 2, 3, 4
```
"""
    (base / "docs" / "language_spec.md").write_text(lang_spec)
    
    # Create reflection template
    reflection = """# Project Reflection

**Team Members:** [Your Names]

## What We Learned

### Lexical Analysis
- [Write about what you learned from implementing the lexer]
- Challenges: [Any difficulties faced]

### Syntax Analysis
- [What you learned about parsing]
- Challenges: [Any difficulties]

### Semantic Analysis
- [Symbol tables, type checking insights]
- Challenges: [Any difficulties]

### Intermediate Code Generation
- [Three-address code generation]
- Challenges: [Any difficulties]

### Optimization
- [What optimizations you implemented]
- Challenges: [Any difficulties]

### Code Generation
- [Interpretation/execution]
- Challenges: [Any difficulties]

## What Would We Improve

1. [Improvement 1]
2. [Improvement 2]
3. [Improvement 3]

## Real-World Applications

- [How compilers are used in industry]
- [What you would apply in future projects]

## Conclusion

[Overall thoughts on the project]
"""
    (base / "docs" / "reflection.md").write_text(reflection)
    
    print(f"✓ Project structure created in '{base}/'")
    print("\nNext steps:")
    print("1. Copy all Python files (lexer.py, parser.py, etc.) into src/")
    print("2. Copy compiler.py and test_cases.py to the root")
    print("3. Run: python compiler.py")
    print("4. Test with: python compiler.py examples/test1.calc")

if __name__ == "__main__":
    create_project_structure()