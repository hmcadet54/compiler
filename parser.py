from lexer import Lexer, TokenType  # Import from previous file


# Abstract Syntax Tree Node Classes
class ASTNode:
    pass

class Program(ASTNode):
    def __init__(self, statements):
        self.statements = statements
    
    def __repr__(self):
        return f"Program({self.statements})"

class VarDeclaration(ASTNode):
    def __init__(self, identifier, expression):
        self.identifier = identifier
        self.expression = expression
    
    def __repr__(self):
        return f"VarDecl({self.identifier}, {self.expression})"

class Assignment(ASTNode):
    def __init__(self, identifier, expression):
        self.identifier = identifier
        self.expression = expression
    
    def __repr__(self):
        return f"Assign({self.identifier}, {self.expression})"

class PrintStatement(ASTNode):
    def __init__(self, expression):
        self.expression = expression
    
    def __repr__(self):
        return f"Print({self.expression})"

class IfStatement(ASTNode):
    def __init__(self, condition, if_body, else_body=None):
        self.condition = condition
        self.if_body = if_body
        self.else_body = else_body
    
    def __repr__(self):
        return f"If({self.condition}, {self.if_body}, {self.else_body})"

class WhileStatement(ASTNode):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body
    
    def __repr__(self):
        return f"While({self.condition}, {self.body})"

class BinaryOp(ASTNode):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right
    
    def __repr__(self):
        return f"BinOp({self.left} {self.operator} {self.right})"

class Number(ASTNode):
    def __init__(self, value):
        self.value = value
    
    def __repr__(self):
        return f"Num({self.value})"

class Identifier(ASTNode):
    def __init__(self, name):
        self.name = name
    
    def __repr__(self):
        return f"Id({self.name})"

# Parser Implementation
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.current_token = self.tokens[0] if tokens else None
    
    def advance(self):
        """Move to the next token"""
        self.position += 1
        if self.position < len(self.tokens):
            self.current_token = self.tokens[self.position]
            # Skip newlines during parsing
            while self.current_token.type == TokenType.NEWLINE:
                self.position += 1
                if self.position < len(self.tokens):
                    self.current_token = self.tokens[self.position]
                else:
                    break
        return self.current_token
    
    def expect(self, token_type):
        """Expect a specific token type and advance"""
        if self.current_token.type != token_type:
            raise SyntaxError(f"Expected {token_type.name}, got {self.current_token.type.name} at line {self.current_token.line}")
        value = self.current_token.value
        self.advance()
        return value
    
    def parse(self):
        """Parse the entire program"""
        return self.program()
    
    def program(self):
        """program → statement*"""
        statements = []
        while self.current_token.type != TokenType.EOF:
            if self.current_token.type == TokenType.NEWLINE:
                self.advance()
                continue
            statements.append(self.statement())
        return Program(statements)
    
    def statement(self):
        """statement → declaration | assignment | print_stmt | if_stmt | while_stmt"""
        if self.current_token.type == TokenType.VAR:
            return self.declaration()
        elif self.current_token.type == TokenType.PRINT:
            return self.print_statement()
        elif self.current_token.type == TokenType.IF:
            return self.if_statement()
        elif self.current_token.type == TokenType.WHILE:
            return self.while_statement()
        elif self.current_token.type == TokenType.IDENTIFIER:
            return self.assignment()
        else:
            raise SyntaxError(f"Unexpected token {self.current_token.type.name} at line {self.current_token.line}")
    
    def declaration(self):
        """declaration → 'var' ID '=' expression"""
        self.expect(TokenType.VAR)
        identifier = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.ASSIGN)
        expression = self.expression()
        return VarDeclaration(identifier, expression)
    
    def assignment(self):
        """assignment → ID '=' expression"""
        identifier = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.ASSIGN)
        expression = self.expression()
        return Assignment(identifier, expression)
    
    def print_statement(self):
        """print_stmt → 'print' expression"""
        self.expect(TokenType.PRINT)
        expression = self.expression()
        return PrintStatement(expression)
    
    def if_statement(self):
        """if_stmt → 'if' expression '{' statement* '}' ('else' '{' statement* '}')?"""
        self.expect(TokenType.IF)
        condition = self.expression()
        self.expect(TokenType.LBRACE)
        
        if_body = []
        while self.current_token.type != TokenType.RBRACE:
            if self.current_token.type == TokenType.NEWLINE:
                self.advance()
                continue
            if self.current_token.type == TokenType.EOF:
                raise SyntaxError(f"Unexpected EOF in if statement at line {self.current_token.line}")
            if_body.append(self.statement())
        self.expect(TokenType.RBRACE)
        
        else_body = None
        if self.current_token.type == TokenType.ELSE:
            self.advance()
            self.expect(TokenType.LBRACE)
            else_body = []
            while self.current_token.type != TokenType.RBRACE:
                if self.current_token.type == TokenType.NEWLINE:
                    self.advance()
                    continue
                else_body.append(self.statement())
            self.expect(TokenType.RBRACE)
        
        return IfStatement(condition, if_body, else_body)
    
    def while_statement(self):
        """while_stmt → 'while' expression '{' statement* '}'"""
        self.expect(TokenType.WHILE)
        condition = self.expression()
        self.expect(TokenType.LBRACE)
        
        body = []
        while self.current_token.type != TokenType.RBRACE:
            if self.current_token.type == TokenType.NEWLINE:
                self.advance()
                continue
            if self.current_token.type == TokenType.EOF:
                raise SyntaxError(f"Unexpected EOF in while statement at line {self.current_token.line}")
            body.append(self.statement())
        self.expect(TokenType.RBRACE)
        
        return WhileStatement(condition, body)
    
    def expression(self):
        """expression → term (('+' | '-') term)*"""
        node = self.term()
        
        while self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            operator = self.current_token.value
            self.advance()
            right = self.term()
            node = BinaryOp(node, operator, right)
        
        return node
    
    def term(self):
        """term → comparison (('*' | '/') comparison)*"""
        node = self.comparison()
        
        while self.current_token.type in (TokenType.MULTIPLY, TokenType.DIVIDE):
            operator = self.current_token.value
            self.advance()
            right = self.comparison()
            node = BinaryOp(node, operator, right)
        
        return node
    
    def comparison(self):
        """comparison → factor (('==' | '!=' | '<' | '>') factor)?"""
        node = self.factor()
        
        if self.current_token.type in (TokenType.EQUAL, TokenType.NOT_EQUAL, 
                                       TokenType.LESS_THAN, TokenType.GREATER_THAN):
            operator = self.current_token.value
            self.advance()
            right = self.factor()
            node = BinaryOp(node, operator, right)
        
        return node
    
    def factor(self):
        """factor → NUMBER | ID | '(' expression ')'"""
        token = self.current_token
        
        if token.type == TokenType.NUMBER:
            self.advance()
            return Number(token.value)
        elif token.type == TokenType.IDENTIFIER:
            self.advance()
            return Identifier(token.value)
        elif token.type == TokenType.LPAREN:
            self.advance()
            node = self.expression()
            self.expect(TokenType.RPAREN)
            return node
        else:
            raise SyntaxError(f"Unexpected token {token.type.name} at line {token.line}")

# Test the parser
if __name__ == "__main__":
    
    code = """
    var x = 10
    var y = 20
    var result = x + y * 2
    print result
    """
    
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    
    parser = Parser(tokens)
    ast = parser.parse()
    
    print("Abstract Syntax Tree:")
    print(ast)