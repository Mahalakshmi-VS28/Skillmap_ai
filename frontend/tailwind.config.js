/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        dark: {
          900: '#070A13',
          800: '#0B0F19',
          700: '#111827',
          600: '#1E293B',
          500: '#334155',
        },
        brand: {
          purple: '#8B5CF6',
          violet: '#6366F1',
          cyan: '#06B6D4',
          emerald: '#10B981',
          pink: '#EC4899',
        }
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
        'hero-gradient': 'linear-gradient(to bottom right, #0B0F19, #1E1B4B, #0B0F19)',
      }
    },
  },
  plugins: [],
};
