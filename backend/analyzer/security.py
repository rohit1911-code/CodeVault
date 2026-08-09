import ast
import re
from typing import List
from schemas.schemas import FindingResponse

class SecurityAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.code_lines = []
        self.file_path = ""
        
    def analyze(self, code: str, file_path: str) -> List[FindingResponse]:
        self.findings = []
        self.code_lines = code.splitlines()
        self.file_path = file_path
        
        # 1. Regex checks for secrets
        self._check_regex_secrets(code)
        
        # AST based checks
        try:
            tree = ast.parse(code)
            self.visit(tree)
        except SyntaxError:
            pass
            
        return self.findings

    def _add_finding(self, finding_type: str, severity: str, line_no: int, message: str):
        snippet = self.code_lines[line_no - 1] if 0 < line_no <= len(self.code_lines) else ""
        self.findings.append(FindingResponse(
            type=finding_type,
            severity=severity,
            file_path=self.file_path,
            line_number=line_no,
            message=message,
            code_snippet=snippet.strip(),
            remediation=""
        ))

    def _check_regex_secrets(self, code: str):
        patterns = {
            "AWS Access Key": r"(?i)aws_access_key_id\s*=\s*['\"][A-Z0-9]{20}['\"]",
            "AWS Secret Key": r"(?i)aws_secret_access_key\s*=\s*['\"][A-Za-z0-9/+=]{40}['\"]",
            "Generic Secret": r"(?i)(password|secret|token|api_key)\s*=\s*['\"][a-zA-Z0-9_.-]{8,}['\"]",
            "SSH Private Key": r"-----BEGIN (RSA|OPENSSH|DSA|EC|PGP) PRIVATE KEY-----",
            "GitHub Token": r"(?i)gh[po]_[a-zA-Z0-9]{36}"
        }
        for line_no, line in enumerate(self.code_lines, 1):
            for name, pattern in patterns.items():
                if re.search(pattern, line):
                    self._add_finding("security", "critical", line_no, f"Hardcoded secret detected: {name}")

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            # 6. Eval injection
            if node.func.id == "eval":
                self._add_finding("security", "critical", node.lineno, "Use of eval() detected. Potential code injection.")
            # 7. Exec injection
            elif node.func.id == "exec":
                self._add_finding("security", "critical", node.lineno, "Use of exec() detected. Potential code injection.")
                
        # 8. Command injection (subprocess / os.system)
        if isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "os" and node.func.attr == "system":
                self._add_finding("security", "high", node.lineno, "Use of os.system() detected. Potential command injection.")
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess" and node.func.attr in ["Popen", "call", "run"]:
                for kw in node.keywords:
                    if kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                        self._add_finding("security", "high", node.lineno, "subprocess call with shell=True. Potential command injection.")
        
        # 9. SQL Injection
        if isinstance(node.func, ast.Attribute) and node.func.attr == "execute":
            if node.args and isinstance(node.args[0], ast.JoinedStr):
                self._add_finding("security", "high", node.lineno, "Potential SQL Injection: f-string used in database execution.")
            elif node.args and isinstance(node.args[0], ast.BinOp) and isinstance(node.args[0].op, ast.Mod):
                self._add_finding("security", "high", node.lineno, "Potential SQL Injection: string formatting used in database execution.")
            elif node.args and isinstance(node.args[0], ast.Call) and isinstance(node.args[0].func, ast.Attribute) and node.args[0].func.attr == "format":
                self._add_finding("security", "high", node.lineno, "Potential SQL Injection: .format() used in database execution.")

        # 10. Insecure deserialization
        if isinstance(node.func, ast.Attribute) and node.func.attr == "loads":
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "pickle":
                self._add_finding("security", "critical", node.lineno, "Use of pickle.loads() detected. Insecure deserialization.")
            elif isinstance(node.func.value, ast.Name) and node.func.value.id == "yaml":
                self._add_finding("security", "high", node.lineno, "Use of yaml.loads() detected. Potential insecure deserialization. Use safe_load().")

        # 11. Weak MD5
        if isinstance(node.func, ast.Attribute) and node.func.attr == "md5":
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "hashlib":
                self._add_finding("security", "medium", node.lineno, "Use of weak cryptographic algorithm: MD5.")
        
        # 12. Weak SHA1
        if isinstance(node.func, ast.Attribute) and node.func.attr == "sha1":
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "hashlib":
                self._add_finding("security", "medium", node.lineno, "Use of weak cryptographic algorithm: SHA1.")
                
        # 13. SSL Verify=False
        if isinstance(node.func, ast.Attribute) and node.func.attr in ["get", "post", "put", "delete", "request"]:
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "requests":
                for kw in node.keywords:
                    if kw.arg == "verify" and getattr(kw.value, "value", None) is False:
                        self._add_finding("security", "high", node.lineno, "Disabling SSL certificate validation (verify=False).")

        self.generic_visit(node)
        
    def visit_Import(self, node):
        for alias in node.names:
            # 14. Deprecated telnetlib
            if alias.name == "telnetlib":
                self._add_finding("security", "medium", node.lineno, "Use of insecure network protocol module: telnetlib.")
            # 15. xml.etree (XXE)
            elif alias.name == "xml.etree.ElementTree":
                self._add_finding("security", "low", node.lineno, "Potential XXE vulnerability. Consider using defusedxml.")
        self.generic_visit(node)
