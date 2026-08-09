import React from 'react';
import { LucideIcon, TrendingUp, TrendingDown } from 'lucide-react';

interface MetricCardProps {
  title: string;
  value: string | number;
  trend: number;
  trendLabel?: string;
  icon: LucideIcon;
  type: 'default' | 'success' | 'warning' | 'danger' | 'info';
}

const typeStyles = {
  default: 'rgba(255,255,255,0.05)',
  success: 'var(--success-glow)',
  warning: 'var(--warning-glow)',
  danger: 'var(--critical-glow)',
  info: 'rgba(59, 130, 246, 0.15)'
};

const iconColors = {
  default: 'var(--text-secondary)',
  success: 'var(--success)',
  warning: 'var(--warning)',
  danger: 'var(--critical)',
  info: 'var(--info)'
};

export const MetricCard: React.FC<MetricCardProps> = ({
  title,
  value,
  trend,
  trendLabel = 'vs last month',
  icon: Icon,
  type
}) => {
  const isPositiveTrend = trend >= 0;
  
  return (
    <div className="glass-card animate-slide-up" style={{ animationDelay: '0.1s' }}>
      <div className="flex justify-between items-center mb-4">
        <h3 className="text-secondary text-sm font-medium">{title}</h3>
        <div 
          className="p-2 rounded-full" 
          style={{ backgroundColor: typeStyles[type], color: iconColors[type] }}
        >
          <Icon size={18} />
        </div>
      </div>
      
      <div className="flex flex-col gap-2">
        <span className="text-3xl font-bold text-primary-text">{value}</span>
        
        <div className="flex items-center gap-2 text-xs">
          <span 
            className={`flex items-center ${isPositiveTrend ? 'text-success' : 'text-danger'}`}
            style={{ color: isPositiveTrend ? 'var(--success)' : 'var(--danger)' }}
          >
            {isPositiveTrend ? <TrendingUp size={14} className="mr-1" /> : <TrendingDown size={14} className="mr-1" />}
            {Math.abs(trend)}%
          </span>
          <span className="text-muted">{trendLabel}</span>
        </div>
      </div>
    </div>
  );
};
