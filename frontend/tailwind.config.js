/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    "./pages/**/*.{js,ts,jsx,tsx}",
    "./components/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        background: '#181A20',
        surface: '#222531',
        accent: '#2962FF',
        positive: '#00C853',
        warning: '#FFD600',
        negative: '#D50000',
      },
    },
  },
  plugins: [],
}
