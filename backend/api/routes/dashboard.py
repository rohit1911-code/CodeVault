"""
Dashboard API routes.
Returns comprehensive mock data for the CodeVault frontend dashboard.
"""
from fastapi import APIRouter
from typing import List, Dict, Any
import uuid
from datetime import datetime, timedelta
import random

router = APIRouter()

# ─────────────────────────────────────────────
# Seed data — realistic repos, developers, findings
# ─────────────────────────────────────────────
REPOSITORIES = [
    {
        "id": "repo-001",
        "name": "payment-service",
        "url": "https://github.com/acme-corp/payment-service",
        "language_stack": ["Python", "SQL"],
        "health_score": 45,
        "trend": "declining",
        "total_findings": 18,
        "critical": 3,
        "high": 5,
        "medium": 6,
        "low": 4,
        "last_scan": "2026-08-09T10:15:00Z",
        "test_coverage": 42.5,
        "lines_of_code": 48200,
        "status": "at_risk",
    },
    {
        "id": "repo-002",
        "name": "auth-gateway",
        "url": "https://github.com/acme-corp/auth-gateway",
        "language_stack": ["Python", "Go"],
        "health_score": 72,
        "trend": "improving",
        "total_findings": 9,
        "critical": 0,
        "high": 2,
        "medium": 4,
        "low": 3,
        "last_scan": "2026-08-09T09:45:00Z",
        "test_coverage": 78.3,
        "lines_of_code": 22100,
        "status": "healthy",
    },
    {
        "id": "repo-003",
        "name": "user-management",
        "url": "https://github.com/acme-corp/user-management",
        "language_stack": ["TypeScript", "Python"],
        "health_score": 88,
        "trend": "stable",
        "total_findings": 5,
        "critical": 0,
        "high": 1,
        "medium": 2,
        "low": 2,
        "last_scan": "2026-08-09T11:00:00Z",
        "test_coverage": 91.2,
        "lines_of_code": 15600,
        "status": "healthy",
    },
    {
        "id": "repo-004",
        "name": "notification-service",
        "url": "https://github.com/acme-corp/notification-service",
        "language_stack": ["Python"],
        "health_score": 63,
        "trend": "declining",
        "total_findings": 11,
        "critical": 1,
        "high": 3,
        "medium": 4,
        "low": 3,
        "last_scan": "2026-08-09T08:30:00Z",
        "test_coverage": 55.7,
        "lines_of_code": 31400,
        "status": "warning",
    },
    {
        "id": "repo-005",
        "name": "analytics-engine",
        "url": "https://github.com/acme-corp/analytics-engine",
        "language_stack": ["Python", "SQL", "Spark"],
        "health_score": 51,
        "trend": "declining",
        "total_findings": 14,
        "critical": 2,
        "high": 4,
        "medium": 5,
        "low": 3,
        "last_scan": "2026-08-09T07:15:00Z",
        "test_coverage": 38.9,
        "lines_of_code": 67800,
        "status": "at_risk",
    },
]

