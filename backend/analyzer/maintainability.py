import ast
from typing import List
from schemas.schemas import FindingResponse

class MaintainabilityAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.code_lines = []
        self.file_path = ""
        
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
            type="maintainability",
            severity=severity,
            file_path=self.file_path,
            line_number=line_no,
            message=message,
            code_snippet=snippet.strip()
        ))

    def visit_FunctionDef(self, node):
        # 1. Function length
        func_length = getattr(node, 'end_lineno', node.lineno) - node.lineno
        if func_length > 50:
            self._add_finding("high", node.lineno, f"Function '{node.name}' is too long ({func_length} lines). Consider refactoring.")
            
        # 2. Too many arguments
        if len(node.args.args) > 5:
            self._add_finding("medium", node.lineno, f"Function '{node.name}' has too many arguments ({len(node.args.args)}).")
            
        # 3. Missing docstring
        if not ast.get_docstring(node):
            self._add_finding("low", node.lineno, f"Function '{node.name}' is missing a docstring.")
            
        # 4. Cyclomatic complexity
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.ExceptHandler, ast.And, ast.Or)):
                complexity += 1
        if complexity > 10:
            self._add_finding("high", node.lineno, f"Function '{node.name}' has high cyclomatic complexity ({complexity}).")

        self.generic_visit(node)

    def visit_ClassDef(self, node):
        # 5. Missing class docstring
        if not ast.get_docstring(node):
            self._add_finding("low", node.lineno, f"Class '{node.name}' is missing a docstring.")
            
        # 6. Too many methods
        methods = [n for n in node.body if isinstance(n, ast.FunctionDef)]
        if len(methods) > 20:
            self._add_finding("medium", node.lineno, f"Class '{node.name}' has too many methods ({len(methods)}).")
            
        self.generic_visit(node)
        
    def visit_ExceptHandler(self, node):
        # 7. Bare except
        if node.type is None:
            self._add_finding("high", node.lineno, "Bare 'except:' block detected. Specify exception types.")
        # 8. pass in except
        if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
            self._add_finding("high", node.lineno, "Silencing exception with 'pass'.")
        self.generic_visit(node)
        
    def visit_Global(self, node):
        # 10. Global statement usage
        self._add_finding("medium", node.lineno, "Use of 'global' statement. Avoid global state.")
        self.generic_visit(node)
