import { Repository, Finding, Developer, ComplianceStatus, VulnerabilityTrend, Hotspot } from '../types';

export const mockRepositories: Repository[] = [
  { id: '1', name: 'payment-service', healthScore: 85, languages: ['TypeScript', 'Go'], lastScan: '2 mins ago', findingsCount: 12, status: 'HEALTHY' },
  { id: '2', name: 'auth-gateway', healthScore: 62, languages: ['Python', 'Rust'], lastScan: '1 hr ago', findingsCount: 45, status: 'AT_RISK' },
  { id: '3', name: 'user-management', healthScore: 92, languages: ['Java'], lastScan: '3 hrs ago', findingsCount: 3, status: 'HEALTHY' },
  { id: '4', name: 'notification-service', healthScore: 41, languages: ['Node.js'], lastScan: '5 hrs ago', findingsCount: 89, status: 'CRITICAL' },
  { id: '5', name: 'analytics-engine', healthScore: 78, languages: ['Python', 'C++'], lastScan: '1 day ago', findingsCount: 22, status: 'HEALTHY' }
];

export const mockFindings: Finding[] = [
  { id: 'f1', repoId: '2', type: 'SQL Injection', message: 'Potential SQL injection via unsanitized input', file: 'models/user.py', line: 142, severity: 'CRITICAL', status: 'OPEN', isAutoFixable: true, createdAt: '2026-08-09T10:00:00Z' },
  { id: 'f2', repoId: '4', type: 'Hardcoded Secret', message: 'AWS Access Key found in plaintext', file: 'config/aws.js', line: 12, severity: 'CRITICAL', status: 'OPEN', isAutoFixable: false, createdAt: '2026-08-08T14:30:00Z' },
  { id: 'f3', repoId: '1', type: 'N+1 Query', message: 'Inefficient database querying in loop', file: 'services/payment.ts', line: 88, severity: 'MEDIUM', status: 'OPEN', isAutoFixable: true, createdAt: '2026-08-07T09:15:00Z' },
  { id: 'f4', repoId: '2', type: 'XSS Vulnerability', message: 'Unescaped user input rendered to DOM', file: 'views/profile.tsx', line: 56, severity: 'HIGH', status: 'FIXED', isAutoFixable: true, createdAt: '2026-08-06T11:20:00Z' },
  { id: 'f5', repoId: '5', type: 'Insecure Deserialization', message: 'Unsafe loading of pickled data', file: 'utils/parser.py', line: 201, severity: 'HIGH', status: 'OPEN', isAutoFixable: false, createdAt: '2026-08-05T16:45:00Z' },
];

export const mockDevelopers: Developer[] = [
  { id: 'd1', name: 'Alex Chen', avatar: 'https://i.pravatar.cc/150?u=d1', qualityScore: 98, prsMerged: 145, issuesFixed: 42, badges: ['Security Champion', 'Zero CVEs'] },
  { id: 'd2', name: 'Sarah Jenkins', avatar: 'https://i.pravatar.cc/150?u=d2', qualityScore: 94, prsMerged: 112, issuesFixed: 28, badges: ['Top Contributor'] },
  { id: 'd3', name: 'Marcus Johnson', avatar: 'https://i.pravatar.cc/150?u=d3', qualityScore: 89, prsMerged: 89, issuesFixed: 15, badges: ['Fast Reviewer'] },
  { id: 'd4', name: 'Emily Davis', avatar: 'https://i.pravatar.cc/150?u=d4', qualityScore: 85, prsMerged: 76, issuesFixed: 12, badges: [] },
  { id: 'd5', name: 'David Kim', avatar: 'https://i.pravatar.cc/150?u=d5', qualityScore: 82, prsMerged: 64, issuesFixed: 8, badges: [] },
];

export const mockCompliance: ComplianceStatus[] = [
  { id: 'c1', name: 'GDPR', status: 'COMPLIANT', score: 98, issueCount: 0 },
  { id: 'c2', name: 'SOC2', status: 'AT_RISK', score: 75, issueCount: 4 },
  { id: 'c3', name: 'HIPAA', status: 'COMPLIANT', score: 100, issueCount: 0 },
  { id: 'c4', name: 'PCI DSS', status: 'VIOLATION', score: 55, issueCount: 12 },
];

export const mockTrends: VulnerabilityTrend[] = [
  { date: 'Mar', CRITICAL: 15, HIGH: 30, MEDIUM: 45, LOW: 60 },
  { date: 'Apr', CRITICAL: 12, HIGH: 28, MEDIUM: 50, LOW: 55 },
  { date: 'May', CRITICAL: 8, HIGH: 22, MEDIUM: 40, LOW: 50 },
  { date: 'Jun', CRITICAL: 5, HIGH: 18, MEDIUM: 35, LOW: 45 },
  { date: 'Jul', CRITICAL: 3, HIGH: 12, MEDIUM: 25, LOW: 30 },
  { date: 'Aug', CRITICAL: 2, HIGH: 8, MEDIUM: 15, LOW: 20 },
];

export const mockHotspots: Hotspot[] = [
  { id: 'h1', file: 'auth-gateway/src/middleware/auth.ts', complexity: 85, issueCount: 12, riskLevel: 'CRITICAL' },
  { id: 'h2', file: 'payment-service/pkg/stripe/webhook.go', complexity: 92, issueCount: 8, riskLevel: 'HIGH' },
  { id: 'h3', file: 'user-management/src/main/java/config.java', complexity: 45, issueCount: 4, riskLevel: 'MEDIUM' },
  { id: 'h4', file: 'notification-service/src/mailer.js', complexity: 30, issueCount: 2, riskLevel: 'LOW' },
];
