import React from 'react';
import { mockHotspots } from '../data/mockData';
import { Flame, GitPullRequest, AlertTriangle } from 'lucide-react';

const severityColors = {
  CRITICAL: 'var(--critical)',
  HIGH: 'var(--danger)',
  MEDIUM: 'var(--warning)',
  LOW: 'var(--success)'
};

export const HotspotGrid: React.FC = () => {
  return (
    <div className="animate-slide-up" style={{ animationDelay: '0.5s' }}>
      <div className="mb-4">
        <h3 className="text-lg font-semibold flex items-center gap-2">
          <Flame size={18} className="text-danger" />
          Risk Hotspots
        </h3>
        <p className="text-sm text-secondary">High complexity files with multiple issues</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {mockHotspots.map((hotspot) => (
          <div 
            key={hotspot.id} 
            className="glass-card flex flex-col gap-3 transition-transform hover:scale-[1.02]"
            style={{ 
              borderLeft: `4px solid ${severityColors[hotspot.riskLevel]}`,
            }}
          >
            <div className="flex justify-between items-start">
              <span className="font-mono text-xs text-primary-text truncate max-w-[80%] bg-surface-elevated p-1 rounded">
                {hotspot.file}
              </span>
              <span className={`badge badge-${hotspot.riskLevel.toLowerCase()}`}>
                {hotspot.riskLevel}
              </span>
            </div>

            <div className="flex gap-4 mt-2">
              <div className="flex flex-col">
                <span className="text-xs text-secondary flex items-center gap-1">
                  <GitPullRequest size={12} /> Complexity
                </span>
                <span className="text-lg font-bold">{hotspot.complexity}</span>
              </div>
              <div className="flex flex-col">
                <span className="text-xs text-secondary flex items-center gap-1">
                  <AlertTriangle size={12} /> Issues
                </span>
                <span className="text-lg font-bold text-danger">{hotspot.issueCount}</span>
              </div>
            </div>
            
            <div className="w-full bg-surface-elevated h-1.5 rounded-full mt-2 overflow-hidden">
              <div 
                className="h-full rounded-full" 
                style={{ 
                  width: `${hotspot.complexity}%`,
                  backgroundColor: severityColors[hotspot.riskLevel],
                  boxShadow: `0 0 10px ${severityColors[hotspot.riskLevel]}`
                }} 
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
