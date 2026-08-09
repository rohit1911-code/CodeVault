# 🛡️ CodeVault

**AI-Powered Code Quality & Security Debt Analyzer for Legacy Codebases**

CodeVault is a production-ready, real-time code analysis platform that detects security vulnerabilities, performance issues, and maintainability problems in your codebase — and automatically generates fixes.

---

## 🚀 Quick Start

### Prerequisites
- **Node.js** 18+
- **Python** 3.11+
- **Docker & Docker Compose** (for PostgreSQL & Redis)

### 1. Start Infrastructure
```bash
docker-compose up -d
```
This starts PostgreSQL (port 5432) and Redis (port 6379).

### 2. Start Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
API will be available at `http://localhost:8000`
- Swagger docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`

### 3. Start Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Dashboard will be available at `http://localhost:5173`

---

## 📁 Project Structure

```
CodeVault/
├── docker-compose.yml          # PostgreSQL + Redis
├── .env.example                # Environment template
│
├── backend/                    # FastAPI + Analysis Engine
│   ├── main.py                 # API entry point
│   ├── config.py               # Configuration
│   ├── database.py             # SQLAlchemy setup
│   ├── analyzer/               # Core analysis engine
│   │   ├── engine.py           # Orchestrator
│   │   ├── security.py         # SQL injection, secrets, XSS...
│   │   ├── performance.py      # N+1 queries, memory leaks...
│   │   ├── maintainability.py  # Complexity, duplication...
│   │   ├── compliance.py       # GDPR, HIPAA, SOC2...
│   │   └── autofix.py          # Auto-fix generator
│   ├── api/                    # API routes
│   │   ├── routes/
│   │   │   ├── analyze.py      # POST /api/v1/analyze/snippet
│   │   │   ├── dashboard.py    # GET /api/v1/dashboard/*
│   │   │   ├── repositories.py # GET /api/v1/repositories/*
│   │   │   └── webhooks.py     # POST /webhook/github
│   │   └── websocket.py        # Real-time updates
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   ├── tasks/                  # Celery background tasks
│   └── tests/                  # Test suite
│
└── frontend/                   # React + Vite + TypeScript
    └── src/
        ├── components/
        │   ├── Dashboard.tsx       # Main overview
        │   ├── AnalysisView.tsx    # Code snippet analyzer
        │   ├── FindingsTable.tsx   # Vulnerability table
        │   ├── VulnerabilityChart.tsx  # Trend chart
        │   ├── SeverityDonut.tsx   # Distribution chart
        │   ├── HotspotGrid.tsx     # Risk heatmap
        │   ├── Leaderboard.tsx     # Developer rankings
        │   ├── CompliancePanel.tsx # Compliance status
        │   ├── RepositoryList.tsx  # Repo management
        │   ├── TeamView.tsx        # Team intelligence
        │   └── Sidebar.tsx         # Navigation
        ├── data/mockData.ts    # Mock data
        ├── types/index.ts      # TypeScript types
        └── index.css           # Design system
```

---

## 🔍 Core Analysis Capabilities

| Category | Detections |
|----------|-----------|
| **Security** | SQL Injection, XSS, Hardcoded Secrets, Command Injection, Weak Crypto, Insecure Deserialization, SSL Bypass |
| **Performance** | N+1 Queries, Memory Leaks, Dead Code, Unclosed Resources |
| **Maintainability** | Cyclomatic Complexity, Code Duplication, Deep Nesting, Magic Numbers, Missing Error Handling |
| **Compliance** | GDPR (PII in logs), HIPAA (encryption), SOC 2, PCI DSS |

---

## 🔑 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/analyze/snippet` | Analyze code snippet (synchronous) |
| `POST` | `/api/v1/analyze/` | Submit async analysis job |
| `GET` | `/api/v1/analyze/{job_id}` | Get analysis results |
| `GET` | `/api/v1/dashboard/overview` | Dashboard summary |
| `GET` | `/api/v1/dashboard/trends` | Vulnerability trends |
| `GET` | `/api/v1/dashboard/leaderboard` | Developer leaderboard |
| `GET` | `/api/v1/dashboard/compliance` | Compliance status |
| `POST` | `/webhook/github` | GitHub webhook receiver |
| `GET` | `/health` | Health check |

---

## 🎯 Tech Stack

- **Frontend**: React 18 + TypeScript + Vite + Tailwind CSS + Recharts
- **Backend**: Python 3.11 + FastAPI + Celery + Redis
- **Database**: PostgreSQL 15 + Redis 7
- **Analysis**: Python AST + Regex patterns
- **Infrastructure**: Docker Compose

---

## 📜 License

MIT License — Copyright 2026 CodeVault
