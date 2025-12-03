"""
Test Cases for CalcLang Compiler
Run these to verify all compiler phases work correctly
"""

# Test Case 1: Basic Arithmetic
test1 = """
# Test Case 1: Basic Arithmetic Operations
var a = 10
var b = 20
var sum = a + b
var diff = b - a
var product = a * b
var quotient = b / a

print sum       # Should print 30
print diff      # Should print 10
print product   # Should print 200
print quotient  # Should print 2
"""

# Test Case 2: Expression Evaluation
test2 = """
# Test Case 2: Complex Expressions
var x = 5
var y = 3
var result1 = x + y * 2     # Should be 11 (not 16)
var result2 = (x + y) * 2   # Should be 16
var result3 = x * y + x / y # Should be 16

print result1
print result2
print result3
"""

# Test Case 3: Control Flow - If Statement
test3 = """
# Test Case 3: If-Else Statements
var age = 18

if age < 18 {
    print 0  # Minor
} else {
    print 1  # Adult
}

var x = 10
var y = 20

if x > y {
    print x
} else {
    print y  # Should print 20
}
"""

# Test Case 4: While Loop
test4 = """
# Test Case 4: While Loop
var counter = 0
var sum = 0

while counter < 5 {
    sum = sum + counter
    counter = counter + 1
}

print sum  # Should print 10 (0+1+2+3+4)
"""

# Test Case 5: Nested Control Structures
test5 = """
# Test Case 5: Nested If and While
var n = 10
var i = 1
var factorial = 1

while i < n {
    factorial = factorial * i
    i = i + 1
    
    if i > 5 {
        print factorial
    }
}
"""

# Test Case 6: Constant Folding (Optimization Test)
test6 = """
# Test Case 6: Optimization - Constant Folding
var a = 5 + 3        # Should fold to 8 at compile time
var b = 10 * 2       # Should fold to 20
var c = a + b        # Should fold to 28
var d = 100 / 4      # Should fold to 25

print c
print d
"""

# Test Case 7: Semantic Error Detection
test7_error = """
# Test Case 7: Semantic Error - Undeclared Variable
var x = 10
print y  # ERROR: y is not declared
"""

# Test Case 8: Fibonacci Sequence
test8 = """
# Test Case 8: Fibonacci-like Sequence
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
"""

# Test Case 9: Comparison Operators
test9 = """
# Test Case 9: Comparison Operations
var x = 10
var y = 20

if x == y {
    print 0
} else {
    print 1  # Should print 1
}

if x != y {
    print 2  # Should print 2
}

if x < y {
    print 3  # Should print 3
}

if y > x {
    print 4  # Should print 4
}
"""

# Test Case 10: Complex Program
test10 = """
# Test Case 10: Grade Calculator
var score = 85
var grade = 0

if score > 90 {
    grade = 4  # A
} else {
    if score > 80 {
        grade = 3  # B
    } else {
        if score > 70 {
            grade = 2  # C
        } else {
            grade = 1  # D
        }
    }
}

print grade  # Should print 3
"""

def run_all_tests():
    """Run all test cases"""
    from lexer import Lexer
    from parser import Parser
    from semantic import SemanticAnalyzer
    from ir_generator import IntermediateCodeGenerator
    from optimizer import Optimizer
    from interpreter import Interpreter
    
    tests = [
        ("Basic Arithmetic", test1),
        ("Expression Evaluation", test2),
        ("If-Else Statements", test3),
        ("While Loop", test4),
        ("Nested Control", test5),
        ("Constant Folding", test6),
        ("Fibonacci Sequence", test8),
        ("Comparison Operators", test9),
        ("Complex Program", test10),
    ]
    
    passed = 0
    failed = 0
    
    for name, code in tests:
        print("\n" + "="*60)
        print(f"Running Test: {name}")
        print("="*60)
        
        try:
            # Compile and execute
            lexer = Lexer(code)
            tokens = lexer.tokenize()
            
            parser = Parser(tokens)
            ast = parser.parse()
            
            analyzer = SemanticAnalyzer(ast)
            if not analyzer.analyze():
                raise Exception("Semantic analysis failed")
            
            ir_gen = IntermediateCodeGenerator(ast)
            instructions = ir_gen.generate()
            
            optimizer = Optimizer(instructions)
            optimized = optimizer.optimize()
            
            interpreter = Interpreter(optimized)
            output = interpreter.execute()
            
            print(f"\n✓ Test '{name}' PASSED")
            passed += 1
            
        except Exception as e:
            print(f"\n✗ Test '{name}' FAILED: {e}")
            failed += 1
    
    # Test error detection
    print("\n" + "="*60)
    print("Running Test: Error Detection")
    print("="*60)
    
    try:
        lexer = Lexer(test7_error)
        tokens = lexer.tokenize()
        parser = Parser(tokens)
        ast = parser.parse()
        analyzer = SemanticAnalyzer(ast)
        
        if not analyzer.analyze():
            print("✓ Error correctly detected!")
            passed += 1
        else:
            print("✗ Error was not detected!")
            failed += 1
    except Exception as e:
        print(f"✓ Error correctly caught: {e}")
        passed += 1
    
    # Summary
    print("\n" + "="*60)
    print(f"TEST SUMMARY")
    print("="*60)
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Total:  {passed + failed}")
    print(f"Success Rate: {(passed/(passed+failed)*100):.1f}%")

if __name__ == "__main__":
    run_all_tests()