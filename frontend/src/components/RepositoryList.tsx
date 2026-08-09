import React from 'react';
import { mockRepositories } from '../data/mockData';
import { FolderGit2, Search, Filter, Shield } from 'lucide-react';

export const RepositoryList: React.FC = () => {
  return (
    <div className="flex flex-col gap-6 animate-fade-in">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold mb-1">Repositories</h1>
          <p className="text-secondary">Manage and monitor your connected codebases.</p>
        </div>
        <div className="flex gap-3">
          <button className="btn btn-primary">Connect Repository</button>
        </div>
      </div>

      <div className="glass-card flex-1">
        <div className="flex justify-between items-center mb-6">
          <div className="flex gap-4 items-center w-full max-w-md relative">
            <Search size={18} className="absolute left-3 text-secondary" />
            <input 
              type="text" 
              placeholder="Search repositories..." 
              className="w-full bg-surface border border-border-subtle rounded-lg py-2 pl-10 pr-4 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary text-primary-text"
            />
          </div>
          <button className="btn btn-secondary text-sm">
            <Filter size={16} /> Filter
          </button>
        </div>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Repository</th>
                <th>Health Score</th>
                <th>Languages</th>
                <th>Last Scan</th>
                <th>Findings</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {mockRepositories.map((repo) => (
                <tr key={repo.id} className="cursor-pointer">
                  <td>
                    <div className="flex items-center gap-3">
                      <div className="p-2 bg-surface-elevated rounded border border-border-subtle">
                        <FolderGit2 size={16} className="text-primary" />
                      </div>
                      <span className="font-semibold">{repo.name}</span>
                    </div>
                  </td>
                  <td>
                    <div className="flex items-center gap-2">
                      <span className="text-sm font-medium w-6">{repo.healthScore}</span>
                      <div className="w-24 h-1.5 bg-surface-elevated rounded-full overflow-hidden">
                        <div 
                          className="h-full rounded-full" 
                          style={{ 
                            width: `${repo.healthScore}%`,
                            backgroundColor: repo.healthScore > 80 ? 'var(--success)' : repo.healthScore > 50 ? 'var(--warning)' : 'var(--critical)'
                          }} 
                        />
                      </div>
                    </div>
                  </td>
                  <td>
                    <div className="flex gap-1">
                      {repo.languages.map(lang => (
                        <span key={lang} className="text-xs bg-surface-elevated px-2 py-1 rounded border border-border-subtle">
                          {lang}
                        </span>
                      ))}
                    </div>
                  </td>
                  <td className="text-sm text-secondary">{repo.lastScan}</td>
                  <td>
                    <div className="flex items-center gap-1 text-sm font-medium">
                      <Shield size={14} className={repo.findingsCount > 0 ? 'text-warning' : 'text-success'} />
                      {repo.findingsCount}
                    </div>
                  </td>
                  <td>
                    <span className={`badge badge-${repo.status === 'HEALTHY' ? 'low' : repo.status === 'AT_RISK' ? 'medium' : 'critical'}`}>
                      {repo.status.replace('_', ' ')}
                    </span>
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
