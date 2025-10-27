// theme/static_src/tailwind.config.js
module.exports = {
  content: [
    // Scan tous les templates Django
    '../../templates/**/*.html',
    '../../**/templates/**/*.html', 
    '../../**/forms.py',
    '../../users/templates/**/*.html', 
    '../templates/**/*.html',
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          500: '#0ea5e9', 
          600: '#0284c7',
        }
      }
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/typography'),
  ],
}