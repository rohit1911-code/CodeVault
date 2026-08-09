import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts';
import { mockFindings } from '../data/mockData';

const COLORS = {
  CRITICAL: '#dc2626',
  HIGH: '#ef4444',
  MEDIUM: '#f59e0b',
  LOW: '#10b981'
};

export const SeverityDonut: React.FC = () => {
  // Calculate distribution
  const distribution = mockFindings.reduce((acc, finding) => {
    acc[finding.severity] = (acc[finding.severity] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  const data = Object.entries(distribution).map(([name, value]) => ({
    name,
    value
  }));

  const total = data.reduce((sum, item) => sum + item.value, 0);

  return (
    <div className="glass-card flex flex-col min-h-[300px] animate-slide-up" style={{ animationDelay: '0.3s' }}>
      <div className="mb-2">
        <h3 className="text-lg font-semibold">Severity Distribution</h3>
        <p className="text-sm text-secondary">Active findings by risk level</p>
      </div>
      
      <div className="flex-1 relative min-h-[200px]">
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              data={data}
              cx="50%"
              cy="50%"
              innerRadius={60}
              outerRadius={80}
              paddingAngle={5}
              dataKey="value"
              stroke="none"
            >
              {data.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={COLORS[entry.name as keyof typeof COLORS]} />
              ))}
            </Pie>
            <Tooltip 
              contentStyle={{ 
                backgroundColor: 'rgba(18, 18, 26, 0.9)', 
                border: '1px solid rgba(255,255,255,0.1)',
                borderRadius: '8px'
              }}
              itemStyle={{ color: '#fff' }}
            />
          </PieChart>
        </ResponsiveContainer>
        
        {/* Center Text */}
        <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
          <span className="text-3xl font-bold">{total}</span>
          <span className="text-xs text-secondary">Total Issues</span>
        </div>
      </div>
      
      <div className="flex justify-center gap-4 mt-2 flex-wrap">
        {data.map((item) => (
          <div key={item.name} className="flex items-center gap-2 text-xs">
            <div 
              className="w-3 h-3 rounded-full" 
              style={{ backgroundColor: COLORS[item.name as keyof typeof COLORS] }}
            />
            <span className="text-secondary">{item.name}</span>
            <span className="font-semibold">{item.value}</span>
          </div>
        ))}
      </div>
    </div>
  );
};
