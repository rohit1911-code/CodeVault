export type Severity = 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';
export type FindingStatus = 'OPEN' | 'FIXED' | 'IGNORED';

export interface Finding {
  id: string;
  repoId: string;
  type: string;
  message: string;
  file: string;
  line: number;
  severity: Severity;
  status: FindingStatus;
  isAutoFixable: boolean;
  createdAt: string;
}

export interface Repository {
  id: string;
  name: string;
  healthScore: number;
  languages: string[];
  lastScan: string;
  findingsCount: number;
  status: 'HEALTHY' | 'AT_RISK' | 'CRITICAL';
}

export interface Developer {
  id: string;
  name: string;
  avatar: string;
  qualityScore: number;
  prsMerged: number;
  issuesFixed: number;
  badges: string[];
}

export interface ComplianceStatus {
  id: string;
  name: string;
  status: 'COMPLIANT' | 'AT_RISK' | 'VIOLATION';
  score: number;
  issueCount: number;
}

export interface VulnerabilityTrend {
  date: string;
  CRITICAL: number;
  HIGH: number;
  MEDIUM: number;
  LOW: number;
}

export interface Hotspot {
  id: string;
  file: string;
  complexity: number;
  issueCount: number;
  riskLevel: Severity;
}
