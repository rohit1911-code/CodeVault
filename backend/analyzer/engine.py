from typing import List, Dict, Any
from schemas.schemas import FindingResponse
from analyzer.security import SecurityAnalyzer
from analyzer.performance import PerformanceAnalyzer
from analyzer.maintainability import MaintainabilityAnalyzer
from analyzer.compliance import ComplianceAnalyzer
from analyzer.autofix import AutoFixGenerator

class CodeAnalyzer:
    def __init__(self):
        self.security_analyzer = SecurityAnalyzer()
        self.performance_analyzer = PerformanceAnalyzer()
        self.maintainability_analyzer = MaintainabilityAnalyzer()
        self.compliance_analyzer = ComplianceAnalyzer()
        self.autofix_generator = AutoFixGenerator()
        
    def analyze(self, code: str, language: str, file_path: str = "snippet.py") -> List[FindingResponse]:
        findings = []
        
        # We only support Python using AST currently
        if language.lower() == "python":
            findings.extend(self.security_analyzer.analyze(code, file_path))
            findings.extend(self.performance_analyzer.analyze(code, file_path))
            findings.extend(self.maintainability_analyzer.analyze(code, file_path))
            findings.extend(self.compliance_analyzer.analyze(code, file_path))
            
            # Generate auto-fixes for findings where applicable
            for finding in findings:
                fix = self.autofix_generator.generate_fix(finding, code)
                if fix:
                    finding.remediation = fix
                    
        return findings
