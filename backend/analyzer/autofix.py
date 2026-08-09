from typing import Optional
from schemas.schemas import FindingResponse
import re

class AutoFixGenerator:
    def __init__(self):
        self.templates = {
            "Bare 'except:' block detected.": ("except:", "except Exception as e:"),
            "Use of insecure random generator": ("random.", "secrets."),
            "yaml.loads": ("yaml.loads", "yaml.safe_load"),
            "Use of os.system": ("os.system(", "subprocess.run("),
            "Silencing exception with 'pass'": ("pass", "logger.error('Exception caught', exc_info=True)"),
            "MD5": ("hashlib.md5", "hashlib.sha256"),
            "SHA1": ("hashlib.sha1", "hashlib.sha256"),
            "telnetlib": ("import telnetlib", "import paramiko  # Use SSH instead"),
            "open() without a context manager": (r"(\w+)\s*=\s*open\((.*?)\)", r"with open(\2) as \1:\n    # TODO: indent following code"),
            "eval()": ("eval(", "ast.literal_eval(")
        }

    def generate_fix(self, finding: FindingResponse, code: str) -> Optional[str]:
        snippet = finding.code_snippet
        if not snippet:
            return None
            
        for key, replacement in self.templates.items():
            if key in finding.message:
                if isinstance(replacement, tuple):
                    old, new = replacement
                    if old in snippet:
                        return snippet.replace(old, new)
                elif isinstance(replacement, str):
                    if key == "open() without a context manager":
                        match = re.search(r"(\w+)\s*=\s*open\((.*?)\)", snippet)
                        if match:
                            return f"with open({match.group(2)}) as {match.group(1)}:"
                            
        if "f-string used in database execution" in finding.message:
            return "cursor.execute('SELECT * FROM table WHERE id = %s', (value,))  # Use parameterized queries"
            
        return None
