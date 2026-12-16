/** @type {import('tailwindcss').configModule} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#059669",
        primaryHover: "#047857",
        secondary: "#14B8A6",
        bg: "#F8FAFC",
        card: "#FFFFFF",
        border: "#E2E8F0",
        text: "#1E293B",
        muted: "#64748B",
      },
    },
  },
  plugins: [],
}