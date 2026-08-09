import React from 'react';
import { MetricCard } from './MetricCard';
import { VulnerabilityChart } from './VulnerabilityChart';
import { SeverityDonut } from './SeverityDonut';
import { FindingsTable } from './FindingsTable';
import { HotspotGrid } from './HotspotGrid';
import { Leaderboard } from './Leaderboard';
import { CompliancePanel } from './CompliancePanel';
import { FolderGit2, ShieldAlert, Activity, CheckSquare } from 'lucide-react';

export const Dashboard: React.FC = () => {
  return (
    <div className="flex flex-col gap-6 animate-fade-in">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold mb-1">Overview</h1>
          <p className="text-secondary">Welcome back. Here's your security posture at a glance.</p>
        </div>
        <div className="flex gap-3">
          <button className="btn btn-secondary">Generate Report</button>
          <button className="btn btn-primary">Run Global Scan</button>
        </div>
      </div>

      {/* Top Stats Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard 
          title="Total Repositories" 
          value={124} 
          trend={5} 
          icon={FolderGit2} 
          type="info" 
        />
        <MetricCard 
          title="Active Vulnerabilities" 
          value={42} 
          trend={-12} 
          icon={ShieldAlert} 
          type="danger" 
        />
        <MetricCard 
          title="Code Health Score" 
          value="88/100" 
          trend={2.5} 
          icon={Activity} 
          type="success" 
        />
        <MetricCard 
          title="Auto-Fixes Applied" 
          value={1253} 
          trend={18} 
          icon={CheckSquare} 
          type="warning" 
        />
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <VulnerabilityChart />
        </div>
        <div className="lg:col-span-1">
          <SeverityDonut />
        </div>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 flex flex-col gap-6">
          <FindingsTable />
          <HotspotGrid />
        </div>
        <div className="lg:col-span-1 flex flex-col gap-6">
          <CompliancePanel />
          <Leaderboard />
        </div>
      </div>
    </div>
  );
};
