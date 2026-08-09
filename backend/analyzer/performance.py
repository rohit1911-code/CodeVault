import ast
from typing import List
from schemas.schemas import FindingResponse

class PerformanceAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.code_lines = []
        self.file_path = ""
        self.in_loop = False
        
    def analyze(self, code: str, file_path: str) -> List[FindingResponse]:
        self.findings = []
        self.code_lines = code.splitlines()
        self.file_path = file_path
        
        try:
            tree = ast.parse(code)
            self.visit(tree)
        except SyntaxError:
            pass
            
        return self.findings

    def _add_finding(self, severity: str, line_no: int, message: str):
        snippet = self.code_lines[line_no - 1] if 0 < line_no <= len(self.code_lines) else ""
        self.findings.append(FindingResponse(
            type="performance",
            severity=severity,
            file_path=self.file_path,
            line_number=line_no,
            message=message,
            code_snippet=snippet.strip()
        ))

    def visit_For(self, node):
        old_in_loop = self.in_loop
        self.in_loop = True
        self.generic_visit(node)
        self.in_loop = old_in_loop
        
    def visit_While(self, node):
        old_in_loop = self.in_loop
        self.in_loop = True
        self.generic_visit(node)
        self.in_loop = old_in_loop
        
    def visit_Call(self, node):
        # 1. N+1 queries
        if self.in_loop and isinstance(node.func, ast.Attribute) and node.func.attr in ["execute", "query", "filter_by"]:
            self._add_finding("medium", node.lineno, "Database query inside a loop (Potential N+1 Query issue).")
            
        # 3. open() usage
        if isinstance(node.func, ast.Name) and node.func.id == "open":
            self._add_finding("medium", node.lineno, "Using open() without a context manager (`with`) might lead to memory leaks.")
            
        # 4. print() inside loop
        if self.in_loop and isinstance(node.func, ast.Name) and node.func.id == "print":
            self._add_finding("low", node.lineno, "print() statement inside a loop can degrade performance.")
            
        # 5. time.sleep() inside loop
        if self.in_loop and isinstance(node.func, ast.Attribute) and node.func.attr == "sleep" and getattr(node.func.value, "id", "") == "time":
            self._add_finding("medium", node.lineno, "time.sleep() inside a loop can severely block execution.")

        self.generic_visit(node)

    def visit_BinOp(self, node):
        # 6. String concatenation with + in loop
        if self.in_loop and isinstance(node.op, ast.Add):
            if (isinstance(node.left, ast.Constant) and isinstance(node.left.value, str)) or \
               (isinstance(node.right, ast.Constant) and isinstance(node.right.value, str)):
                self._add_finding("low", node.lineno, "Inefficient string concatenation using '+' in a loop. Use ''.join() instead.")
        self.generic_visit(node)

    def visit_ListComp(self, node):
        # 7. Nested list comprehensions
        for gen in node.generators:
            if isinstance(gen.iter, ast.ListComp) or isinstance(gen.iter, ast.GeneratorExp):
                self._add_finding("medium", node.lineno, "Nested comprehensions can be inefficient and hard to read.")
        self.generic_visit(node)
        
    def visit_FunctionDef(self, node):
        # 8. Too many local variables
        locals_count = sum(1 for n in ast.walk(node) if isinstance(n, ast.Assign))
        if locals_count > 15:
            self._add_finding("low", node.lineno, f"Function '{node.name}' has many assignments ({locals_count}). Might be inefficient/complex.")
        self.generic_visit(node)