DEVELOPERS = [
    {"id": "dev-001", "name": "Alice Chen", "username": "alice_chen", "avatar": "AC", "quality_score": 96.5, "prs_merged": 142, "issues_fixed": 87, "badges": ["Security Champion", "Zero CVEs"], "expertise": ["security", "backend", "payments"]},
    {"id": "dev-002", "name": "Bob Martinez", "username": "bob_martinez", "avatar": "BM", "quality_score": 93.2, "prs_merged": 118, "issues_fixed": 65, "badges": ["Top Contributor", "Code Quality Hero"], "expertise": ["backend", "databases", "performance"]},
    {"id": "dev-003", "name": "Charlie Kim", "username": "charlie_kim", "avatar": "CK", "quality_score": 91.8, "prs_merged": 95, "issues_fixed": 52, "badges": ["Mentor", "Review Master"], "expertise": ["frontend", "typescript", "testing"]},
    {"id": "dev-004", "name": "Diana Patel", "username": "diana_patel", "avatar": "DP", "quality_score": 89.4, "prs_merged": 78, "issues_fixed": 41, "badges": ["Rising Star"], "expertise": ["ml", "python", "data"]},
    {"id": "dev-005", "name": "Ethan Nguyen", "username": "ethan_nguyen", "avatar": "EN", "quality_score": 87.1, "prs_merged": 103, "issues_fixed": 38, "badges": ["Bug Hunter"], "expertise": ["devops", "infrastructure", "monitoring"]},
    {"id": "dev-006", "name": "Fiona Walsh", "username": "fiona_walsh", "avatar": "FW", "quality_score": 85.6, "prs_merged": 67, "issues_fixed": 29, "badges": [], "expertise": ["backend", "api", "go"]},
    {"id": "dev-007", "name": "George Liu", "username": "george_liu", "avatar": "GL", "quality_score": 84.3, "prs_merged": 89, "issues_fixed": 34, "badges": ["Quick Responder"], "expertise": ["frontend", "react", "css"]},
    {"id": "dev-008", "name": "Hannah Brooks", "username": "hannah_brooks", "avatar": "HB", "quality_score": 82.9, "prs_merged": 54, "issues_fixed": 22, "badges": [], "expertise": ["testing", "qa", "automation"]},
    {"id": "dev-009", "name": "Ivan Petrov", "username": "ivan_petrov", "avatar": "IP", "quality_score": 80.7, "prs_merged": 45, "issues_fixed": 18, "badges": [], "expertise": ["backend", "python", "sql"]},
    {"id": "dev-010", "name": "Julia Fernandez", "username": "julia_fernandez", "avatar": "JF", "quality_score": 78.2, "prs_merged": 38, "issues_fixed": 15, "badges": [], "expertise": ["mobile", "react-native", "typescript"]},
]

