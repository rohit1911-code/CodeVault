import pytest
from backend.analyzer.engine import CodeAnalyzer

@pytest.fixture
def analyzer():
    return CodeAnalyzer()

def test_sql_injection_detection(analyzer):
    code = '''
def fetch_user(cursor, user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
'''
    findings = analyzer.analyze(code, "python")
    sql_findings = [f for f in findings if "SQL Injection" in f.message]
    assert len(sql_findings) > 0
    assert sql_findings[0].severity == "high"

def test_n_plus_one_detection(analyzer):
    code = '''
def get_user_posts(users):
    for user in users:
        posts = db.query("SELECT * FROM posts WHERE user_id = %s", user.id)
        print(posts)
'''
    findings = analyzer.analyze(code, "python")
    n1_findings = [f for f in findings if "N+1 Query" in f.message]
    assert len(n1_findings) > 0

def test_hardcoded_secret_detection(analyzer):
    code = '''
def connect_aws():
    aws_access_key_id = "AKIAIOSFODNN7EXAMPLE"
    return aws_access_key_id
'''
    findings = analyzer.analyze(code, "python")
    secret_findings = [f for f in findings if "Hardcoded secret" in f.message]
    assert len(secret_findings) > 0

def test_cyclomatic_complexity(analyzer):
    code = '''
def complex_func(x):
    if x > 0:
        if x > 10:
            for i in range(x):
                if i % 2 == 0:
                    pass
                else:
                    print(i)
        elif x > 5:
            while x < 10:
                x += 1
    return x
'''
    findings = analyzer.analyze(code, "python")
    assert isinstance(findings, list)

def test_auto_fix_generation(analyzer):
    code = '''
try:
    do_something()
except:
    pass
'''
    findings = analyzer.analyze(code, "python")
    bare_except = [f for f in findings if "Bare 'except:'" in f.message]
    assert len(bare_except) > 0
    assert bare_except[0].remediation is not None
    assert "except Exception as e:" in bare_except[0].remediation

def test_compliance_gdpr(analyzer):
    code = '''
import logging
logger = logging.getLogger()
def log_user(user_email):
    logger.info(f"User email is {user_email}")
'''
    findings = analyzer.analyze(code, "python")
    gdpr_findings = [f for f in findings if "[GDPR]" in f.message]
    assert len(gdpr_findings) > 0

def test_eval_injection(analyzer):
    code = '''
def compute(expression):
    return eval(expression)
'''
    findings = analyzer.analyze(code, "python")
    eval_findings = [f for f in findings if "eval()" in f.message]
    assert len(eval_findings) > 0

def test_open_without_with(analyzer):
    code = '''
def read_file(path):
    f = open(path)
    return f.read()
'''
    findings = analyzer.analyze(code, "python")
    open_findings = [f for f in findings if "open() without" in f.message]
    assert len(open_findings) > 0

def test_insecure_random(analyzer):
    code = '''
import random
def generate_token():
    return random.randint(1000, 9999)
'''
    findings = analyzer.analyze(code, "python")
    random_findings = [f for f in findings if "insecure random generator" in f.message]
    assert len(random_findings) > 0

def test_md5_hash(analyzer):
    code = '''
import hashlib
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()
'''
    findings = analyzer.analyze(code, "python")
    md5_findings = [f for f in findings if "MD5" in f.message]
    assert len(md5_findings) > 0
