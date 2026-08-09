import React, { useState } from 'react';
import { Sidebar } from './components/Sidebar';
import { Dashboard } from './components/Dashboard';
import { RepositoryList } from './components/RepositoryList';
import { AnalysisView } from './components/AnalysisView';
import { TeamView } from './components/TeamView';
import { CompliancePanel } from './components/CompliancePanel';
import { Bell, Search } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return <Dashboard />;
      case 'repositories':
        return <RepositoryList />;
      case 'analysis':
        return <AnalysisView />;
      case 'compliance':
        return (
          <div className="flex flex-col gap-6 animate-fade-in">
            <div>
              <h1 className="text-3xl font-bold mb-1">Compliance</h1>
              <p className="text-secondary">Detailed view of regulatory standards and policies.</p>
            </div>
            <CompliancePanel />
          </div>
        );
      case 'team':
        return <TeamView />;
      case 'settings':
        return (
          <div className="flex flex-col gap-6 animate-fade-in">
            <h1 className="text-3xl font-bold mb-1">Settings</h1>
            <div className="glass-card">
              <p className="text-secondary">Settings configuration panel placeholder.</p>
            </div>
          </div>
        );
      default:
        return <Dashboard />;
    }
  };

  return (
    <div className="app-container">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      
      <div className="main-content">
        {/* Top Header */}
        <header className="sticky top-0 z-10 bg-main/80 backdrop-blur-md border-b border-border-subtle p-4 px-6 flex justify-between items-center">
          <div className="flex items-center gap-2 max-w-md w-full relative">
            <Search size={16} className="absolute left-3 text-secondary" />
            <input 
              type="text" 
              placeholder="Search anything (Ctrl+K)..." 
              className="w-full bg-surface-elevated border border-border-subtle rounded-md py-1.5 pl-9 pr-4 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary text-primary-text transition-colors"
            />
          </div>
          
          <div className="flex items-center gap-4">
            <button className="relative p-2 text-secondary hover:text-primary-text hover:bg-[rgba(255,255,255,0.05)] rounded-full transition-colors">
              <Bell size={18} />
              <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-critical rounded-full animate-pulse shadow-[0_0_5px_var(--critical)]"></span>
            </button>
            <div className="h-6 w-px bg-border-subtle mx-2"></div>
            <div className="text-sm font-medium">Enterprise Plan</div>
          </div>
        </header>

        {/* Page Content */}
        <main className="page-content">
          {renderContent()}
        </main>
      </div>
    </div>
  );
}

export default App;
