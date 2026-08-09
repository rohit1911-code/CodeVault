import React, { useState } from 'react';
import { Code2, Play, AlertCircle, CheckCircle2, Wrench } from 'lucide-react';

export const AnalysisView: React.FC = () => {
  const [code, setCode] = useState('// Paste your code here for instant security analysis\n\nfunction authenticate(req) {\n  const query = "SELECT * FROM users WHERE username = \'" + req.body.username + "\'";\n  db.execute(query);\n}');
  const [language, setLanguage] = useState('javascript');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [results, setResults] = useState<any>(null);

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    // Simulate API call
    setTimeout(() => {
      setResults({
        findings: [
          {
            type: 'SQL Injection',
            severity: 'CRITICAL',
            message: 'Unsanitized user input concatenated directly into SQL query',
            line: 4,
            fix: 'const query = "SELECT * FROM users WHERE username = ?";\n  db.execute(query, [req.body.username]);'
          }
        ]
      });
      setIsAnalyzing(false);
    }, 1500);
  };

  return (
    <div className="flex flex-col gap-6 animate-fade-in h-full pb-6">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold mb-1">Snippet Analysis</h1>
          <p className="text-secondary">Instantly analyze code snippets for vulnerabilities.</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 flex-1 min-h-[500px]">
        {/* Editor Side */}
        <div className="glass-card flex flex-col">
          <div className="flex justify-between items-center mb-4">
            <select 
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="bg-surface-elevated border border-border-subtle rounded px-3 py-1.5 text-sm text-primary-text focus:outline-none focus:border-primary"
            >
              <option value="javascript">JavaScript</option>
              <option value="typescript">TypeScript</option>
              <option value="python">Python</option>
              <option value="java">Java</option>
              <option value="go">Go</option>
            </select>
            
            <button 
              onClick={handleAnalyze} 
              disabled={isAnalyzing || !code.trim()}
              className="btn btn-primary"
            >
              {isAnalyzing ? (
                <span className="flex items-center gap-2">
                  <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                  Analyzing...
                </span>
              ) : (
                <span className="flex items-center gap-2">
                  <Play size={16} /> Analyze Code
                </span>
              )}
            </button>
          </div>
          
          <textarea
            value={code}
            onChange={(e) => setCode(e.target.value)}
            className="flex-1 w-full bg-surface-elevated border border-border-subtle rounded-lg p-4 font-mono text-sm text-primary-text focus:outline-none focus:border-primary resize-none"
            spellCheck="false"
          />
        </div>

        {/* Results Side */}
        <div className="glass-card flex flex-col bg-surface-elevated/50">
          <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
            <Code2 size={20} className="text-primary" />
            Analysis Results
          </h3>
          
          {!results && !isAnalyzing ? (
            <div className="flex-1 flex flex-col items-center justify-center text-center text-secondary p-8 border-2 border-dashed border-border-subtle rounded-lg">
              <Code2 size={48} className="mb-4 opacity-20" />
              <p>Paste code and click Analyze to view security findings and auto-fix suggestions.</p>
            </div>
          ) : isAnalyzing ? (
            <div className="flex-1 flex flex-col items-center justify-center text-center">
              <div className="w-16 h-16 border-4 border-primary/20 border-t-primary rounded-full animate-spin mb-6"></div>
              <p className="text-lg font-medium animate-pulse text-primary">Running security checks...</p>
              <p className="text-sm text-secondary mt-2">Checking against OWASP Top 10</p>
            </div>
          ) : results.findings.length === 0 ? (
            <div className="flex-1 flex flex-col items-center justify-center text-center text-success p-8 border border-success/20 bg-success-glow/5 rounded-lg">
              <CheckCircle2 size={48} className="mb-4" />
              <h4 className="text-xl font-bold mb-2">No Vulnerabilities Found</h4>
              <p className="text-sm opacity-80">This code snippet looks secure based on our current ruleset.</p>
            </div>
          ) : (
            <div className="flex flex-col gap-4 overflow-y-auto pr-2">
              {results.findings.map((finding: any, idx: number) => (
                <div key={idx} className="bg-surface border border-danger/30 rounded-lg overflow-hidden animate-slide-up">
                  <div className="p-4 border-b border-border-subtle bg-danger-glow/5">
                    <div className="flex justify-between items-start mb-2">
                      <div className="flex items-center gap-2">
                        <AlertCircle size={18} className="text-danger" />
                        <h4 className="font-bold text-danger">{finding.type}</h4>
                      </div>
                      <span className="badge badge-critical">{finding.severity}</span>
                    </div>
                    <p className="text-sm text-secondary mb-2">{finding.message}</p>
                    <p className="text-xs font-mono bg-surface-elevated px-2 py-1 rounded inline-block">Line: {finding.line}</p>
                  </div>
                  
                  {finding.fix && (
                    <div className="p-4 bg-surface">
                      <h5 className="text-sm font-semibold mb-2 flex items-center gap-2 text-success">
                        <Wrench size={14} /> Suggested Fix
                      </h5>
                      <pre className="text-xs font-mono p-3 bg-surface-elevated rounded border border-success/20 text-success overflow-x-auto">
                        {finding.fix}
                      </pre>
                      <button className="btn btn-primary w-full mt-3 text-sm py-1.5">Apply Fix</button>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
