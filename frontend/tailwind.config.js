/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'main': '#0a0a0f',
        'surface': '#12121a',
        'surface-elevated': '#1a1a2e',
        'border-subtle': 'rgba(255, 255, 255, 0.06)',
        'border-hover': 'rgba(255, 255, 255, 0.12)',
        'primary': '#6366f1',
        'primary-hover': '#4f46e5',
        'primary-glow': 'rgba(99, 102, 241, 0.15)',
        'primary-text': '#f1f5f9',
        'success': '#10b981',
        'success-glow': 'rgba(16, 185, 129, 0.15)',
        'warning': '#f59e0b',
        'warning-glow': 'rgba(245, 158, 11, 0.15)',
        'danger': '#ef4444',
        'danger-glow': 'rgba(239, 68, 68, 0.15)',
        'critical': '#dc2626',
        'critical-glow': 'rgba(220, 38, 38, 0.15)',
        'info': '#3b82f6',
        'secondary': '#94a3b8',
        'muted': '#64748b',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
      animation: {
        'fade-in': 'fadeIn 0.4s ease-out forwards',
        'slide-up': 'slideUp 0.5s ease-out forwards',
        'glow-pulse': 'glowPulse 2s infinite',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { opacity: '0', transform: 'translateY(10px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        glowPulse: {
          '0%, 100%': { boxShadow: '0 0 5px rgba(99, 102, 241, 0.15)' },
          '50%': { boxShadow: '0 0 20px rgba(99, 102, 241, 0.15)' },
        },
      },
    },
  },
  plugins: [],
}
