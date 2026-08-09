import React from 'react';
import { mockDevelopers } from '../data/mockData';
import { Trophy, Medal, Star, CheckCircle } from 'lucide-react';

export const Leaderboard: React.FC = () => {
  const getRankIcon = (index: number) => {
    switch (index) {
      case 0: return <Trophy size={18} className="text-warning" />;
      case 1: return <Medal size={18} className="text-secondary" />;
      case 2: return <Medal size={18} className="text-warning" style={{ color: '#cd7f32' }} />;
      default: return <span className="text-muted text-sm font-bold w-[18px] text-center">{index + 1}</span>;
    }
  };

  return (
    <div className="glass-card animate-slide-up" style={{ animationDelay: '0.6s' }}>
      <div className="flex justify-between items-center mb-6">
        <div>
          <h3 className="text-lg font-semibold flex items-center gap-2">
            <Star size={18} className="text-primary" />
            Security Champions
          </h3>
          <p className="text-sm text-secondary">Top developers by code quality</p>
        </div>
      </div>

      <div className="flex flex-col gap-4">
        {mockDevelopers.map((dev, index) => (
          <div key={dev.id} className="flex items-center gap-4 p-2 hover:bg-[rgba(255,255,255,0.02)] rounded-lg transition-colors">
            <div className="flex items-center justify-center w-6">
              {getRankIcon(index)}
            </div>
            
            <img src={dev.avatar} alt={dev.name} className="w-10 h-10 rounded-full border border-border-subtle" />
            
            <div className="flex-1">
              <h4 className="text-sm font-semibold text-primary-text">{dev.name}</h4>
              <div className="flex items-center gap-2 mt-1">
                {dev.badges.map((badge, i) => (
                  <span key={i} className="text-[10px] px-2 py-0.5 rounded-full bg-primary-glow text-primary border border-primary/20 flex items-center gap-1">
                    <CheckCircle size={8} />
                    {badge}
                  </span>
                ))}
              </div>
            </div>
            
            <div className="text-right">
              <div className="text-lg font-bold text-success">{dev.qualityScore}</div>
              <div className="text-xs text-secondary">Score</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
