import ast
import re
from typing import List
from schemas.schemas import FindingResponse

class ComplianceAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.code_lines = []
        self.file_path = ""
        
    def analyze(self, code: str, file_path: str) -> List[FindingResponse]:
        self.findings = []
        self.code_lines = code.splitlines()
        self.file_path = file_path
        
        self._check_regex_compliance(code)
        
        try:
            tree = ast.parse(code)
            self.visit(tree)
        except SyntaxError:
            pass
            
        return self.findings

    def _add_finding(self, rule: str, severity: str, line_no: int, message: str):
        snippet = self.code_lines[line_no - 1] if 0 < line_no <= len(self.code_lines) else ""
        self.findings.append(FindingResponse(
            type="compliance",
            severity=severity,
            file_path=self.file_path,
            line_number=line_no,
            message=f"[{rule}] {message}",
            code_snippet=snippet.strip()
        ))

    def _check_regex_compliance(self, code: str):
        for line_no, line in enumerate(self.code_lines, 1):
            if re.search(r"(?i)logger\.(info|debug|warn|error).*?(email|password|ssn|credit_card|phone)", line):
                self._add_finding("GDPR", "critical", line_no, "Potential logging of PII detected.")
            if re.search(r"\b(?:\d[ -]*?){13,16}\b", line):
                self._add_finding("PCI-DSS", "critical", line_no, "Potential hardcoded credit card number detected.")
            if re.search(r"(?i)(patient|health_record).*?(name|id|ssn)", line):
                self._add_finding("HIPAA", "high", line_no, "Handling of PHI detected. Ensure encryption is used.")

    def visit_Call(self, node):
        if isinstance(node.func, ast.Attribute) and node.func.attr in ["randint", "choice", "random"]:
            if getattr(node.func.value, "id", "") == "random":
                self._add_finding("SOC2", "medium", node.lineno, "Use of insecure random generator for security-sensitive operations. Use secrets module.")
                
        if isinstance(node.func, ast.Name) and node.func.id == "update_user":
            self._add_finding("SOC2", "high", node.lineno, "Ensure proper authorization checks are in place before mutating user data.")
            
        if isinstance(node.func, ast.Name) and node.func.id == "export_user_data":
            self._add_finding("GDPR", "high", node.lineno, "User data export function. Verify consent and right-to-erasure compliance.")
            
        self.generic_visit(node)
        
    def visit_Import(self, node):
        for alias in node.names:
            if alias.name in ["des", "arc4"]:
                self._add_finding("PCI-DSS", "critical", node.lineno, "Use of banned cryptographic algorithm.")
            if alias.name == "ftplib":
                self._add_finding("SOC2", "high", node.lineno, "Use of plain FTP detected. Use SFTP or HTTPS.")
        self.generic_visit(node)
