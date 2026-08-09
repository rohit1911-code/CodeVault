import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, ForeignKey, Text, JSON, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from database import Base

class Repository(Base):
    __tablename__ = "repositories"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, index=True, nullable=False)
    url = Column(String, unique=True, nullable=False)
    health_score = Column(Float, default=100.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    pull_requests = relationship("PullRequest", back_populates="repository")
    metrics = relationship("CodeMetric", back_populates="repository")
    findings = relationship("CodeFinding", back_populates="repository")

class PullRequest(Base):
    __tablename__ = "pull_requests"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False)
    pr_number = Column(Integer, nullable=False)
    title = Column(String, nullable=False)
    author_id = Column(UUID(as_uuid=True), ForeignKey("developers.id"), nullable=False)
    status = Column(String, default="open")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    repository = relationship("Repository", back_populates="pull_requests")
    author = relationship("Developer", back_populates="pull_requests")
    findings = relationship("CodeFinding", back_populates="pull_request")

class CodeFinding(Base):
    __tablename__ = "code_findings"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False)
    pull_request_id = Column(UUID(as_uuid=True), ForeignKey("pull_requests.id"), nullable=True)
    type = Column(String, nullable=False) # security, maintainability, performance
    severity = Column(String, nullable=False) # critical, high, medium, low
    file_path = Column(String, nullable=False)
    line_number = Column(Integer, nullable=False)
    message = Column(Text, nullable=False)
    code_snippet = Column(Text, nullable=True)
    remediation = Column(Text, nullable=True)
    status = Column(String, default="open")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    repository = relationship("Repository", back_populates="findings")
    pull_request = relationship("PullRequest", back_populates="findings")

class CodeMetric(Base):
    __tablename__ = "code_metrics"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    cyclomatic_complexity_avg = Column(Float, nullable=True)
    duplication_percentage = Column(Float, nullable=True)
    test_coverage = Column(Float, nullable=True)
    technical_debt_ratio = Column(Float, nullable=True)
    
    repository = relationship("Repository", back_populates="metrics")

class Vulnerability(Base):
    __tablename__ = "vulnerabilities"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cve_id = Column(String, nullable=True)
    finding_id = Column(UUID(as_uuid=True), ForeignKey("code_findings.id"), nullable=False)
    cvss_score = Column(Float, nullable=True)
    description = Column(Text, nullable=True)

class Developer(Base):
    __tablename__ = "developers"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    quality_score = Column(Float, default=100.0)
    
    pull_requests = relationship("PullRequest", back_populates="author")
    knowledge_silos = relationship("KnowledgeSilo", back_populates="developer")

class KnowledgeSilo(Base):
    __tablename__ = "knowledge_silos"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    developer_id = Column(UUID(as_uuid=True), ForeignKey("developers.id"), nullable=False)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False)
    file_pattern = Column(String, nullable=False)
    ownership_percentage = Column(Float, nullable=False)
    
    developer = relationship("Developer", back_populates="knowledge_silos")

class ComplianceViolation(Base):
    __tablename__ = "compliance_violations"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False)
    framework = Column(String, nullable=False) # GDPR, HIPAA, SOC2, PCI DSS
    rule_id = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String, default="open")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    action = Column(String, nullable=False)
    actor = Column(String, nullable=False)
    resource = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(JSON, nullable=True)
