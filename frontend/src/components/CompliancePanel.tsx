import React from 'react';
import { mockCompliance } from '../data/mockData';
import { FileCheck, ShieldAlert, CheckCircle, AlertTriangle } from 'lucide-react';

export const CompliancePanel: React.FC = () => {
  return (
    <div className="glass-card animate-slide-up" style={{ animationDelay: '0.7s' }}>
      <div className="flex justify-between items-center mb-6">
        <div>
          <h3 className="text-lg font-semibold flex items-center gap-2">
            <FileCheck size={18} className="text-info" />
            Compliance Status
          </h3>
          <p className="text-sm text-secondary">Regulatory framework adherence</p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4">
        {mockCompliance.map((comp) => {
          const isCompliant = comp.status === 'COMPLIANT';
          const isAtRisk = comp.status === 'AT_RISK';
          const isViolation = comp.status === 'VIOLATION';
          
          let icon = <CheckCircle size={16} className="text-success" />;
          let statusColor = 'var(--success)';
          let pulseClass = '';
          
          if (isAtRisk) {
            icon = <AlertTriangle size={16} className="text-warning" />;
            statusColor = 'var(--warning)';
          } else if (isViolation) {
            icon = <ShieldAlert size={16} className="text-danger" />;
            statusColor = 'var(--critical)';
            pulseClass = 'animate-pulse';
          }

          return (
            <div key={comp.id} className="bg-surface-elevated p-4 rounded-lg border border-border-subtle relative overflow-hidden group">
              <div 
                className="absolute top-0 left-0 w-1 h-full" 
                style={{ backgroundColor: statusColor, boxShadow: `0 0 10px ${statusColor}` }}
              />
              
              <div className="flex justify-between items-start mb-2 pl-2">
                <h4 className="font-semibold">{comp.name}</h4>
                <div className={`flex items-center gap-1 text-xs font-medium ${pulseClass}`} style={{ color: statusColor }}>
                  {icon}
                  {comp.status.replace('_', ' ')}
                </div>
              </div>
              
              <div className="pl-2 flex justify-between items-end mt-4">
                <div>
                  <div className="text-2xl font-bold">{comp.score}%</div>
                  <div className="text-xs text-secondary">Score</div>
                </div>
                {comp.issueCount > 0 && (
                  <div className="text-right">
                    <div className="text-sm font-semibold text-danger">{comp.issueCount}</div>
                    <div className="text-xs text-secondary">Issues</div>
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