FINDINGS = [
    {"id": "f-001", "type": "VULNERABILITY", "category": "SQL_INJECTION", "severity": "critical", "file": "models/user.py", "line": 42, "message": "User input directly interpolated into SQL query string", "repo": "payment-service", "auto_fix": True, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-002", "type": "VULNERABILITY", "category": "HARDCODED_SECRET", "severity": "critical", "file": "config/settings.py", "line": 15, "message": "AWS Secret Access Key hardcoded in source file", "repo": "payment-service", "auto_fix": True, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-003", "type": "VULNERABILITY", "category": "SQL_INJECTION", "severity": "critical", "file": "services/analytics.py", "line": 89, "message": "f-string SQL query with user-controlled parameter", "repo": "analytics-engine", "auto_fix": True, "status": "open", "created": "2026-08-07T09:10:00Z"},
    {"id": "f-004", "type": "PERFORMANCE", "category": "N_PLUS_ONE", "severity": "high", "file": "services/posts.py", "line": 156, "message": "Database query executed inside loop: 1000+ queries per request", "repo": "payment-service", "auto_fix": True, "status": "open", "created": "2026-08-08T11:00:00Z"},
    {"id": "f-005", "type": "VULNERABILITY", "category": "INSECURE_DESERIALIZATION", "severity": "high", "file": "utils/data_loader.py", "line": 23, "message": "pickle.loads() called on untrusted data", "repo": "analytics-engine", "auto_fix": True, "status": "open", "created": "2026-08-07T16:45:00Z"},
    {"id": "f-006", "type": "VULNERABILITY", "category": "WEAK_CRYPTO", "severity": "high", "file": "auth/hashing.py", "line": 8, "message": "MD5 used for password hashing — cryptographically broken", "repo": "auth-gateway", "auto_fix": True, "status": "in_progress", "created": "2026-08-06T10:30:00Z"},
    {"id": "f-007", "type": "PERFORMANCE", "category": "MEMORY_LEAK", "severity": "high", "file": "services/file_processor.py", "line": 67, "message": "File handle opened without context manager — resource leak", "repo": "notification-service", "auto_fix": True, "status": "open", "created": "2026-08-08T13:15:00Z"},
    {"id": "f-008", "type": "VULNERABILITY", "category": "COMMAND_INJECTION", "severity": "high", "file": "utils/deploy.py", "line": 34, "message": "os.system() called with user-controlled input", "repo": "analytics-engine", "auto_fix": True, "status": "open", "created": "2026-08-07T08:00:00Z"},
    {"id": "f-009", "type": "MAINTAINABILITY", "category": "HIGH_COMPLEXITY", "severity": "medium", "file": "services/billing.py", "line": 1, "message": "Cyclomatic complexity of 24 exceeds threshold of 10", "repo": "payment-service", "auto_fix": False, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-010", "type": "MAINTAINABILITY", "category": "CODE_DUPLICATION", "severity": "medium", "file": "controllers/auth_controller.py", "line": 45, "message": "340 lines duplicated across 5 files — extract to shared utility", "repo": "auth-gateway", "auto_fix": False, "status": "open", "created": "2026-08-06T10:30:00Z"},
    {"id": "f-011", "type": "COMPLIANCE", "category": "GDPR_PII_IN_LOGS", "severity": "medium", "file": "services/user_service.py", "line": 78, "message": "User email address written to application logs", "repo": "user-management", "auto_fix": True, "status": "open", "created": "2026-08-05T12:00:00Z"},
    {"id": "f-012", "type": "PERFORMANCE", "category": "DEAD_CODE", "severity": "medium", "file": "utils/legacy_helpers.py", "line": 1, "message": "12 unused functions detected — 340 lines of dead code", "repo": "payment-service", "auto_fix": True, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-013", "type": "MAINTAINABILITY", "category": "DEEP_NESTING", "severity": "medium", "file": "services/order_processor.py", "line": 112, "message": "Nesting depth of 7 exceeds maximum of 4", "repo": "payment-service", "auto_fix": False, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-014", "type": "VULNERABILITY", "category": "SSL_VERIFY_DISABLED", "severity": "medium", "file": "clients/api_client.py", "line": 19, "message": "SSL verification disabled: requests.get(url, verify=False)", "repo": "notification-service", "auto_fix": True, "status": "open", "created": "2026-08-08T13:15:00Z"},
    {"id": "f-015", "type": "MAINTAINABILITY", "category": "MAGIC_NUMBERS", "severity": "low", "file": "services/pricing.py", "line": 56, "message": "Magic number 0.18 used without explanation — extract to constant", "repo": "payment-service", "auto_fix": False, "status": "open", "created": "2026-08-08T14:20:00Z"},
    {"id": "f-016", "type": "MAINTAINABILITY", "category": "MISSING_ERROR_HANDLING", "severity": "low", "file": "services/email_sender.py", "line": 23, "message": "External API call without try-except error handling", "repo": "notification-service", "auto_fix": True, "status": "open", "created": "2026-08-08T13:15:00Z"},
    {"id": "f-017", "type": "MAINTAINABILITY", "category": "LONG_FUNCTION", "severity": "low", "file": "services/report_generator.py", "line": 1, "message": "Function generate_report() is 187 lines — exceeds 50-line threshold", "repo": "analytics-engine", "auto_fix": False, "status": "open", "created": "2026-08-07T09:10:00Z"},
]

HOTSPOTS = [
    {"file": "services/billing.py", "repo": "payment-service", "complexity": 24, "churn": 47, "bugs": 8, "risk_score": 94, "risk_level": "critical"},
    {"file": "models/user.py", "repo": "payment-service", "complexity": 18, "churn": 35, "bugs": 6, "risk_score": 87, "risk_level": "critical"},
    {"file": "services/analytics.py", "repo": "analytics-engine", "complexity": 21, "churn": 42, "bugs": 5, "risk_score": 82, "risk_level": "high"},
    {"file": "utils/data_loader.py", "repo": "analytics-engine", "complexity": 15, "churn": 28, "bugs": 4, "risk_score": 74, "risk_level": "high"},
    {"file": "services/order_processor.py", "repo": "payment-service", "complexity": 19, "churn": 22, "bugs": 3, "risk_score": 68, "risk_level": "high"},
    {"file": "controllers/auth_controller.py", "repo": "auth-gateway", "complexity": 12, "churn": 18, "bugs": 3, "risk_score": 55, "risk_level": "medium"},
    {"file": "services/file_processor.py", "repo": "notification-service", "complexity": 10, "churn": 15, "bugs": 2, "risk_score": 48, "risk_level": "medium"},
    {"file": "services/user_service.py", "repo": "user-management", "complexity": 8, "churn": 12, "bugs": 1, "risk_score": 32, "risk_level": "low"},
    {"file": "utils/helpers.py", "repo": "auth-gateway", "complexity": 6, "churn": 8, "bugs": 1, "risk_score": 25, "risk_level": "low"},
    {"file": "services/email_sender.py", "repo": "notification-service", "complexity": 5, "churn": 6, "bugs": 0, "risk_score": 18, "risk_level": "low"},
]

KNOWLEDGE_SILOS = [
    {"module": "payment-processor", "repo": "payment-service", "owner": "Alice Chen", "only_dev_count": 1, "risk": "critical", "recommendation": "Pair Alice with 2 junior devs for knowledge transfer. Module handles ₹50Cr+ transactions monthly."},
    {"module": "fraud-detection", "repo": "payment-service", "owner": "Bob Martinez", "only_dev_count": 1, "risk": "high", "recommendation": "Schedule 3 knowledge transfer sessions. Complex ML pipeline with no documentation."},
    {"module": "analytics-pipeline", "repo": "analytics-engine", "owner": "Diana Patel", "only_dev_count": 1, "risk": "high", "recommendation": "Create architecture documentation and pair with Ethan for cross-training."},
    {"module": "notification-engine", "repo": "notification-service", "owner": "Fiona Walsh", "only_dev_count": 2, "risk": "medium", "recommendation": "Adequate coverage but consider adding a third team member."},
]


# ─────────────────────────────────────────────
# API Endpoints
# ─────────────────────────────────────────────

@router.get("/overview")
async def get_overview():
    """Main dashboard overview with key metrics and summary data."""
    return {
        "stats": {
            "total_repositories": len(REPOSITORIES),
            "total_findings": sum(r["total_findings"] for r in REPOSITORIES),
            "critical_count": sum(r["critical"] for r in REPOSITORIES),
            "high_count": sum(r["high"] for r in REPOSITORIES),
            "medium_count": sum(r["medium"] for r in REPOSITORIES),
            "low_count": sum(r["low"] for r in REPOSITORIES),
            "auto_fixes_applied": 127,
            "auto_fix_success_rate": 94.2,
            "average_health_score": round(sum(r["health_score"] for r in REPOSITORIES) / len(REPOSITORIES), 1),
            "total_lines_of_code": sum(r["lines_of_code"] for r in REPOSITORIES),
            "prs_analyzed_today": 34,
            "avg_analysis_time_ms": 2400,
        },
        "trends": {
            "findings_change": -12.5,
            "health_change": 4.2,
            "coverage_change": 6.8,
            "fixes_change": 23.1,
        },
        "repositories": REPOSITORIES,
        "recent_findings": FINDINGS[:10],
        "hotspots": HOTSPOTS,
        "developer_leaderboard": DEVELOPERS[:8],
        "knowledge_silos": KNOWLEDGE_SILOS,
    }


@router.get("/trends")
async def get_trends():
    """Vulnerability and code health trends over the last 6 months."""
    return {
        "vulnerability_trend": [
            {"month": "Mar 2026", "critical": 8, "high": 15, "medium": 22, "low": 30, "total": 75},
            {"month": "Apr 2026", "critical": 6, "high": 13, "medium": 20, "low": 28, "total": 67},
            {"month": "May 2026", "critical": 5, "high": 11, "medium": 18, "low": 25, "total": 59},
            {"month": "Jun 2026", "critical": 4, "high": 10, "medium": 16, "low": 22, "total": 52},
            {"month": "Jul 2026", "critical": 3, "high": 9, "medium": 14, "low": 20, "total": 46},
            {"month": "Aug 2026", "critical": 3, "high": 8, "medium": 12, "low": 18, "total": 41},
        ],
        "health_score_trend": [
            {"month": "Mar 2026", "score": 52},
            {"month": "Apr 2026", "score": 56},
            {"month": "May 2026", "score": 61},
            {"month": "Jun 2026", "score": 64},
            {"month": "Jul 2026", "score": 67},
            {"month": "Aug 2026", "score": 72},
        ],
        "debt_trend": [
            {"month": "Mar 2026", "accumulated": 340, "paid_down": 120},
            {"month": "Apr 2026", "accumulated": 310, "paid_down": 145},
            {"month": "May 2026", "accumulated": 285, "paid_down": 160},
            {"month": "Jun 2026", "accumulated": 260, "paid_down": 175},
            {"month": "Jul 2026", "accumulated": 240, "paid_down": 190},
            {"month": "Aug 2026", "accumulated": 220, "paid_down": 200},
        ],
        "coverage_trend": [
            {"month": "Mar 2026", "coverage": 48.2},
            {"month": "Apr 2026", "coverage": 52.1},
            {"month": "May 2026", "coverage": 55.8},
            {"month": "Jun 2026", "coverage": 59.3},
            {"month": "Jul 2026", "coverage": 62.7},
            {"month": "Aug 2026", "coverage": 65.4},
        ],
    }


@router.get("/leaderboard")
async def get_leaderboard():
    """Developer leaderboard with quality scores and badges."""
    return {
        "developers": DEVELOPERS,
        "top_reviewers": [
            {"name": "Charlie Kim", "reviews": 234, "avg_review_time_hrs": 1.2},
            {"name": "Alice Chen", "reviews": 198, "avg_review_time_hrs": 0.8},
            {"name": "Hannah Brooks", "reviews": 167, "avg_review_time_hrs": 1.5},
        ],
        "most_improved": [
            {"name": "Ivan Petrov", "score_change": 12.4, "period": "last 30 days"},
            {"name": "Julia Fernandez", "score_change": 8.7, "period": "last 30 days"},
        ],
    }


@router.get("/compliance")
async def get_compliance():
    """Compliance status across all frameworks."""
    return {
        "frameworks": [
            {
                "name": "GDPR",
                "status": "compliant",
                "score": 94,
                "total_controls": 48,
                "passed": 45,
                "failed": 1,
                "at_risk": 2,
                "violations": [
                    {"rule": "PII in logs", "file": "services/user_service.py", "repo": "user-management", "severity": "medium"}
                ],
                "last_audit": "2026-07-15T00:00:00Z",
            },
            {
                "name": "HIPAA",
                "status": "at_risk",
                "score": 78,
                "total_controls": 36,
                "passed": 28,
                "failed": 3,
                "at_risk": 5,
                "violations": [
                    {"rule": "Unencrypted PHI storage", "file": "models/patient.py", "repo": "analytics-engine", "severity": "critical"},
                    {"rule": "Missing access logs", "file": "services/health_records.py", "repo": "analytics-engine", "severity": "high"},
                    {"rule": "No data retention policy", "file": "config/settings.py", "repo": "analytics-engine", "severity": "high"},
                ],
                "last_audit": "2026-07-20T00:00:00Z",
            },
            {
                "name": "SOC 2",
                "status": "compliant",
                "score": 91,
                "total_controls": 54,
                "passed": 49,
                "failed": 2,
                "at_risk": 3,
                "violations": [
                    {"rule": "Missing audit log rotation", "file": "infra/logging.py", "repo": "auth-gateway", "severity": "medium"},
                    {"rule": "Incomplete access reviews", "file": "auth/rbac.py", "repo": "auth-gateway", "severity": "medium"},
                ],
                "last_audit": "2026-08-01T00:00:00Z",
            },
            {
                "name": "PCI DSS",
                "status": "at_risk",
                "score": 72,
                "total_controls": 42,
                "passed": 30,
                "failed": 5,
                "at_risk": 7,
                "violations": [
                    {"rule": "Card data in memory unencrypted", "file": "services/payment.py", "repo": "payment-service", "severity": "critical"},
                    {"rule": "Missing network segmentation", "file": "infra/network.py", "repo": "payment-service", "severity": "high"},
                    {"rule": "Insufficient key rotation", "file": "config/keys.py", "repo": "payment-service", "severity": "high"},
                    {"rule": "Missing intrusion detection", "file": "infra/security.py", "repo": "payment-service", "severity": "high"},
                    {"rule": "Incomplete cardholder data inventory", "file": "docs/data_flow.md", "repo": "payment-service", "severity": "medium"},
                ],
                "last_audit": "2026-07-25T00:00:00Z",
            },
        ],
        "overall_compliance_score": 84,
        "next_audit_date": "2026-09-15T00:00:00Z",
        "remediation_timeline": [
            {"task": "Encrypt PHI at rest", "deadline": "2026-08-20", "assigned_to": "Bob Martinez", "priority": "critical"},
            {"task": "Implement card data encryption", "deadline": "2026-08-25", "assigned_to": "Alice Chen", "priority": "critical"},
            {"task": "Add access logging", "deadline": "2026-09-01", "assigned_to": "Ethan Nguyen", "priority": "high"},
            {"task": "Network segmentation review", "deadline": "2026-09-10", "assigned_to": "Ethan Nguyen", "priority": "high"},
        ],
    }


@router.get("/findings")
async def get_all_findings():
    """All findings across all repositories."""
    return {
        "findings": FINDINGS,
        "summary": {
            "total": len(FINDINGS),
            "critical": len([f for f in FINDINGS if f["severity"] == "critical"]),
            "high": len([f for f in FINDINGS if f["severity"] == "high"]),
            "medium": len([f for f in FINDINGS if f["severity"] == "medium"]),
            "low": len([f for f in FINDINGS if f["severity"] == "low"]),
            "auto_fixable": len([f for f in FINDINGS if f["auto_fix"]]),
            "open": len([f for f in FINDINGS if f["status"] == "open"]),
        },
    }


@router.get("/team")
async def get_team_intelligence():
    """Team intelligence data: expertise mapping, silos, pairings."""
    return {
        "developers": DEVELOPERS,
        "knowledge_silos": KNOWLEDGE_SILOS,
        "expertise_matrix": {
            "security": ["Alice Chen", "Bob Martinez"],
            "backend": ["Alice Chen", "Bob Martinez", "Fiona Walsh", "Ivan Petrov"],
            "frontend": ["Charlie Kim", "George Liu", "Julia Fernandez"],
            "devops": ["Ethan Nguyen"],
            "ml": ["Diana Patel"],
            "testing": ["Hannah Brooks", "Charlie Kim"],
            "databases": ["Bob Martinez", "Ivan Petrov"],
        },
        "suggested_pairings": [
            {"pr": "PR #247: Payment refund logic", "senior": "Alice Chen", "junior": "Ivan Petrov", "reason": "Ivan needs exposure to payment module"},
            {"pr": "PR #251: Analytics pipeline refactor", "senior": "Diana Patel", "junior": "George Liu", "reason": "George expanding into data engineering"},
            {"pr": "PR #253: Auth token rotation", "senior": "Bob Martinez", "junior": "Julia Fernandez", "reason": "Julia learning security patterns"},
        ],
        "onboarding_progress": [
            {"developer": "Ivan Petrov", "joined": "2026-05-15", "codebase_coverage": 42, "modules_reviewed": 8, "total_modules": 19, "estimated_independence": "2026-10-15"},
            {"developer": "Julia Fernandez", "joined": "2026-06-01", "codebase_coverage": 35, "modules_reviewed": 6, "total_modules": 19, "estimated_independence": "2026-11-01"},
        ],
    }
