import React from 'react';
import { mockDevelopers } from '../data/mockData';
import { Users, BookOpen, GitMerge, CheckCircle, AlertTriangle } from 'lucide-react';

export const TeamView: React.FC = () => {
  return (
    <div className="flex flex-col gap-6 animate-fade-in">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold mb-1">Team Intelligence</h1>
          <p className="text-secondary">Analyze developer expertise, review patterns, and knowledge silos.</p>
        </div>
        <button className="btn btn-primary">Invite Member</button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Knowledge Silos Warning */}
        <div className="glass-card lg:col-span-1 border-warning/30 relative overflow-hidden">
          <div className="absolute top-0 right-0 p-4 opacity-10">
            <AlertTriangle size={100} className="text-warning" />
          </div>
          <h3 className="text-lg font-semibold flex items-center gap-2 mb-4 text-warning">
            <AlertTriangle size={18} /> Knowledge Silos
          </h3>
          <p className="text-sm text-secondary mb-4">
            Critical components are heavily dependent on single developers.
          </p>
          
          <div className="flex flex-col gap-3">
            <div className="bg-surface-elevated p-3 rounded border border-border-subtle">
              <div className="text-sm font-semibold mb-1">payment-gateway/core</div>
              <div className="text-xs text-secondary flex justify-between">
                <span>Primary: Alex Chen (92% commits)</span>
                <span className="text-danger font-medium">High Risk</span>
              </div>
            </div>
            <div className="bg-surface-elevated p-3 rounded border border-border-subtle">
              <div className="text-sm font-semibold mb-1">auth-service/oauth</div>
              <div className="text-xs text-secondary flex justify-between">
                <span>Primary: Sarah Jenkins (85% commits)</span>
                <span className="text-warning font-medium">Medium Risk</span>
              </div>
            </div>
          </div>
        </div>

        {/* Training Progress */}
        <div className="glass-card lg:col-span-2">
          <h3 className="text-lg font-semibold flex items-center gap-2 mb-4">
            <BookOpen size={18} className="text-info" /> Security Training Completion
          </h3>
          
          <div className="flex flex-col gap-4">
            {mockDevelopers.slice(0, 3).map((dev, idx) => {
              const progress = [100, 75, 40][idx];
              return (
                <div key={dev.id} className="flex items-center gap-4">
                  <img src={dev.avatar} alt={dev.name} className="w-8 h-8 rounded-full" />
                  <div className="w-32 text-sm font-medium">{dev.name}</div>
                  <div className="flex-1">
                    <div className="w-full bg-surface-elevated h-2 rounded-full overflow-hidden">
                      <div 
                        className="h-full rounded-full transition-all duration-1000 ease-out" 
                        style={{ 
                          width: `${progress}%`,
                          backgroundColor: progress === 100 ? 'var(--success)' : progress > 50 ? 'var(--warning)' : 'var(--primary)',
                          boxShadow: `0 0 10px ${progress === 100 ? 'var(--success-glow)' : 'transparent'}`
                        }}
                      />
                    </div>
                  </div>
                  <div className="w-12 text-right text-xs font-semibold">{progress}%</div>
                </div>
              );
            })}
          </div>
        </div>
      </div>

      {/* Developer Roster */}
      <div className="glass-card">
        <h3 className="text-lg font-semibold flex items-center gap-2 mb-6">
          <Users size={18} className="text-primary" /> Developer Matrix
        </h3>
        
        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Developer</th>
                <th>Quality Score</th>
                <th>PRs Merged</th>
                <th>Issues Fixed</th>
                <th>Badges</th>
              </tr>
            </thead>
            <tbody>
              {mockDevelopers.map((dev) => (
                <tr key={dev.id}>
                  <td>
                    <div className="flex items-center gap-3">
                      <img src={dev.avatar} alt={dev.name} className="w-8 h-8 rounded-full" />
                      <span className="font-semibold">{dev.name}</span>
                    </div>
                  </td>
                  <td>
                    <div className="text-success font-bold">{dev.qualityScore}</div>
                  </td>
                  <td>
                    <div className="flex items-center gap-1 text-sm text-secondary">
                      <GitMerge size={14} /> {dev.prsMerged}
                    </div>
                  </td>
                  <td>
                    <div className="text-sm font-medium">{dev.issuesFixed}</div>
                  </td>
                  <td>
                    <div className="flex flex-wrap gap-1">
                      {dev.badges.length > 0 ? (
                        dev.badges.map(badge => (
                          <span key={badge} className="text-[10px] px-2 py-0.5 rounded-full bg-primary-glow/30 text-primary border border-primary/20 flex items-center gap-1">
                            <CheckCircle size={8} /> {badge}
                          </span>
                        ))
                      ) : (
                        <span className="text-xs text-muted italic">No badges yet</span>
                      )}
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
