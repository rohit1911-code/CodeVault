import React from 'react';
import { mockFindings } from '../data/mockData';
import { ShieldAlert, Terminal, Wrench } from 'lucide-react';

export const FindingsTable: React.FC = () => {
  return (
    <div className="glass-card overflow-hidden animate-slide-up" style={{ animationDelay: '0.4s' }}>
      <div className="flex justify-between items-center mb-6">
        <div>
          <h3 className="text-lg font-semibold flex items-center gap-2">
            <ShieldAlert size={18} className="text-warning" />
            Recent Findings
          </h3>
          <p className="text-sm text-secondary">Latest security vulnerabilities detected</p>
        </div>
        <button className="btn btn-secondary text-sm">View All</button>
      </div>

      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Severity</th>
              <th>Type</th>
              <th>Location</th>
              <th>Details</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {mockFindings.slice(0, 5).map((finding) => (
              <tr key={finding.id} className="group">
                <td>
                  <span className={`badge badge-${finding.severity.toLowerCase()}`}>
                    {finding.severity}
                  </span>
                </td>
                <td className="font-medium">{finding.type}</td>
                <td>
                  <div className="flex items-center gap-2 text-sm font-mono text-secondary">
                    <Terminal size={14} />
                    {finding.file}:{finding.line}
                  </div>
                </td>
                <td className="text-secondary text-sm max-w-[250px] truncate">
                  {finding.message}
                </td>
                <td>
                  {finding.isAutoFixable ? (
                    <button className="btn btn-primary text-xs py-1 px-3 opacity-0 group-hover:opacity-100 transition-opacity">
                      <Wrench size={12} />
                      Apply Fix
                    </button>
                  ) : (
                    <span className="text-xs text-muted">Manual Review</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
