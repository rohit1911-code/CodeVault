import React, { useState } from 'react';
import { 
  Shield, 
  LayoutDashboard, 
  FolderGit2, 
  Code2, 
  FileCheck, 
  Users, 
  Settings,
  ChevronLeft,
  ChevronRight,
  LogOut
} from 'lucide-react';

interface SidebarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ activeTab, setActiveTab }) => {
  const [collapsed, setCollapsed] = useState(false);

  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'repositories', label: 'Repositories', icon: FolderGit2 },
    { id: 'analysis', label: 'Analysis', icon: Code2 },
    { id: 'compliance', label: 'Compliance', icon: FileCheck },
    { id: 'team', label: 'Team', icon: Users },
    { id: 'settings', label: 'Settings', icon: Settings },
  ];

  return (
    <div 
      className={`bg-surface flex flex-col h-screen border-r border-border-subtle transition-all duration-300 ${collapsed ? 'w-[80px]' : 'w-[260px]'}`}
    >
      {/* Brand */}
      <div className="p-6 flex items-center justify-between">
        <div className={`flex items-center gap-3 overflow-hidden ${collapsed ? 'justify-center w-full' : ''}`}>
          <div className="relative flex-shrink-0">
            <Shield size={32} className="text-primary" />
            <div className="absolute inset-0 bg-primary opacity-20 blur-md rounded-full"></div>
          </div>
          {!collapsed && (
            <span className="text-xl font-bold tracking-tight text-primary-text whitespace-nowrap animate-fade-in">
              CodeVault
            </span>
          )}
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 py-4 flex flex-col gap-2 overflow-y-auto">
        {navItems.map((item) => {
          const isActive = activeTab === item.id;
          const Icon = item.icon;
          
          return (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`
                flex items-center gap-3 px-3 py-3 rounded-lg transition-all duration-200 relative group
                ${isActive ? 'text-primary bg-primary-glow/10' : 'text-secondary hover:text-primary-text hover:bg-[rgba(255,255,255,0.02)]'}
                ${collapsed ? 'justify-center' : 'justify-start'}
              `}
              title={collapsed ? item.label : undefined}
            >
              {isActive && !collapsed && (
                <div className="absolute left-0 top-1/4 bottom-1/4 w-1 bg-primary rounded-r-full shadow-[0_0_10px_var(--primary)]" />
              )}
              
              <Icon size={20} className={isActive ? 'text-primary' : 'group-hover:text-primary-text'} />
              
              {!collapsed && (
                <span className="font-medium whitespace-nowrap">{item.label}</span>
              )}
              
              {collapsed && (
                <div className="absolute left-full ml-4 px-2 py-1 bg-surface-elevated border border-border-subtle rounded text-xs font-medium opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all whitespace-nowrap z-50">
                  {item.label}
                </div>
              )}
            </button>
          );
        })}
      </nav>

      {/* Collapse Toggle */}
      <div className="p-4 flex justify-center">
        <button 
          onClick={() => setCollapsed(!collapsed)}
          className="p-2 rounded-full hover:bg-[rgba(255,255,255,0.05)] text-secondary transition-colors"
        >
          {collapsed ? <ChevronRight size={18} /> : <ChevronLeft size={18} />}
        </button>
      </div>

      {/* User Profile */}
      <div className="p-4 border-t border-border-subtle">
        <div className={`flex items-center gap-3 ${collapsed ? 'justify-center' : ''}`}>
          <img 
            src="https://i.pravatar.cc/150?u=admin" 
            alt="User" 
            className="w-10 h-10 rounded-full border border-border-subtle"
          />
          {!collapsed && (
            <div className="flex-1 overflow-hidden">
              <div className="text-sm font-semibold truncate">Admin User</div>
              <div className="text-xs text-secondary truncate">admin@codevault.io</div>
            </div>
          )}
          {!collapsed && (
            <button className="p-2 text-secondary hover:text-danger transition-colors rounded-md hover:bg-danger-glow/10">
              <LogOut size={16} />
            </button>
          )}
        </div>
      </div>
    </div>
  );
};
